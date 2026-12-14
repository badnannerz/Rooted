from pathlib import Path
import sys, subprocess, hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
subprocess.run([sys.executable,str(root/'build174.py'),str(out),str(archive)],check=True)
p=out/'index.html'
s=p.read_text(encoding='utf-8')
s=s.replace('v1.74','v1.75').replace("F171_VERSION='1.74'","F171_VERSION='1.75'")
marker="click('arcadeTravel36',fastArcade36);"
assert s.count(marker)==1
s=s.replace(marker,(root/'layout175.js').read_text(encoding='utf-8')+'\n'+marker,1)
p.write_text(s,encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='f54b5b2e9798c525ee29b91bb02e733afc9f209fdd6f82751bd7d2b4465cef53','Unexpected release HTML hash'
print('ROOTED v1.75 verified')
