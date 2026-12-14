from pathlib import Path
import sys, subprocess, hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
subprocess.run([sys.executable,str(root/'build176.py'),str(out),str(archive)],check=True)
p=out/'index.html'
s=p.read_text(encoding='utf-8')
marker="click('arcadeTravel36',fastArcade36);"
assert s.count(marker)==1
for previous,version,name in [('1.76','1.77','tap177.js'),('1.77','1.78','total178.js')]:
    s=s.replace('v'+previous,'v'+version).replace("F171_VERSION='"+previous+"'","F171_VERSION='"+version+"'")
    s=s.replace(marker,(root/name).read_text(encoding='utf-8')+'\n'+marker,1)
p.write_text(s,encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='7b76f23fe319daef488b7af0277bc90f5222be5b7424fb03b8bec94e01061363','Unexpected release HTML hash'
print('ROOTED v1.78 verified')
