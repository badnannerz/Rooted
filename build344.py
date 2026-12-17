from pathlib import Path
import hashlib, subprocess, sys, zipfile, zlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build343.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='874d97189727edb75349cbfe6a169553c945a7d761d7944d0c28d2d5145c029e'
js=zlib.decompress((root/'r344.js.zlib').read_bytes())
assert hashlib.sha256(js).hexdigest()=='d5240f63243b6a7177c04d822346076119efd7dd3a94dd0ad560d1a5e1bd374b'
s=old.decode('utf-8').replace('v3.43','v3.44').replace("F171_VERSION='3.43","F171_VERSION='3.44")
s+='\n<style>#r344-panel textarea{width:100%;box-sizing:border-box;background:#17242b;color:#f3e6ce;border:1px solid #9e8055;border-radius:6px;padding:8px;font:inherit;resize:vertical}#r344-panel label{display:block}#r344-panel small{display:block}#r344-panel hr{border:0;border-top:1px solid #9e805566;margin:10px 0}</style>\n<script>\n'+js.decode('utf-8')+'\n</script>\n'
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='b2d721aa4603faba3f9fe402faa4598e91d5e93ff0f3dce32cb6a0ece14a22fe'
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for item in sorted(out.iterdir()):
        if item.is_file() and item.suffix in ('.html','.mp3'):z.write(item,item.name)
print('ROOTED v3.44',hashlib.sha256(new).hexdigest())
