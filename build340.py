from pathlib import Path
import hashlib, subprocess, sys, zipfile, json
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build339.py'),str(out),str(archive)],check=True)
manifest=json.loads((root/'audio340.json').read_text())
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='ee9261d8d868de9d7a248b294329cca4a8684497e4cbf17eb4c5860aaca61b01'
s=old.decode('utf-8').replace('v3.39','v3.40').replace("F171_VERSION='3.39","F171_VERSION='3.40")
for stem,info in manifest.items():
    assert stem+'.mp3' in s
    s=s.replace(stem+'.mp3',stem+'-hq.mp3')
    audio=b''.join((root/f'audio340/{stem}.part{i}').read_bytes() for i in range(1,len(info['parts'])+1))
    assert len(audio)==info['bytes']
    assert hashlib.sha256(audio).hexdigest()==info['sha256']
    (out/(stem+'-hq.mp3')).write_bytes(audio)
    (out/(stem+'.mp3')).unlink(missing_ok=True)
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='1cd98b4ed3993bd3a04d97cc9709adfa50534444d4b3f3a446ad88696826397c'
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in sorted(['index.html','pure.html','arcade-cozy-hq-loop.mp3','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3','binary-grove-hq.mp3']+[stem+'-hq.mp3' for stem in manifest]):
        z.write(out/name,name)
print('ROOTED v3.40',hashlib.sha256(new).hexdigest())
