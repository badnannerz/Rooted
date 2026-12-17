from pathlib import Path
import hashlib, subprocess, sys, zipfile, json, base64, zlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build333.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='16819c2271988d6c84b52db836c23fa8845b5dda42b44d67d7cd364a56fa9082'
data=(root/'color334.b64').read_bytes()
assert hashlib.sha256(data).hexdigest()=='cd5cc5f917840eb0cf5b8bc8155a56f03f62e86cf6b814d10c6d08e52e4abe71'
s=old.decode('utf-8')
for a,b in json.loads(zlib.decompress(base64.b64decode(data))):
    assert s.count(a)==1,a
    s=s.replace(a,b)
s=s.replace('v3.33','v3.34').replace("F171_VERSION='3.33","F171_VERSION='3.34")
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='58901d525dab76b7a176a29192a7f23d4b3308718a3063788875d4658ddc24bc'
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in sorted(['index.html','pure.html','arcade-cozy.mp3','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3','binary-grove.mp3','hub-world.mp3','chromatic-woods.mp3','ironroot-mountains.mp3','confluence-valley.mp3','astral-marsh.mp3','gilded-citadel.mp3','shattered-expanse.mp3','eternal-root.mp3']):
        z.write(out/name,name)
print('ROOTED v3.34',hashlib.sha256(new).hexdigest())
