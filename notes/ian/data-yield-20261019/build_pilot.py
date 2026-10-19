"""Reproducible first-batch review using saved responses, no network or live database."""
import argparse, csv, hashlib, importlib.util, json, math, re, shutil
from pathlib import Path
from html import unescape
from html.parser import HTMLParser
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--evidence-dir',type=Path,required=True)
parser.add_argument('--prior-source-index',type=Path,required=True)
parser.add_argument('--park-map',type=Path,required=True)
parser.add_argument('--output',type=Path,required=True)
args=parser.parse_args()
E=args.evidence_dir.resolve()
REPO=Path(__file__).resolve().parents[3]
OUT=args.output.resolve()
if OUT==REPO or REPO in OUT.parents:
    raise ValueError('Private review output must be outside the Git repository')
OUT.mkdir(parents=True,exist_ok=True)
spec=importlib.util.spec_from_file_location('ingest',REPO/'notes/ian/data-yield-20261019/terra_ingest.py')
ingest=importlib.util.module_from_spec(spec);spec.loader.exec_module(ingest)
class Text(HTMLParser):
    def __init__(self):super().__init__();self.parts=[]
    def handle_data(self,t):self.parts.append(t)
def text(path):
    p=Text();p.feed(path.read_text(encoding='utf-8',errors='replace'));return ' '.join(' '.join(p.parts).split())
def key(n):return re.sub('[^a-z0-9]+','-',n.lower()).strip('-')
NPS='https://www.nps.gov/labe/planyourvisit/caving.htm'
HIST='https://npshistory.com/publications/geology/bul/1673/'
closed={'Juniper Cave','Hercules Leg Cave','Sentinel Cave','Lava Brook Cave','Labyrinth Cave','Sunshine Cave'}
names=['Mushpot Cave','Valentine Cave','Skull Cave','Sentinel Cave','Merrill Ice Cave','Heppe Ice Cave','Big Painted Cave','Symbol Bridge Cave','Ovis Cave','Paradise Alleys','Golden Dome Cave','Sunshine Cave','Indian Well Cave','Balcony Cave','Boulevard Cave','Blue Grotto Cave','Labyrinth Cave','Lava Brook Cave','Hopkins Chocolate Cave','Hercules Leg Cave','Juniper Cave','Catacombs Cave','Thunderbolt Cave']
filename={n:key(n) for n in names};filename.update({'Merrill Ice Cave':'merrill-cave','Heppe Ice Cave':'heppe-cave','Paradise Alleys':'paradise-alleys-cave'})
manual=[]; details={};sources={}
def source(id,url,title,kind,**kw):
    sources[id]={'id':id,'url':url,'title':title,'kind':kind,'retrieved_at':'2026-10-19',**kw}
def mention(n,sid,url,ref,category='Lava tube',status='historical',coord=None,**kw):
    row={'name':n,'review_key':key(n),'source_record_id':sid+':'+key(n),'source_url':url,'page_ref':ref,'claim_status':status,'category_evidence':[{'value':category,'basis':ref}], 'coordinate':coord,'record_facts_license':'facts paraphrased; see source rights','document_reuse_status':'not_assessed',**kw}
    manual.append(row)
source('nps-status',NPS,'Current NPS cave list and closures','current_official',page_updated='2026-10-16')
for n in names:
    f=E/('nps-'+filename[n]+'.html');assert f.exists(),n
    url='https://www.nps.gov/places/'+filename[n]+'.htm';sid='nps-'+filename[n]
    source(sid,url,n,'current_official')
    access='Closed as listed 2026-10-16' if n in closed else 'Permit required; not on 2026-10-16 closure list'
    mention(n,sid,url,'NPS place page; lava-tube classification and dated access from current park cave list',status='current_official',access=access,document_reuse_status='government_text; image rights separate')
    details[key(n)]={'category':'Lava tube','area':'Lava Beds National Monument','access':access,'public_display_review':'visitor_metadata_eligible; publication_not_approved','confidence':'Official visitor listing; current access requires recheck','facts':'Current official listing. Cave permit issued at visitor center.', 'status_source':NPS,'status_as_of':'2026-10-16'}

# Names are reviewed against actual section bodies; rooms, bridges, trenches and
# flow/area headings do not become additional independent cave candidates.
chapters={
 'sec2':['Mushpot Cave'],
 'sec2a':['Lava Brook Cave','Thunderbolt Cave','Arch Cave','Indian Well Cave','Doc Yock Cave','Stinking Cave'],
 'sec2b':['Labyrinth Cave','Blue Grotto Cave','Hopkins Chocolate Cave','Golden Dome Cave'],
 'sec2c':['Catacombs Cave'], 'sec2d':['Ovis Cave','Paradise Alleys'],
 'sec2e':['Gail Cave','Juniper Pole Cave','Sunshine Cave','Battered Sherman Cave','Prohibition Cave'],
 'sec2f':['Hercules Leg Cave','Juniper Cave'], 'sec2g':['Sentinel Cave'],
 'sec3':['Valentine Cave'], 'sec3a':['Tickner Cave',"Bertha's Cupboard Cave"],
 'sec3b':['Merrill Ice Cave','Bearpaw Cave'], 'sec3c':['Kirk Whites Cave','The Igloo','Beaconlight Cave'],
 'sec3d':['Skull Cave'], 'sec3e':['Boulevard Cave','Balcony Cave','Sharks Mouth Cave'],
 'sec3f':['Silver Cave'], 'sec3g':['Post Office Cave'], 'sec3h':['Craig Cave'],
 'sec3i':['Fern Cave'], 'sec3j':['Crystal Ice Cave'], 'sec3k':['Heppe Ice Cave','Upper Ice Cave']}
for section,ns in chapters.items():
    content=text(E/('usgs1673-'+section+'.html'))
    url=HIST+section+'.htm'
    source('usgs1673-'+section,url,'USGS Bulletin 1673 (1990), '+section,'historic_report',document_group='USGS Bulletin 1673')
    for n in ns:
        # Historical spellings are not independent places; explicit review links.
        evidence={'Crystal Ice Cave':'Crystal Cave',"Bertha's Cupboard Cave":'Berthas Cupboard','Sharks Mouth Cave':'Sharks Mouth','Heppe Ice Cave':'Heppe'}.get(n,n.removesuffix(' Cave'))
        assert evidence.lower() in content.lower(),(n,section)
        mention(n,'usgs1673-'+section,url,'1990 report, section '+section+'; '+evidence,source_date='1990',aliases=['Crystal Cave'] if n=='Crystal Ice Cave' else [],document_reuse_status='USGS government text; third-party figure rights not assessed')
        details.setdefault(key(n),{'category':'Lava tube','area':'Lava Beds / nearby','access':'Unknown current access','public_display_review':'review_required','confidence':'Named in 1990 USGS report; current condition unverified','facts':'Historical cave record, not a current trip recommendation.'})

# Explicit anonymous records; completeness scores and zero default hazards are
# not interpreted as positional accuracy, absence of hazards or access approval.
mentions=[];regional=json.loads((E/'grottocenter-region.json').read_text())
for row in regional:
    f=E/f"grotto-{row['id']}.json";raw=json.loads(f.read_text())
    ms=ingest.parse_grottocenter(raw,f.name);assert len(ms)==1
    m=ms[0];n=row['name']
    canonical={"Berthas Cupboard Cave":"Bertha's Cupboard Cave"}.get(n,n)
    m['review_key']=key(canonical);m['source_file_sha256']=hashlib.sha256(f.read_bytes()).hexdigest()
    if canonical=='Crystal Ice Cave':
        ingest._withhold(m,'Protected ice-cave record; coordinate conflicts with historical regional context and needs identity review')
    if n.startswith('Mammoth Cave'):
        ingest._withhold(m,'Name/position identity unresolved; source has no description or upstream provenance')
    mentions.append(m)
    sid='grotto-'+str(row['id']);source(sid,m['source_url'],n,'contributor_api',document_group='GrottoCenter regional dataset',record_license=m['record_license'],sha256=m['source_file_sha256'])
    details.setdefault(key(canonical),{'category':'Cave','area':'California, pilot bounding box','access':'Unknown current access','public_display_review':'review_required','confidence':'Contributor coordinate; original accuracy and upstream source unknown','facts':'Public database record. No description or source documents in retrieved detail.'})
    if n.startswith('Mammoth Cave'):
        details[key(canonical)]['confidence']='Unresolved identity and coordinate; excluded from map'
        details[key(canonical)]['identity_uncertain']=True
for n in ['Fern Cave','Crystal Ice Cave']:
    details[key(n)].update(public_display_review='sensitive_coordinate_withheld',access='Controlled / special access; current availability unverified',confidence='Historical cave plus sensitive-resource review; no location displayed')

# Six blue cave symbols and two green named cave symbols, visually reviewed on
# the original georeferenced NPS map. These are approximate map POIs, not surveys.
from pypdf import PdfReader
import pypdfium2 as pdfium
mapfile=args.park_map.resolve()
if hashlib.sha256(mapfile.read_bytes()).hexdigest()!='20cd593aa3705b62304c35703216974fd01754211fa3a2fd13e6d67a90cce279':
    raise ValueError('Digitized symbols apply only to the reviewed source PDF; a changed map requires new review')
page=PdfReader(mapfile).pages[0];w,h=float(page.mediabox.width),float(page.mediabox.height)
measure=page['/VP'][0]['/Measure'].get_object();lpts=list(map(float,measure['/LPTS']));gpts=list(map(float,measure['/GPTS']))
assert measure['/GCS']['/EPSG']==3857
def fit(xs,ys):
    xm=sum(xs)/len(xs);ym=sum(ys)/len(ys);b=sum((x-xm)*(y-ym) for x,y in zip(xs,ys))/sum((x-xm)**2 for x in xs);return ym-b*xm,b
latmerc=lambda lat: math.log(math.tan(math.pi/4+math.radians(lat)/2))
ax,bx=fit(lpts[0::2],gpts[1::2]);ay,by=fit(lpts[1::2],[latmerc(lat) for lat in gpts[0::2]])
def loc(x,y):return math.degrees(2*math.atan(math.exp(ay+by*y/h))-math.pi/2), ax+bx*x/w
controls=[{'source_pdf_xy':[lpts[i]*w,lpts[i+1]*h],'reported_lat_lon':gpts[i:i+2],'reconstructed_lat_lon':loc(lpts[i]*w,lpts[i+1]*h)} for i in range(0,8,2)]
assert max(abs(a-b) for c in controls for a,b in zip(c['reported_lat_lon'],c['reconstructed_lat_lon']))<1e-7
points={'Valentine Cave':(417.2956,144.58),'Merrill Ice Cave':(230.0871,210.7773),'Big Painted Cave':(303.3718,223.3129),'Skull Cave':(332.6032,221.1733),'Heppe Ice Cave':(239.4665,104.77),'Symbol Bridge Cave':(290.7643,228.4892),'Boulevard Cave':(244.2195,273.065),'Balcony Cave':(242.2265,269.081)}
mapurl='https://www.nps.gov/npgallery/GetAsset/e67da17a-880a-446a-b9d2-9e516433be38'
prior=args.prior_source_index.resolve()
for f in prior.glob('*.json'):
    r=json.loads(f.read_text(encoding='utf-8'))
    if (r.get('sha256') or '').startswith('20cd593aa3'):mapurl=r['source_url']
source('nps-park-map',mapurl,'NPS Lava Beds georeferenced park map','official_map',sha256=hashlib.sha256(mapfile.read_bytes()).hexdigest(),reuse='NPS public-domain map policy')
for n,(x,y) in points.items():
    lat,lon=loc(x,y)
    coordinate={'lat':lat,'lon':lon,'as_reported_in_source':False,'derived_from_source':True,'datum':'WGS84 / EPSG:3857 source map','method':'Analyst digitization of named map symbol using embedded GeoPDF controls','role':'approximate map point of interest; not surveyed entrance','original':{'pdf_xy_points':[x,y],'source_sha256':hashlib.sha256(mapfile.read_bytes()).hexdigest()},'accuracy_m':None,'derivation':'Affine longitude / Mercator-y transformation from four embedded control pairs; original map accuracy unknown. Control residual does not measure ground accuracy.'}
    mention(n,'nps-park-map',mapurl,'Named cave symbol on georeferenced park map',status='map_estimate',coord=coordinate,document_reuse_status='public_domain_NPS_map')
doc=pdfium.PdfDocument(mapfile);doc[0].render(scale=1.6).to_pil().save(OUT/'park-map.png')
bounds=[list(loc(0,0)),list(loc(w,h))]

# Personal-archive names add corroboration, not four new caves or reusable maps.
beej='https://beej.us/labe/cavemaps.html';source('beej-maps',beej,'Brian Hall cave map archive','personal_archive',full_document_reuse='not_cleared')
for n in ['Arch Cave','Catacombs Cave',"Bertha's Cupboard Cave",'Tickner Cave']:
    mention(n,'beej-maps',beej,'Listed map subject; original scan rights not cleared',document_reuse_status='not_cleared')

for n,id,cat,area,facts in [
 ('A Canal Tunnel','ohs-a-canal','Tunnel','Klamath Falls','1907 Bureau of Reclamation photograph and OHS history document the Main/A Canal tunnel. Irrigation infrastructure, not a storm drain. No entry permission established.'),
 ('Oregon Tech campus utility tunnels','oit-tunnel-tour','Tunnel','Klamath Falls','University announcement dated 2011-04-29 offered a tour of up to 3,200 ft of campus tunnels. Historical tour does not establish current access.'),
 ('Tulelake Tunnel','tulelake-order2013','Tunnel','Tulelake / Lower Klamath','2013 California water-board order documents the Tulelake Tunnel water transfer. Operational water infrastructure; no entry permission established. Sheepy Ridge is an unverified alias, not another counted tunnel.')]:
    file=next(E.glob(id+'.*'));content=text(file) if file.suffix=='.html' else ''.join(p.extract_text() or '' for p in PdfReader(file).pages)
    assert ('tunnel' in content.lower()),n
    reg=next(r for r in json.loads((E/'batch-fetch.json').read_text()) if r['id']==id and r['status']=='fetched')
    source(id,reg['url'],n,'historic_or_institutional')
    mention(n,id,reg['url'],'Named tunnel in historical/institutional primary source',category=cat,access='No public entry permission established',document_reuse_status='source_specific_not_cleared')
    details[key(n)]={'category':cat,'area':area,'access':'No public entry permission established','public_display_review':'metadata_review_required; no entry location','confidence':'Existence supported by source; present condition and route unverified','facts':facts}
forum='https://www.reddit.com/r/KlamathFalls/comments/12r3f3t/famous_klamath/'
source('forum-klamath',forum,'Public downtown tunnel discussion (2023)','forum',full_document_reuse='not_cleared',evidence='Read through web tool; broad claim only, private-business entry directions not retained')
mention('Downtown Klamath Falls underground-passage claim','forum-klamath',forum,'Public forum discussion; existence, extent and current access unverified',category='Tunnel',status='unverified_forum_claim',document_reuse_status='not_cleared')
details[key('Downtown Klamath Falls underground-passage claim')]={'category':'Tunnel','area':'Downtown Klamath Falls','access':'Unknown; private-property implications','public_display_review':'unverified_lead_only','confidence':'Unverified forum claim; not counted as an established place','facts':'Broad downtown passage claim only. No business entrance directions retained.','lead_only':True}

for row in manual:
    if row['name']=='Fern Cave':
        row.update(coordinate_withheld=True,withheld_reason='A public heritage nomination deliberately redacts the location; no reconstruction')
mentions+=ingest.parse_manual({'mentions':manual},'reviewed-source-mentions.json')
result=ingest.build(mentions)
for c in result['candidates']:
    assert len(c['review_keys'])==1,c['review_keys']
    k=c['review_keys'][0];c.update(details[k]);c['source_urls']=sorted({m.get('source_url') for m in mentions if m['mention_id'] in c['mention_ids'] and m.get('source_url')})
    if k in {key('Fern Cave'),key('Crystal Ice Cave')}:
        c['coordinate_claims']=[]
    if c['coordinate_claims']:
        best=next((p for p in c['coordinate_claims'] if p['method'].startswith('Analyst')),c['coordinate_claims'][0])
        c['geometry']={'type':'Point','coordinates':[best['lon'],best['lat']]}
        c['position_status']='approximate_NPS_map_point' if best['method'].startswith('Analyst') else 'contributor_point_unverified'
    else:c['position_status']='withheld' if c['coordinate_withheld_mentions'] else 'unlocated'
systems=[{'name':'Labyrinth / Lava Brook / Thunderbolt','members':[key(x) for x in ['Labyrinth Cave','Lava Brook Cave','Thunderbolt Cave']],'source_url':NPS,'basis':'Current NPS explicitly describes linked entrances'}, {'name':'Hercules Leg / Juniper','members':[key(x) for x in ['Hercules Leg Cave','Juniper Cave']],'source_url':NPS,'basis':'Current NPS explicitly describes a connection'}]
known=[c for c in result['candidates'] if not c.get('lead_only')]
from collections import Counter
summary={'candidate_site_names':len(known),'site_or_system_groups_after_explicit_connections':len(known)-3,'independently_verified_unique_physical_systems':None,'unverified_forum_leads':1,'raw_source_mentions':len(mentions),'additional_mentions_linked_to_existing_candidate':len(mentions)-len(result['candidates']),'named_records_with_private_review_point':sum(bool(c['geometry']) for c in known),'source_digitized_approximate_NPS_map_points':8,'unverified_contributor_points':sum(c['position_status']=='contributor_point_unverified' for c in known),'source_supported_areas':0,'unlocated_named_candidates':sum(c['position_status']=='unlocated' for c in known),'withheld_named_candidates':sum(c['position_status']=='withheld' for c in known),'identity_uncertain_candidates':sum(c.get('identity_uncertain',False) for c in known),'visitor_metadata_eligible_candidates':sum(c['public_display_review'].startswith('visitor_metadata_eligible') for c in known),'possible_duplicate_pairs':len(result['possible_duplicates']),'category_counts':dict(Counter(c['category'] for c in known)),'publications':0,'ground_accuracy_verified_points':0,'actual_user_demand_tested':False}
result.update(meta={'region':'Lava Beds / Medicine Lake / connected Klamath Basin','bbox_wsen':[-122.5,41,-121,42.5],'date':'2026-10-19','map_background_source':mapurl,'map_background_bounds':bounds,'map_georeference_controls':controls,'scope':'Private data-yield pilot; no live app or user-data changes'},summary=summary,sources=list(sources.values()),explicit_connected_systems=systems)
(OUT/'pilot.json').write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding='utf-8')
(OUT/'source-register.json').write_text(json.dumps(list(sources.values()),indent=2),encoding='utf-8')
features=[{'type':'Feature','geometry':c['geometry'],'properties':{k:c.get(k) for k in ['canonical_name','category','area','access','position_status','confidence','source_urls','staging_only','publication_approved']}} for c in known if c['geometry']]
for f in features:
    f['properties']['accuracy_m']=None
(OUT/'review-points.geojson').write_text(json.dumps({'type':'FeatureCollection','features':features},indent=2),encoding='utf-8')
with (OUT/'catalogue.csv').open('w',newline='',encoding='utf-8-sig') as f:
    fields=['canonical_name','category','area','access','position_status','public_display_review','confidence','source_urls']
    writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader()
    for c in result['candidates']:writer.writerow({k:' | '.join(c[k]) if isinstance(c[k],list) else c[k] for k in fields})
(OUT/'pilot-data.js').write_text('window.PILOT='+json.dumps(result,ensure_ascii=False).replace('</','<\\/')+';',encoding='utf-8')
shutil.copytree(REPO/'apps/public_explore/static/vendor/leaflet',OUT/'leaflet',dirs_exist_ok=True)
(OUT/'reviewed-source-mentions.json').write_text(json.dumps({'mentions':manual},indent=2),encoding='utf-8')
shutil.copyfile(Path(__file__).with_name('viewer.html'),OUT/'index.html')
print(json.dumps(summary,indent=2))
