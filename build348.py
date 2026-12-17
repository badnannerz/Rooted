from pathlib import Path
import hashlib, subprocess, sys, zipfile, zlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build347.py'),str(out),str(archive)],check=True)
p=out/'index.html'; old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='5f9c543f15122161402a4f49d2e6c4e16f1668a528009da5837c3acad66ecab9'
s=old.decode().replace('v3.47','v3.48').replace("F171_VERSION='3.47","F171_VERSION='3.48")
js=zlib.decompress((root/'r348.js.zlib').read_bytes())
assert hashlib.sha256(js).hexdigest()=='9460fa91c1d452d52c725cbb501ce2064b43af1da81db3e9db963a012c9823b2'
s+='\n<style>#r348-tabs button[aria-pressed=true]{outline:2px solid #dfbd72}#r348-counters[hidden],#fg171 main>[hidden],#r344-panel label[hidden]{display:none!important}</style>\n<script>\n'+js.decode()+'\n</script>\n'
p.write_text(s);assert hashlib.sha256(p.read_bytes()).hexdigest()=='dd526936226c0fee91df91780bf8d23070861c8dae2357bf1bcbe222b67cc723'
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for item in sorted(out.iterdir()):
  if item.is_file() and item.suffix in ('.html','.mp3'):z.write(item,item.name)
