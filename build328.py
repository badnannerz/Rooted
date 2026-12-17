from pathlib import Path
import hashlib, subprocess, sys, zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build327.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='f9a0cae48f3429eae83049ca2d18d8404284a8ea0d11bce5bbdd9bad8e274d65'
s=old.decode('utf-8')
ops=[("const cabinetThemes137={journey:","const cabinetThemes137={arcade:{src:'arcade-cozy.mp3'},journey:"),("return screen==='Blade & Step'?'blade':screen==='Banana Blitz'?'banana':'';}","return screen==='Blade & Step'?'blade':screen==='Banana Blitz'?'banana':(!battle&&S.area==='arcade'&&audioTrack()==='interior'?'arcade':'');}")]
for a,b in ops:
    assert s.count(a)==1
    s=s.replace(a,b)
s=s.replace('v3.27','v3.28').replace("F171_VERSION='3.27","F171_VERSION='3.28")
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='749360fa59c250c73aae0a8660fef041c6644669883ce6ea3307ae1a9d667425'
p.write_bytes(new)
audio=(root/'arcade-cozy.mp3').read_bytes()
assert hashlib.sha256(audio).hexdigest()=='880252bdfc3669e87b4a0a244118093cf62951b9baca95c64986ea20edfd8478'
(out/'arcade-cozy.mp3').write_bytes(audio)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in sorted(['index.html','pure.html','arcade-cozy.mp3','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3','binary-grove.mp3','hub-world.mp3','chromatic-woods.mp3','ironroot-mountains.mp3','confluence-valley.mp3','astral-marsh.mp3','gilded-citadel.mp3','shattered-expanse.mp3','eternal-root.mp3']):
        z.write(out/name,name)
print('ROOTED v3.28',hashlib.sha256(new).hexdigest())
