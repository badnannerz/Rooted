from pathlib import Path
import hashlib, subprocess, sys, zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build321.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='a86d2f92c2c550601283ce89c11f0662ab09092b32a187be30281bac9e9e2bc1'
patch=(root/'grove322.patch').read_bytes()
assert hashlib.sha256(patch).hexdigest()=='3763b6b63e18fb7781e9f2a4bc1a453e13176306a33640d907475b212911b89d'
s=old.decode('utf-8').replace('v3.21','v3.22').replace("F171_VERSION='3.21","F171_VERSION='3.22")
new=s.encode('utf-8')+patch
assert hashlib.sha256(new).hexdigest()=='58bb98074e95969785218abb52094183a4831d244d403b62d1a2c128c7ccac82'
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in ['index.html','pure.html','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3','binary-grove.mp3','hub-world.mp3','chromatic-woods.mp3','ironroot-mountains.mp3','confluence-valley.mp3','astral-marsh.mp3','gilded-citadel.mp3','shattered-expanse.mp3','eternal-root.mp3']:
        z.write(out/name,name)
print('ROOTED v3.22',hashlib.sha256(new).hexdigest())
