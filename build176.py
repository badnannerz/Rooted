from pathlib import Path
import sys, subprocess, hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
subprocess.run([sys.executable,str(root/'build175.py'),str(out),str(archive)],check=True)
p=out/'index.html'
s=p.read_text(encoding='utf-8')
s=s.replace('v1.75','v1.76').replace("F171_VERSION='1.75'","F171_VERSION='1.76'")
marker="click('arcadeTravel36',fastArcade36);"
assert s.count(marker)==1
for name in ['filter176.js','shape176.js']:
    s=s.replace(marker,(root/name).read_text(encoding='utf-8')+'\n'+marker,1)
p.write_text(s,encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='249d0ec82616d1e86e244d69c62c16539c20439a5e50f737e6ff15c57ff71861','Unexpected release HTML hash'
print('ROOTED v1.76 verified')
