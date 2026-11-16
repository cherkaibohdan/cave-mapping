"""Acceptance tests for private observation records and explicit publication."""
import io

import pytest
from fastapi.testclient import TestClient
from PIL import Image

from api import create_app
from observations import distance_m
from test_server import ORIGIN, promote, register

ROOT = '/api/evidence-sites'


def signed_in(app, name):
    client = TestClient(app, headers={'Origin': ORIGIN})
    actor = register(client, f'{name}@example.test')
    return client, actor['id']


def site_payload(**changes):
    return {
        'name': 'Visitor test reach', 'kind': 'Cave', 'lat': 0.1034, 'lon': 0.1045,
        'radius_m': 1100, 'sensitive': False, 'uncertainty_method': 'Read the published overview map',
        'summary': 'An example public visitor area.',
        'sources': [{'title': 'Example overview', 'url': 'https://example.test/park.pdf', 'kind': 'government',
                     'excerpt': 'Private field extraction text', 'locator': 'page 2', 'source_id': 'fixture-1'}],
        **changes,
    }


def visit(**changes):
    return {'lat': 0.1062, 'lon': 0.1117, 'radius_m': 80, 'kind': 'visited',
            'orientation': 'vertical', 'rope_notes': 'Reporter: one 20 metre section',
            'trip_notes': 'Discrepancy with the overview map.', **changes}


def create_site(client, **changes):
    reply = client.post(ROOT, json=site_payload(**changes))
    assert reply.status_code == 200, reply.text
    return ROOT + '/' + reply.json()['site']['id']


def submit(owner, path, **values):
    return owner.post(path + '/submit', json=values)


def approve(reviewer, path, **values):
    return reviewer.post(path + '/moderate', json={'confirmed': True, 'decision': 'approve', **values})


@pytest.fixture
def setup(tmp_path):
    app = create_app(tmp_path, ORIGIN, observations_enabled=True)
    owner, _ = signed_in(app, 'owner')
    reader, _ = signed_in(app, 'reader')
    reviewer, reviewer_id = signed_in(app, 'reviewer')
    promote(app, reviewer_id)
    return app, owner, reader, reviewer, TestClient(app)


def public_area(owner, reviewer):
    path = create_site(owner)
    assert submit(owner, path).status_code == 200
    assert approve(reviewer, path).status_code == 200
    return path


def create_observation(owner, path, **changes):
    response = owner.post(path + '/observations', json=visit(**changes))
    assert response.status_code == 200, response.text
    return path + '/observations/' + response.json()['observation']['id']


def upload(owner, path):
    response = owner.post(path + '/files', content=b'synthetic document',
                          headers={'X-File-Name': 'synthetic-report.txt'})
    assert response.status_code == 200, response.text
    return '/api/evidence-files/' + response.json()['id']


def test_feature_is_off_in_existing_deployment(tmp_path):
    app = create_app(tmp_path, ORIGIN)
    client = TestClient(app)
    assert client.get(ROOT).status_code == 404
    assert client.get('/observations.html').status_code == 404
    assert 'observations_available' not in client.get('/api/session').json()


def test_publication_requires_provenance_radius_and_another_reviewer(setup):
    app, owner, reader, reviewer, anonymous = setup
    for overrides in ({'sensitive': True}, {'sources': []}, {'radius_m': 25}):
        assert submit(owner, create_site(owner, **overrides)).status_code == 422
    assert owner.post(ROOT, json=site_payload(sources=[{'url': 'javascript:fake()', 'title': 'Bad'}])).status_code == 422
    path = create_site(owner)
    assert anonymous.get(path).status_code == 404
    assert reviewer.get(path).status_code == 404
    assert submit(owner, path).status_code == 200
    assert anonymous.get(path).status_code == 404
    assert reviewer.get(path).json()['site']['sources'][0]['excerpt']
    assert approve(reader, path).status_code == 403
    promote(app, owner.get('/api/session').json()['user']['id'])
    assert approve(owner, path).status_code == 403
    assert approve(reviewer, path, confirmed=False).status_code == 422
    assert approve(reviewer, path).status_code == 200
    public = anonymous.get(path).json()['site']
    assert public['status'] == 'public' and public['radius_m'] == 1100
    assert public['sources'][0]['locator'] == 'page 2'
    assert public['sources'][0]['excerpt'] == ''
    snap = path + '/sources/0/snapshot'
    assert owner.get(snap).status_code == 200
    assert 'Private field extraction text' in owner.get(snap).text
    assert reader.get(snap).status_code == 404


def test_private_observations_and_coordinates_have_distinct_visibility(setup):
    _, owner, reader, reviewer, anonymous = setup
    path = public_area(owner, reviewer)
    assert reader.post(path + '/observations', json=visit(lat=None)).status_code == 422
    assert reader.post(path + '/observations', json=visit(lon=1)).status_code == 422
    assert reader.post(path + '/observations', json=visit(kind='unverified', radius_m=0)).status_code == 422
    observation = create_observation(reader, path)
    file_url = upload(reader, observation)
    assert reader.get(file_url).text == 'synthetic document'
    assert owner.get(file_url).status_code == 404
    assert reviewer.get(file_url).status_code == 404
    assert owner.get(path).json()['observations'] == []
    assert submit(reader, observation).status_code == 200
    assert reviewer.get(file_url).status_code == 200
    assert approve(reviewer, observation, include_files=True).status_code == 422
    assert approve(reviewer, observation).status_code == 200
    public = anonymous.get(path).json()['observations'][0]
    private = reader.get(path).json()['observations'][0]
    assert private['lat'] == visit()['lat'] and private['lon'] == visit()['lon']
    assert public['approximate'] and public['lon'] != private['lon']
    assert public['radius_m'] >= distance_m(public, private) + private['radius_m']
    assert public['files'] == []
    assert anonymous.get(file_url).status_code == 404
    assert reader.get(file_url).status_code == 200


def test_file_publication_needs_owner_opt_in_and_moderation_and_persists(setup):
    app, owner, reader, reviewer, anonymous = setup
    area = public_area(owner, reviewer)
    observation = create_observation(reader, area)
    document_url = upload(reader, observation)
    original = io.BytesIO()
    exif = Image.Exif()
    exif[270] = 'Private GPS marker'
    Image.new('RGB', (24, 24), '#21655a').save(original, 'JPEG', exif=exif)
    reply = reader.post(observation + '/files', content=original.getvalue(),
                        headers={'X-File-Name': 'private-coordinates.jpg'})
    assert reply.status_code == 200, reply.text
    file_url = '/api/evidence-files/' + reply.json()['id']
    assert submit(reader, observation, include_files=True).status_code == 200
    assert reader.post(observation + '/files', content=b'late', headers={'X-File-Name':'late.txt'}).status_code == 409
    assert anonymous.get(file_url).status_code == 404
    assert approve(reviewer, observation, include_files=True).status_code == 200
    restarted = TestClient(create_app(app.state.store.directory, ORIGIN, observations_enabled=True))
    response = restarted.get(file_url)
    assert response.status_code == 200 and response.headers['content-disposition'].startswith('attachment;')
    assert response.headers['cache-control'] == 'no-store'
    assert not Image.open(io.BytesIO(response.content)).getexif()
    assert 'private-coordinates' not in response.headers['content-disposition']
    assert reader.get(file_url).content == original.getvalue()
    assert restarted.get(document_url).status_code == 404
    public = restarted.get(area).json()['observations'][0]
    assert public['files'][0]['shared'] is True
    assert public['kind'] == 'visited'
    assert public['orientation'] == 'vertical'
    assert len(restarted.get(ROOT).json()['sites']) == 1
    assert reader.post(observation + '/withdraw', json={}).status_code == 200
    assert restarted.get(file_url).status_code == 404
    assert restarted.get(area).json()['observations'] == []
    assert reader.get(file_url).status_code == 200


def test_private_area_and_attack_string_remain_plain_data(setup):
    _, owner, reader, reviewer, _ = setup
    area = create_site(owner, name='<img src=x onerror=alert(1)>')
    observation = create_observation(owner, area, kind='not_found')
    assert submit(owner, observation).status_code == 409
    assert reader.get(area).status_code == 404
    assert reviewer.get(area).status_code == 404
    assert owner.get(area).json()['site']['name'] == '<img src=x onerror=alert(1)>'


def test_withdrawn_public_parent_preserves_other_author_own_records(setup):
    _, owner, reader, reviewer, anonymous = setup
    area = public_area(owner, reviewer)
    observation = create_observation(reader, area)
    file_url = upload(reader, observation)
    assert submit(reader, observation).status_code == 200
    assert approve(reviewer, observation).status_code == 200
    assert owner.post(area + '/withdraw', json={}).status_code == 200
    assert reader.get(area).status_code == anonymous.get(area).status_code == 404
    records = reader.get('/api/evidence-observations/mine').json()['observations']
    assert records[0]['trip_notes'] == visit()['trip_notes']
    assert records[0]['status'] == 'private'
    assert reader.get(file_url).status_code == 200


def test_circle_estimates_require_account_and_retain_source(setup):
    _, owner, _, _, anonymous = setup
    source = {'source_url': 'https://example.test/trail-map', 'source_title': 'Trail map'}
    spec = {'kind': 'distance', 'lat': 30, 'lon': -90, 'anchor_role': 'visitor center',
            'distance_value': '1/2', 'distance_unit': 'mi', 'margin_m': 45, **source}
    assert anonymous.post('/api/evidence-circle', json=spec, headers={'Origin': ORIGIN}).status_code == 401
    estimate = owner.post('/api/evidence-circle', json=spec)
    assert estimate.status_code == 200
    assert estimate.json()['radius_m'] == 850
    assert estimate.json()['source_url'] == source['source_url']
    missing = owner.post('/api/evidence-circle', json={**spec, 'source_url': ''})
    assert missing.status_code == 422
    map_payload = {
        'kind': 'map', **source,
        'controls': [{'x': x, 'y': y, 'lat': 0.1 - y * 0.00002, 'lon': 0.1 + x * 0.00002}
                     for x, y in [(0, 0), (100, 0), (0, 100), (100, 100)]],
        'pin': {'x': 50, 'y': 50, 'uncertainty_px': 20}, 'control_accuracy_m': 25,
    }
    fitted = owner.post('/api/evidence-circle', json=map_payload)
    assert fitted.status_code == 200 and 70 <= fitted.json()['radius_m'] <= 75
    assert fitted.json()['source_title'] == source['source_title']
    assert owner.get(ROOT).json()['sites'] == []
