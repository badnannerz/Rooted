from pathlib import Path
import hashlib, subprocess, sys, zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build329.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='0baed7563fc99093ffdbc58d371f4d534cb85f9ca63bee9c31027f9b0f072cb0'
s=old.decode('utf-8')
a='function p287Render(){'
assert s.count(a)==1
s=s.replace(a,(root/'book330.js').read_text(encoding='utf-8')+a)
a="${g?`<details><summary>Example benefit</summary><p>${esc(f139Reward(g))}</p></details>`:''}"
b="${g?`<details><summary>Combat benefit</summary><p>${esc(r330Benefit(g,e))}</p></details>`:''}"
assert s.count(a)==1
s=s.replace(a,b)
a='${esc(p271Detail(k,desc))}'
b='${esc(r330Benefit({arcane:true,key:k}))}'
assert s.count(a)==1
s=s.replace(a,b)
s=s.replace('v3.29','v3.30').replace("F171_VERSION='3.29","F171_VERSION='3.30")
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='3f870d6b0cd5cc5119b7aa927cb47aa490f9cada94beaac63bec3b78ba6507d7'
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in sorted(['index.html','pure.html','arcade-cozy.mp3','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3','binary-grove.mp3','hub-world.mp3','chromatic-woods.mp3','ironroot-mountains.mp3','confluence-valley.mp3','astral-marsh.mp3','gilded-citadel.mp3','shattered-expanse.mp3','eternal-root.mp3']):
        z.write(out/name,name)
print('ROOTED v3.30',hashlib.sha256(new).hexdigest())
