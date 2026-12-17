from pathlib import Path
import base64, hashlib, json, subprocess, sys, zipfile, zlib
root = Path(__file__).resolve().parent
out = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else root / 'dist'
archive = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else root / 'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable, str(root / 'build311.py'), str(out), str(archive)], check=True)
p = out / 'index.html'
old = p.read_bytes()
assert hashlib.sha256(old).hexdigest() == 'ea7d245b96d23276d9534734ce60ffec2fb2eee9af204fc34a5b1d30dfb3035f', 'v3.11 source mismatch'
ops = json.loads(zlib.decompress(base64.b64decode((root / 'rooted312-delta.md').read_bytes())))
lines = old.decode('utf-8').splitlines(keepends=True)
for i, j, content in reversed(ops):
    lines[i:j] = [content]
new = ''.join(lines).encode('utf-8')
assert hashlib.sha256(new).hexdigest() == '374d291bd21585ce2b6261d08dfe4897990c698d75abf2b3422bce1cee5d2701', 'v3.12 source mismatch'
p.write_bytes(new)
track = (root / 'binary-grove.mp3').read_bytes()
assert hashlib.sha256(track).hexdigest() == '923aabd7090ac6358cd0f96a87687cce9169e8263dba2af081acb2c150cee4b9', 'Binary Grove audio mismatch'
(out / 'binary-grove.mp3').write_bytes(track)
with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for name in ['index.html', 'pure.html', 'banana-blitz-theme.mp3', 'blade-step-theme.mp3', 'formations-theme.mp3', 'binary-grove.mp3']:
        z.write(out / name, name)
print('ROOTED v3.12', hashlib.sha256(new).hexdigest())
