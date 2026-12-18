from pathlib import Path
import base64, hashlib, json, lzma, subprocess, sys, zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build349.py'),str(out),str(archive)],check=True)
p=out/'index.html'; old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='7f9b1e185bcc2b532e70428b50f51a7cdc98594084bd54519addee3ff88535a8'
data=''.join((root/f'rooted363.delta.part{i}').read_text().strip() for i in range(1,5))
assert hashlib.sha256(data.encode()).hexdigest()=='063bbe37287d914a2217222f2c790fedc26cf3be69a1e838e1cee4121473b8b1'
s=old.decode().replace('v3.49','v3.63').replace("F171_VERSION='3.49","F171_VERSION='3.63")
for a,b,v in reversed(json.loads(lzma.decompress(base64.b64decode(data)))):
    s=s[:a]+v+s[b:]
new=s.encode()
assert hashlib.sha256(new).hexdigest()=='b934699685a3d99cd841984e8716f844696f939cb17ae4314c0756dc10d86ac3'
p.write_bytes(new);print('ROOTED v3.63 SHA-256',hashlib.sha256(new).hexdigest())
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for item in sorted(out.iterdir()):
        if item.is_file() and item.suffix in ('.html','.mp3'): z.write(item,item.name)
