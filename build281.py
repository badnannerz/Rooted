"""ROOTED v2.81: verified three-recruit alliances, targeting, Flip and exit updates."""
from pathlib import Path
import hashlib,sys,subprocess,json,zlib,base64
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv[1:]) else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build280.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='a085d5ddcdac71df9eb32593a1dfa7b6d3fc15dbf6e42f666bc6f8a0a12de37c'
raw=(root/'patch281.b64').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='97250a8c6c6b2fddd050096ed30e15481ad24603f2c092d6b694b5c50769759e'
patch=json.loads(zlib.decompress(base64.b64decode(raw)))
for offset,length,replacement in reversed(patch): s=s[:offset]+replacement+s[offset+length:]
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='a1f4a3a93f4b9e53505ff3f2fe9a8d310c80e0ba9bf356cb3f20aa9ca74797bd',actual
p.write_text(s,encoding='utf-8');print(actual)
