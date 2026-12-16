"""ROOTED v2.61: apply verified Arcane release data delta."""
from pathlib import Path
import base64, hashlib, json, subprocess, sys, zlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build260.py'),str(out),str(archive)],check=True)
p=out/'index.html'
s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='37e2baa15203b6d6262ba20df8a9a99c1f48745972e246ca85324b787b28ab1a'
ops=json.loads(zlib.decompress(base64.b64decode((root/'source261.delta.b64').read_text().strip())))
assert len(ops)==75
for i,j,r in reversed(ops):
    s=s[:i]+r+s[j:]
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='03896569e5eb56fc5dd11266e46e3f42652cd7cb0eb47efa50bebf182602cdc5',actual
p.write_text(s,encoding='utf-8')
print('ROOTED v2.61',actual)
