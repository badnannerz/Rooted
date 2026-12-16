"""ROOTED v2.72: simplified Pure merge pricing and compatibility."""
from pathlib import Path
import hashlib,sys,subprocess,json,zlib,base64
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build271.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='492737aa32cc2ace8d6392c56175d71926d872cbd0ec4f4d4454cff32046f107'
raw=zlib.decompress(base64.b64decode((root/'merge272.b64').read_text()))
assert hashlib.sha256(raw).hexdigest()=='3fb0edd09890f57d5c71fd66b99ab0109bd576f144a5bc17e7598d41977aa7b2'
for a,b,n in json.loads(raw):
    assert s.count(a)==n,(a[:100],s.count(a))
    s=b.join(s.rsplit(a,1))
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='9eb3d8d13dd0c5d603407977121dcdd047ae290f52f56e5e1f98fa6e6c415a70',actual
p.write_text(s,encoding='utf-8');print(actual)
