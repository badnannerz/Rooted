from pathlib import Path
import hashlib, subprocess, sys, zipfile, json, base64, zlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build336.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='6ebf9c89ec4e5d96e33f71a2b15ded544cfc0f2f6c5f5c9a224f179506935148'
data=(root/'journey337.b64').read_bytes()
assert hashlib.sha256(data).hexdigest()=='b3c8f8f4a75d7605b8498f1b5fcc4f36439a1030a0d93f63cdd258be7b550152'
patch=json.loads(zlib.decompress(base64.b64decode(data)))
s=old.decode('utf-8')
for a,b in patch['ops']:
    assert a in s,a
    s=s.replace(a,b)
s=s.replace('v3.36','v3.37').replace("F171_VERSION='3.36","F171_VERSION='3.37")
s+=patch['extra']
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='9b748acd9a32cd31742ee3616b6b2d7a649fee16e01d8992d75e9002df2f9a55'
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in sorted(['index.html','pure.html','arcade-cozy-loop.mp3','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3','binary-grove.mp3','hub-world.mp3','chromatic-woods.mp3','ironroot-mountains.mp3','confluence-valley.mp3','astral-marsh.mp3','gilded-citadel.mp3','shattered-expanse.mp3','eternal-root.mp3']):
        z.write(out/name,name)
print('ROOTED v3.37',hashlib.sha256(new).hexdigest())
