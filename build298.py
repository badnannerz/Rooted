from pathlib import Path
import base64, hashlib, json, subprocess, sys, zipfile, zlib
root = Path(__file__).resolve().parent
out = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else root / 'dist'
archive = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else root / 'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable, str(root / 'build297.py'), str(out), str(archive)], check=True)
p = out / 'index.html'
old = p.read_bytes()
assert hashlib.sha256(old).hexdigest() == '4e051fce871919ff25e964a937e289a15afd83631be7cf2f3f37b291fbc74b5d', 'v2.97 source mismatch'
ops = json.loads(zlib.decompress(base64.b64decode((root / 'rooted298-delta.md').read_bytes())))
lines = old.decode('utf-8').splitlines(keepends=True)
for i, j, content in reversed(ops):
    lines[i:j] = [content]
new = ''.join(lines).encode('utf-8')
assert hashlib.sha256(new).hexdigest() == 'e98f0f31ff89c8293ebd99ce5dcd18aa446df8582cb344efa046dfb607df3827', 'v2.98 source mismatch'
p.write_bytes(new)
with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for name in ['index.html', 'pure.html', 'banana-blitz-theme.mp3', 'blade-step-theme.mp3', 'formations-theme.mp3']:
        z.write(out / name, name)
print('ROOTED v2.98', hashlib.sha256(new).hexdigest())
