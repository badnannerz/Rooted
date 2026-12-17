from pathlib import Path
import hashlib, subprocess, sys, zipfile, json, base64, zlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build331.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='48b5b38a5c034f8bf8835b63d2626bea70290f426f21cfe37d354022bb7536ae'
s=old.decode('utf-8')
for a,b in json.loads(zlib.decompress(base64.b64decode((root/'shape332.b64').read_bytes()))):
    assert s.count(a)==1,a
    s=s.replace(a,b)
s=s.replace('v3.31','v3.32').replace("F171_VERSION='3.31","F171_VERSION='3.32")
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='8c076a72798530d2e1a1035dca43217668c299d485897f17d5d03eb5b34ee4d8'
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in sorted(['index.html','pure.html','arcade-cozy.mp3','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3','binary-grove.mp3','hub-world.mp3','chromatic-woods.mp3','ironroot-mountains.mp3','confluence-valley.mp3','astral-marsh.mp3','gilded-citadel.mp3','shattered-expanse.mp3','eternal-root.mp3']):
        z.write(out/name,name)
print('ROOTED v3.32',hashlib.sha256(new).hexdigest())
