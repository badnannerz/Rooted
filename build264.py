"""ROOTED v2.64: second wave of twelve Arcane Formations."""
from pathlib import Path
import base64, hashlib, json, subprocess, sys, zlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build263.py'),str(out),str(archive)],check=True)
p=out/'index.html'
s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='d2c60d7c2422e76e963de9354a557e413cb060f362689daea014c0b937643c8e'
ops=json.loads(zlib.decompress(base64.b64decode((root/'source264.delta.b64').read_text().strip())))
assert len(ops)==57
for i,j,r in reversed(ops):
    s=s[:i]+r+s[j:]
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='c04c1ad3af80e7d266d936e982fe4be74d9bc90c8cdd4ee381d5b7f98f70ac78',actual
p.write_text(s,encoding='utf-8')
print('ROOTED v2.64',actual)
