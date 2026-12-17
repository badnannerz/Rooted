from pathlib import Path
import hashlib, subprocess, sys, zipfile, json
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build332.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='8c076a72798530d2e1a1035dca43217668c299d485897f17d5d03eb5b34ee4d8'
s=old.decode('utf-8')
a=s.index('// Shape rarity follows assembly difficulty:')
b=s.index('const R332_FLOOR=',a)
s=s[:a]+(root/'shape333.js').read_text(encoding='utf-8')+s[b:]
for a,b in json.loads((root/'shape333-ui.json').read_text(encoding='utf-8')):
    assert s.count(a)==1,a
    s=s.replace(a,b)
s=s.replace('v3.32','v3.33').replace("F171_VERSION='3.32","F171_VERSION='3.33")
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='16819c2271988d6c84b52db836c23fa8845b5dda42b44d67d7cd364a56fa9082'
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in sorted(['index.html','pure.html','arcade-cozy.mp3','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3','binary-grove.mp3','hub-world.mp3','chromatic-woods.mp3','ironroot-mountains.mp3','confluence-valley.mp3','astral-marsh.mp3','gilded-citadel.mp3','shattered-expanse.mp3','eternal-root.mp3']):
        z.write(out/name,name)
print('ROOTED v3.33',hashlib.sha256(new).hexdigest())
