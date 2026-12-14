from pathlib import Path
import sys, subprocess, hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
subprocess.run([sys.executable,str(root/'build178.py'),str(out),str(archive)],check=True)
p=out/'index.html'
s=p.read_text(encoding='utf-8')
s=s.replace('v1.78','v1.79').replace("F171_VERSION='1.78'","F171_VERSION='1.79'")
marker="click('arcadeTravel36',fastArcade36);"
assert s.count(marker)==1
s=s.replace(marker,(root/'balance179.js').read_text(encoding='utf-8')+'\n'+marker,1)
p.write_text(s,encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='afa744347ee30bbc226bf2a7c85a5c116a7882db260414e9842ed25e38ea06d5','Unexpected release HTML hash'
print('ROOTED v1.79 verified')
