from pathlib import Path
import base64, hashlib, json, subprocess, sys, zipfile, zlib
root = Path(__file__).resolve().parent
out = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else root / 'dist'
archive = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else root / 'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable, str(root / 'build306.py'), str(out), str(archive)], check=True)
p = out / 'index.html'
old = p.read_bytes()
assert hashlib.sha256(old).hexdigest() == '01701184d84c1d5b1bff1eb2f7a6c3861b2ca643ad00f04858f26f2854d35871', 'v3.06 source mismatch'
ops = json.loads(zlib.decompress(base64.b64decode((root / 'rooted307-delta.md').read_bytes())))
lines = old.decode('utf-8').splitlines(keepends=True)
for i, j, content in reversed(ops):
    lines[i:j] = [content]
new = ''.join(lines).encode('utf-8')
assert hashlib.sha256(new).hexdigest() == 'da3a5179267fed313a364de24e3ab8f0b4370c2a11a4e3c0e784fe28ef8a4a06', 'v3.07 source mismatch'
p.write_bytes(new)
with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for name in ['index.html', 'pure.html', 'banana-blitz-theme.mp3', 'blade-step-theme.mp3', 'formations-theme.mp3']:
        z.write(out / name, name)
print('ROOTED v3.07', hashlib.sha256(new).hexdigest())
