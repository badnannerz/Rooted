from pathlib import Path
import hashlib, subprocess, sys, zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build326.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='d4341f642e52e76154e669e9bdda2615263993045c6b8e31836c18e20b8e499c'
s=old.decode('utf-8')
a=".r322-grove-art:after{content:'';position:absolute;inset:0;pointer-events:none;background:linear-gradient(0deg,#03090870,transparent 35%),linear-gradient(90deg,transparent,#03090830 65%,#03090880);}"
b=".r322-grove-art:after{content:'';position:absolute;inset:0;pointer-events:none;background:linear-gradient(#03090826,#03090826),linear-gradient(270deg,#030908 0%,#030908ed 24%,#0309089c 47%,#03090809 78%),linear-gradient(0deg,#030908b0,transparent 34%);}\n@media(orientation:portrait){.r322-grove-art:after{background:linear-gradient(#03090826,#03090826),linear-gradient(180deg,#030908 0%,#030908e0 30%,#03090866 68%,#03090800 91%),linear-gradient(270deg,#03090875,transparent);}}"
assert s.count(a)==1
s=s.replace(a,b).replace('v3.26','v3.27').replace("F171_VERSION='3.26","F171_VERSION='3.27")
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=="f9a0cae48f3429eae83049ca2d18d8404284a8ea0d11bce5bbdd9bad8e274d65"
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in ['index.html','pure.html','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3','binary-grove.mp3','hub-world.mp3','chromatic-woods.mp3','ironroot-mountains.mp3','confluence-valley.mp3','astral-marsh.mp3','gilded-citadel.mp3','shattered-expanse.mp3','eternal-root.mp3']:
        z.write(out/name,name)
print('ROOTED v3.27',hashlib.sha256(new).hexdigest())
