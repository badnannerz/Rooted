from pathlib import Path
import hashlib, subprocess, sys, zipfile, zlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build344.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='b2d721aa4603faba3f9fe402faa4598e91d5e93ff0f3dce32cb6a0ece14a22fe'
s=old.decode('utf-8').replace('v3.44','v3.45').replace("F171_VERSION='3.44","F171_VERSION='3.45")
assert s.count('F102_UP=[0,5,7,9,11,13]')==1
s=s.replace('F102_UP=[0,5,7,9,11,13]','F102_UP=[0,5,6,8,10,12]')
assert 'Math.min(10,round+2)+(round>5?(p.bonus||0):0)+(p.tier===6?2:0)' in s
s+='\n<style>.r345-lockgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(145px,1fr));gap:6px}.r345-lockgrid label{font-size:12px;padding:5px;border:1px solid #9e805544;border-radius:5px}.r345-choice{border:1px solid #9e805566;border-radius:8px;margin:8px 0;padding:8px}.r345-choice button[aria-pressed=true]{outline:2px solid #dfbd72}</style>\n<script>\n'+zlib.decompress((root/'r345.js.zlib').read_bytes()).decode('utf-8')+'\n</script>\n'
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='2d4a564d0132c0b58c00f757ed500b9fccade92977d317264e81b7e504424800'
print('ROOTED v3.45',hashlib.sha256(new).hexdigest())
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for item in sorted(out.iterdir()):
        if item.is_file() and item.suffix in ('.html','.mp3'):z.write(item,item.name)
