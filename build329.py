from pathlib import Path
import hashlib, subprocess, sys, zipfile, json
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build328.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='749360fa59c250c73aae0a8660fef041c6644669883ce6ea3307ae1a9d667425'
s=old.decode('utf-8')
for a,b in json.loads((root/'grove329.json').read_text(encoding='utf-8')):
    assert s.count(a)==1,a
    s=s.replace(a,b)
s=s.replace('v3.28','v3.29').replace("F171_VERSION='3.28","F171_VERSION='3.29")
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='0baed7563fc99093ffdbc58d371f4d534cb85f9ca63bee9c31027f9b0f072cb0'
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in sorted(['index.html','pure.html','arcade-cozy.mp3','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3','binary-grove.mp3','hub-world.mp3','chromatic-woods.mp3','ironroot-mountains.mp3','confluence-valley.mp3','astral-marsh.mp3','gilded-citadel.mp3','shattered-expanse.mp3','eternal-root.mp3']):
        z.write(out/name,name)
print('ROOTED v3.29',hashlib.sha256(new).hexdigest())
