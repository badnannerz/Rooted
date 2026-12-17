from pathlib import Path
import base64, hashlib, json, subprocess, sys, zipfile, zlib
root = Path(__file__).resolve().parent
out = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive = Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build319.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='5b498ebc33ed8a2c32b2f1ed97e1e9138cb3b355b1fd3c2cc21cf9f3cd928841'
ops,css=json.loads(zlib.decompress(base64.b64decode((root/'rooted320-delta.md').read_bytes())))
s=old.decode('utf-8')
for a,b,n in ops:
    assert s.count(a)==n
    s=s.replace(a,b)
new=(s+css).encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='2c01d2179bd70e34b5897a00295463670e114d019aad52b959e7a68d8e8666b6'
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in ['index.html','pure.html','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3','binary-grove.mp3','hub-world.mp3','chromatic-woods.mp3','ironroot-mountains.mp3','confluence-valley.mp3','astral-marsh.mp3','gilded-citadel.mp3','shattered-expanse.mp3','eternal-root.mp3']:
        z.write(out/name,name)
print('ROOTED v3.20',hashlib.sha256(new).hexdigest())
