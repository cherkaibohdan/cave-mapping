"""Stage only reviewed public files into the standalone Sites checkout.

Run: python3 site/publish.py
The hosting helper operates on site/.publish-workspace, never the private repo.
"""
from pathlib import Path
import shutil

site = Path(__file__).resolve().parent
checkout = site / '.publish-workspace'
public_files = (
    'index.html', 'privacy.html', 'scan-viewer.js', 'scan-preview.bin',
    'scan-3d.png', 'survey-reference.png', 'draft-vs-hand.png',
    'draft-room.png', 'draft-passage.png', 'integrations.js',
    'integrations.css', 'site-config.js', 'robots.txt', 'sitemap.xml',
)
dist = checkout / 'dist'
dist.mkdir(parents=True, exist_ok=True)
for entry in dist.iterdir():
    if entry.name not in public_files:
        raise SystemExit(f'Unexpected public asset: {entry.name}; review before publishing')
for name in public_files:
    shutil.copyfile(site / name, dist / name)
(checkout / '.openai').mkdir(exist_ok=True)
shutil.copyfile(site / '.openai/hosting.json', checkout / '.openai/hosting.json')
print(f'Staged {len(public_files)} reviewed public files in {dist}')
