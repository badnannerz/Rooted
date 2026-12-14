from pathlib import Path
import sys, subprocess, hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
subprocess.run([sys.executable,str(root/'build173.py'),str(out),str(archive)],check=True)
p=out/'index.html'
s=p.read_text(encoding='utf-8')
s=s.replace('v1.73','v1.74').replace("F171_VERSION='1.73'","F171_VERSION='1.74'")
marker="click('arcadeTravel36',fastArcade36);"
assert s.count(marker)==1
s=s.replace(marker,(root/'quick174.js').read_text(encoding='utf-8')+'\n'+marker,1)
p.write_text(s,encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='b1cf1637703c8a0bbbb3dbb13a1e8a67c46193e8cceda46c3052227809ee3105','Unexpected release HTML hash'
print('ROOTED v1.74 verified')
