"""Update asset version metadata after replacing either built-in ZIP."""
from hashlib import sha256
import json
from pathlib import Path
import re
root = Path(__file__).resolve().parents[1]
assets = root / 'assets'
files = {}
for gender in ('female', 'male'):
    data = (assets / f'{gender}.zip').read_bytes()
    files[gender] = {'sha256': sha256(data).hexdigest(), 'bytes': len(data)}
manifest = {'schema': 1, 'files': files}
(assets / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
index = root / 'index.html'
html = index.read_text()
html, count = re.subn(r'^const FALLBACK_MANIFEST=.*;$', 'const FALLBACK_MANIFEST=' + json.dumps(manifest, separators=(',', ':')) + ';', html, flags=re.M)
if count != 1:
    raise RuntimeError('FALLBACK_MANIFEST not found exactly once')
index.write_text(html)
