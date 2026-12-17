from pathlib import Path
import hashlib, subprocess, sys, zipfile, json
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build334.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='58901d525dab76b7a176a29192a7f23d4b3308718a3063788875d4658ddc24bc'
s=old.decode('utf-8')
for a,b in json.loads((root/'audio335.json').read_text(encoding='utf-8')):
    assert s.count(a)==1,a
    s=s.replace(a,b)
s=s.replace('v3.34','v3.35').replace("F171_VERSION='3.34","F171_VERSION='3.35")
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='ec7210cf3fc780dc97041be2db1b22dc9b2e991749ee68442409827df1f4ed19'
p.write_bytes(new)
audio=(root/'arcade-cozy-lite.mp3').read_bytes()
assert hashlib.sha256(audio).hexdigest()=='71565566793c3475104b778482b5fa70c5fc3a8deb76580b4e45e80a27a09c1a'
(out/'arcade-cozy-lite.mp3').write_bytes(audio)
(out/'arcade-cozy.mp3').unlink(missing_ok=True)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in sorted(['index.html','pure.html','arcade-cozy-lite.mp3','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3','binary-grove.mp3','hub-world.mp3','chromatic-woods.mp3','ironroot-mountains.mp3','confluence-valley.mp3','astral-marsh.mp3','gilded-citadel.mp3','shattered-expanse.mp3','eternal-root.mp3']):
        z.write(out/name,name)
print('ROOTED v3.35',hashlib.sha256(new).hexdigest())
