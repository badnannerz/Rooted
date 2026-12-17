from pathlib import Path
import hashlib, subprocess, sys, zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build348.py'),str(out),str(archive)],check=True)
p=out/'index.html';old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='dd526936226c0fee91df91780bf8d23070861c8dae2357bf1bcbe222b67cc723'
s=old.decode().replace('v3.48','v3.49').replace("F171_VERSION='3.48","F171_VERSION='3.49")
for a,b in [('Secondary mutual affinity remains neutral.','Secondary mutual affinity follows the Pure counter cycle described below.'),('Green, Orange and Purple retain neutral mutual affinity.','Green, Orange and Purple use the Phase 2 counter cycle described below.'),('These adjustments target approximately equal secondary-color win rates, not a guaranteed result in every formation.','These historical Purple damage adjustments remain in effect alongside the new counter cycle.'),("(c===4?p196Guide():'')","([2,4,5].includes(c)?p196Guide():'')"),('SHAPE MATCHUP|SPLASH|ARMOR|RETALIATION/i.test(k)','SHAPE MATCHUP|SECONDARY COUNTER|LADDER COUNTER|SPLASH|ARMOR|RETALIATION/i.test(k)')]:
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
s+='\n<script>\n'+(root/'r349.js').read_text()+'\n</script>\n'
new=s.encode();assert hashlib.sha256(new).hexdigest()=='7f9b1e185bcc2b532e70428b50f51a7cdc98594084bd54519addee3ff88535a8';p.write_bytes(new);print(hashlib.sha256(new).hexdigest())
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for item in sorted(out.iterdir()):
  if item.is_file() and item.suffix in ('.html','.mp3'):z.write(item,item.name)
