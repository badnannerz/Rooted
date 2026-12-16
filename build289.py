from pathlib import Path
import hashlib,sys,subprocess,zlib,base64,json,zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build287.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='f4836e7288406f2e6608b1738a448fcf4c4682ce5add444d8450bb1771eff8c4'
raw=(root/'patch289.b64').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='856c982ae94255401114a3d6b84da3c15f13e2b855f4fcf8d14da27b4cb771f8'
for offset,length,replacement in reversed(json.loads(zlib.decompress(base64.b64decode(raw)))): s=s[:offset]+replacement+s[offset+length:]
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='5eefd053a8cd3f75f4a42aa4b581f34156d0c5444dece55663250c2a345a71c5',actual
p.write_text(s,encoding='utf-8')
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for name in ['index.html','pure.html','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3']: z.write(out/name,name)
print(actual)
