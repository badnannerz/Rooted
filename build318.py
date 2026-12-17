from pathlib import Path
import base64, hashlib, json, subprocess, sys, zipfile, zlib
root = Path(__file__).resolve().parent
out = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive = Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build314.py'),str(out),str(archive)],check=True)
p = out/'index.html'
old = p.read_bytes()
assert hashlib.sha256(old).hexdigest() == '44709ee74d4e3e8d14f8c5a06a979e3681cb981d1ebd76b41b08af5ed552144d'
ops = json.loads(zlib.decompress(base64.b64decode((root/'rooted318-delta.md').read_bytes())))
lines = old.decode('utf-8').splitlines(keepends=True)
for i,j,content in reversed(ops):
    lines[i:j] = [content]
new = ''.join(lines).encode('utf-8')
assert hashlib.sha256(new).hexdigest() == '0501788f4d79eeb5ff87895b195501845a7d40d46523c1e30e0a2ed31aeb4e5f'
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in ['index.html','pure.html','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3','binary-grove.mp3','hub-world.mp3','chromatic-woods.mp3','ironroot-mountains.mp3','confluence-valley.mp3','astral-marsh.mp3','gilded-citadel.mp3','shattered-expanse.mp3','eternal-root.mp3']:
        z.write(out/name,name)
print('ROOTED v3.18',hashlib.sha256(new).hexdigest())
