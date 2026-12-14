from pathlib import Path
import sys, subprocess, hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
subprocess.run([sys.executable,str(root/'build170.py'),str(out),str(archive)],check=True)
p=out/'index.html'
s=p.read_text(encoding='utf-8')
marker="click('arcadeTravel36',fastArcade36);"
assert s.count(marker)==1
for old,new in [('Chronicles of Light v1.70','Chronicles of Light v1.71'),('Chronicles of Light v1.22 • KJV','Chronicles of Light v1.71 • KJV'),('<small>CHRONICLES OF LIGHT</small>','<small>CHRONICLES OF LIGHT · v1.71</small>')]:
    assert s.count(old)==1, old
    s=s.replace(old,new,1)
s=s.replace(marker,(root/'fieldguide171.js').read_text(encoding='utf-8')+'\n'+marker,1)
p.write_text(s,encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='dee8da313ab122fcb45218285ee4ca261ed2be32817f5139accb6fbf62aeffe5', 'Unexpected release HTML hash'
print('ROOTED v1.71 verified')
