from pathlib import Path
import sys,subprocess,hashlib,json,zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v208' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build208.py'),str(out),str(archive)],check=True)
p=out/'index.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='21e1fe42ebfe70414cd43876197b9ec93c29c4cea9c651ee89ac66be0fff0c82'
s=p.read_text(encoding='utf-8').replace('v2.08','v2.09').replace("F171_VERSION='2.08","F171_VERSION='2.09")
for i,n,replacement in reversed(json.loads((root/'patch209.json').read_text(encoding='utf-8'))):
    s=s[:i]+replacement+s[i+n:]
assert hashlib.sha256(s.encode('utf-8')).hexdigest()=='baf27510c04a97a3a4024c5b54c39daa34d13268782701f7ef6a700d14ff32d0'
p.write_text(s,encoding='utf-8')
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
    for path in sorted(out.rglob('*')):
        if path.is_file():z.write(path,path.relative_to(out))
print('ROOTED v2.09',hashlib.sha256(p.read_bytes()).hexdigest())
