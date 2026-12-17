from pathlib import Path
import hashlib, subprocess, sys, zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build335.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='ec7210cf3fc780dc97041be2db1b22dc9b2e991749ee68442409827df1f4ed19'
s=old.decode('utf-8')
assert s.count('arcade-cozy-lite.mp3')==1
s=s.replace('arcade-cozy-lite.mp3','arcade-cozy-loop.mp3').replace('v3.35','v3.36').replace("F171_VERSION='3.35","F171_VERSION='3.36")
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='6ebf9c89ec4e5d96e33f71a2b15ded544cfc0f2f6c5f5c9a224f179506935148'
p.write_bytes(new)
audio=(root/'arcade-cozy-loop.mp3').read_bytes()
assert hashlib.sha256(audio).hexdigest()=='b9617d53e3834f6f20389db343398751fe3c0b9a5b167e6b19a0fc4124b9fcec'
(out/'arcade-cozy-loop.mp3').write_bytes(audio)
(out/'arcade-cozy-lite.mp3').unlink(missing_ok=True)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in sorted(['index.html','pure.html','arcade-cozy-loop.mp3','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3','binary-grove.mp3','hub-world.mp3','chromatic-woods.mp3','ironroot-mountains.mp3','confluence-valley.mp3','astral-marsh.mp3','gilded-citadel.mp3','shattered-expanse.mp3','eternal-root.mp3']):
        z.write(out/name,name)
print('ROOTED v3.36',hashlib.sha256(new).hexdigest())
