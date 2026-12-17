from pathlib import Path
import hashlib, subprocess, sys, zipfile, json, base64, zlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build323.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='4bd3bf82eae27db6c8c581cb3fae589724b4e77d881234bf6d7f3b3a20337e51'
s=old.decode('utf-8')
ops,css=json.loads(zlib.decompress(base64.b64decode((root/'rooted324-delta.md').read_bytes())))
for a,b in ops:
    assert s.count(a)==1,a
    s=s.replace(a,b)
s=s.replace('v3.23','v3.24').replace("F171_VERSION='3.23","F171_VERSION='3.24")+css
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='fb9fd5575b754925746cecd5f6cb9d1b93b4aabec956910e07209547b04292e1'
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in ['index.html','pure.html','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3','binary-grove.mp3','hub-world.mp3','chromatic-woods.mp3','ironroot-mountains.mp3','confluence-valley.mp3','astral-marsh.mp3','gilded-citadel.mp3','shattered-expanse.mp3','eternal-root.mp3']:
        z.write(out/name,name)
print('ROOTED v3.24',hashlib.sha256(new).hexdigest())
