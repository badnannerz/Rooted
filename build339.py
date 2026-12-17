from pathlib import Path
import hashlib, subprocess, sys, zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build338.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='968b991280a7bf1ed25d136a83b713640184b04be609cfb175dbf25f75bf84a3'
s=old.decode('utf-8')
assert s.count('binary-grove.mp3')==1
s=s.replace('v3.38','v3.39').replace("F171_VERSION='3.38","F171_VERSION='3.39").replace('binary-grove.mp3','binary-grove-hq.mp3')
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='ee9261d8d868de9d7a248b294329cca4a8684497e4cbf17eb4c5860aaca61b01'
p.write_bytes(new)
audio=b''.join((root/f'binary-grove-hq.part{i}').read_bytes() for i in range(1,8))
assert hashlib.sha256(audio).hexdigest()=='09f71008a4e75b249b219f213f2a7d4393d20290421f4fa5e57970c86100d57e'
(out/'binary-grove-hq.mp3').write_bytes(audio)
(out/'binary-grove.mp3').unlink(missing_ok=True)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in sorted(['index.html','pure.html','arcade-cozy-hq-loop.mp3','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3','binary-grove-hq.mp3','hub-world.mp3','chromatic-woods.mp3','ironroot-mountains.mp3','confluence-valley.mp3','astral-marsh.mp3','gilded-citadel.mp3','shattered-expanse.mp3','eternal-root.mp3']):
        z.write(out/name,name)
print('ROOTED v3.39',hashlib.sha256(new).hexdigest())
