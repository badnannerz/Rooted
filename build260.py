"""ROOTED v2.60: reconstruct tested 22-color expansion from v2.59.
source260.delta.b64 contains zlib-compressed UTF-8 JSON text splices [start,end,replacement].
Offsets are Unicode character offsets in the exact v2.59 HTML. No executable payload.
"""
from pathlib import Path
import base64, hashlib, json, subprocess, sys, zlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build259.py'),str(out),str(archive)],check=True)
p=out/'index.html'
s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='1fe9d160e2f2c4df0432e7ddc27ed98061d6294e64eb2f759636f2884f37f85e'
ops=json.loads(zlib.decompress(base64.b64decode((root/'source260.delta.b64').read_text().strip())))
assert len(ops)==113
for i,j,r in reversed(ops):
    s=s[:i]+r+s[j:]
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='37e2baa15203b6d6262ba20df8a9a99c1f48745972e246ca85324b787b28ab1a',actual
p.write_text(s,encoding='utf-8')
print('ROOTED v2.60',actual)
