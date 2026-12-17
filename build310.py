from pathlib import Path
import base64, hashlib, json, subprocess, sys, zipfile, zlib
root = Path(__file__).resolve().parent
out = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else root / 'dist'
archive = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else root / 'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable, str(root / 'build309.py'), str(out), str(archive)], check=True)
p = out / 'index.html'
old = p.read_bytes()
assert hashlib.sha256(old).hexdigest() == 'fc8adb7d68850c6b1e98501ba9a50a1d1e181301a9ceafe42d931d83e46a6255', 'v3.09 source mismatch'
ops = json.loads(zlib.decompress(base64.b64decode((root / 'rooted310-delta.md').read_bytes())))
lines = old.decode('utf-8').splitlines(keepends=True)
for i, j, content in reversed(ops):
    lines[i:j] = [content]
new = ''.join(lines).encode('utf-8')
assert hashlib.sha256(new).hexdigest() == 'aa13ee8570833e3a9776afeca7d643ef46e5030e5e4ed386f40d2b3e92492eb0', 'v3.10 source mismatch'
p.write_bytes(new)
with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for name in ['index.html', 'pure.html', 'banana-blitz-theme.mp3', 'blade-step-theme.mp3', 'formations-theme.mp3']:
        z.write(out / name, name)
print('ROOTED v3.10', hashlib.sha256(new).hexdigest())
