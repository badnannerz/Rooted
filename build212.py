from pathlib import Path
import sys,subprocess,hashlib,json,zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v211' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build211.py'),str(out),str(archive)],check=True)
p=out/'index.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='f52fe0b2a443300397d364e69dbe11afaf14c17ca138f10b6f785478502a36e5'
s=p.read_text(encoding='utf-8').replace('v2.11','v2.12').replace("F171_VERSION='2.11","F171_VERSION='2.12")
for i,n,replacement in reversed(json.loads((root/'patch212.json').read_text(encoding='utf-8'))):
    s=s[:i]+replacement+s[i+n:]
assert hashlib.sha256(s.encode('utf-8')).hexdigest()=='689cbdaeab95709d97f394e024c0988123fd5da8fbcc5427ef18959c30efc0b1'
p.write_text(s,encoding='utf-8')
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
    for path in sorted(out.rglob('*')):
        if path.is_file():z.write(path,path.relative_to(out))
print('ROOTED v2.12',hashlib.sha256(p.read_bytes()).hexdigest())
