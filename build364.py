from pathlib import Path
import base64, hashlib, json, lzma, subprocess, sys, zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build363.py'),str(out),str(archive)],check=True)
p=out/'index.html'; old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='b934699685a3d99cd841984e8716f844696f939cb17ae4314c0756dc10d86ac3'
data=''.join((root/f'rooted364.delta.part{i}').read_text().strip() for i in range(1,4))
assert hashlib.sha256(data.encode()).hexdigest()=='2098a7d0fdcca0079663a00e8e7998843f5352a7596c3cb1e47116bcb41dc663'
s=old.decode()
for a,b,v in reversed(json.loads(lzma.decompress(base64.b64decode(data)))):
    s=s[:a]+v+s[b:]
new=s.encode()
assert hashlib.sha256(new).hexdigest()=='4470d8416bf90dba866bf5be3027e2a4535fc16db33d469ea765acec569693b5'
p.write_bytes(new);print('ROOTED v3.64 SHA-256',hashlib.sha256(new).hexdigest())
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for item in sorted(out.iterdir()):
        if item.is_file() and item.suffix in ('.html','.mp3'): z.write(item,item.name)
