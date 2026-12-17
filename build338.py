from pathlib import Path
import hashlib, subprocess, sys, zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build337.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='9b748acd9a32cd31742ee3616b6b2d7a649fee16e01d8992d75e9002df2f9a55'
s=old.decode('utf-8')
assert s.count('arcade-cozy-loop.mp3')==1
s=s.replace('arcade-cozy-loop.mp3','arcade-cozy-hq-loop.mp3').replace('v3.37','v3.38').replace("F171_VERSION='3.37","F171_VERSION='3.38")
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='968b991280a7bf1ed25d136a83b713640184b04be609cfb175dbf25f75bf84a3'
p.write_bytes(new)
audio=b''.join((root/f'arcade-cozy-hq-loop.part{i}').read_bytes() for i in (1,2))
assert hashlib.sha256(audio).hexdigest()=='a6eee223bee0b945abd599516918cd64a9e8776fdfc3aa373851b624dbac60ac'
(out/'arcade-cozy-hq-loop.mp3').write_bytes(audio)
(out/'arcade-cozy-loop.mp3').unlink(missing_ok=True)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in sorted(['index.html','pure.html','arcade-cozy-hq-loop.mp3','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3','binary-grove.mp3','hub-world.mp3','chromatic-woods.mp3','ironroot-mountains.mp3','confluence-valley.mp3','astral-marsh.mp3','gilded-citadel.mp3','shattered-expanse.mp3','eternal-root.mp3']):
        z.write(out/name,name)
print('ROOTED v3.38',hashlib.sha256(new).hexdigest())
