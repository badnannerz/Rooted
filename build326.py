from pathlib import Path
import hashlib, subprocess, sys, zipfile, json
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build325.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='5971815788fe146beb9ff6ca8e2a030c9c7b3e78080ca631b0c1f488c47bb43e'
s=old.decode('utf-8')
a=s.index('function r324Rarity(e){')
b=s.index('\nfunction r325Rank',a)
s=s[:a]+(root/'rarity326.js').read_text(encoding='utf-8')+s[b:]
for a,b in json.loads((root/'rarity326-ui.json').read_text(encoding='utf-8')):
    assert s.count(a)==1,a
    s=s.replace(a,b)
s=s.replace('v3.25','v3.26').replace("F171_VERSION='3.25","F171_VERSION='3.26")
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='d4341f642e52e76154e669e9bdda2615263993045c6b8e31836c18e20b8e499c'
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in ['index.html','pure.html','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3','binary-grove.mp3','hub-world.mp3','chromatic-woods.mp3','ironroot-mountains.mp3','confluence-valley.mp3','astral-marsh.mp3','gilded-citadel.mp3','shattered-expanse.mp3','eternal-root.mp3']:
        z.write(out/name,name)
print('ROOTED v3.26',hashlib.sha256(new).hexdigest())
