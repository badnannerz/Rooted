from pathlib import Path
import hashlib, subprocess, sys, zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build364.py'),str(out),str(archive)],check=True)
p=out/'index.html';old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='4470d8416bf90dba866bf5be3027e2a4535fc16db33d469ea765acec569693b5'
s=old.decode().replace('v3.64','v3.66').replace("F171_VERSION='3.64","F171_VERSION='3.66")
for a,b in [("opponent:'The First Root',ai:-2,hp:60,","opponent:'The First Root',ai:-2,hp:30,"),("['hpHalf','Finish with at least 30 HP']","['hpHalf','Finish with at least 15 HP']")]:
    assert s.count(a)==1
    s=s.replace(a,b)
new=s.encode()
assert hashlib.sha256(new).hexdigest()=='074aad2a4a4f5011616989009eb667f22aea7adac586460bc9ec9df5866a3631'
p.write_bytes(new);print('ROOTED v3.66 SHA-256',hashlib.sha256(new).hexdigest())
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for item in sorted(out.iterdir()):
        if item.is_file() and item.suffix in ('.html','.mp3'):z.write(item,item.name)
