"""ROOTED v2.82: once-per-defender retaliation and specialized guards."""
from pathlib import Path
import hashlib,sys,subprocess,json,zlib,base64
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build281.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='a1f4a3a93f4b9e53505ff3f2fe9a8d310c80e0ba9bf356cb3f20aa9ca74797bd'
raw=(root/'patch282.b64').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='de88228b98980f0ff545408647e8f96ee5df23b0943f10337bcea34cc0ede824'
for offset,length,replacement in reversed(json.loads(zlib.decompress(base64.b64decode(raw)))): s=s[:offset]+replacement+s[offset+length:]
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='a9004f37c7e603bcc80daf164528431bc5ab9f5274ca1c55270217a56af43cc1',actual
p.write_text(s,encoding='utf-8');print(actual)
