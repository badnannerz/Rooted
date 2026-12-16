from pathlib import Path
import base64, hashlib, json, subprocess, sys, zipfile, zlib
root = Path(__file__).resolve().parent
out = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else root / 'dist'
archive = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else root / 'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable, str(root / 'build293.py'), str(out), str(archive)], check=True)
p = out / 'index.html'
old = p.read_bytes()
assert hashlib.sha256(old).hexdigest() == '1c71bf02c6345c871d99fcae07b62dac8bbe0127c021e1db4dc13a18c740c829', 'v2.93 source mismatch'
ops = json.loads(zlib.decompress(base64.b64decode((root / 'rooted296-delta.md').read_bytes())))
lines = old.decode('utf-8').splitlines(keepends=True)
for i, j, content in reversed(ops):
    lines[i:j] = [content]
new = ''.join(lines).encode('utf-8')
assert hashlib.sha256(new).hexdigest() == '826003a42ca579b46faeff75d0c58fa7284d73ee6ba592ba0fc8324b19732506', 'v2.96 source mismatch'
p.write_bytes(new)
with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for name in ['index.html', 'pure.html', 'banana-blitz-theme.mp3', 'blade-step-theme.mp3', 'formations-theme.mp3']:
        z.write(out / name, name)
print('ROOTED v2.96', hashlib.sha256(new).hexdigest())
