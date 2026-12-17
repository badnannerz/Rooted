from pathlib import Path
import hashlib, subprocess, sys, zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build340.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='1cd98b4ed3993bd3a04d97cc9709adfa50534444d4b3f3a446ad88696826397c'
s=old.decode('utf-8').replace('v3.40','v3.41').replace("F171_VERSION='3.40","F171_VERSION='3.41")
# Arena economy: no catch-up income in rounds 1–5, later shop upgrades +1g.
for a,b in [('F102_UP=[0,5,6,8,10,12]','F102_UP=[0,5,7,9,11,13]'),('Math.min(10,round+2)+(p.bonus||0)+(p.tier===6?2:0)','Math.min(10,round+2)+(round>5?(p.bonus||0):0)+(p.tier===6?2:0)'),('The existing loss bonus and Tier 6 +2g are included in the tier cap.','The loss bonus applies from recruitment round 6 onward; it and the Tier 6 +2g are included in the tier cap.')]:
    assert s.count(a)==1, a
    s=s.replace(a,b)
# Keep command and edge bindings; replace per-render pointer closures.
a=s.index('let drag=null;const sellButton=root.querySelector'); b=s.index('root.querySelectorAll(\'.f86party>.f86slot\')',a)
s=s[:a]+s[b:]
a=s.index("root.querySelectorAll('[data-zone]').forEach(b=>{const shape=",a); b=s.index('\nf77Render=function()',a)
s=s[:a]+'r341Bind(root)}'+s[b:]
# Remove microphone controls while preserving the underlying friend connection.
a=s.index('const voiceMenu74=friendMenu52;'); b=s.index('\nconst voiceUI74=',a)
s=s[:a]+s[b:]
# Small, readable corner count in shape SVG (all Pure views).
a=s.index('function f77Shape(u,combat=false)'); b=s.index('</text></svg>`}',a)
s=s[:b]+s[b:].replace('</text></svg>`}', '</text><text class="r341-corners" x="2" y="9" font-size="9" font-weight="800" fill="#fff" stroke="#111" stroke-width="1.5" paint-order="stroke">${p241Corner(u)}</text></svg>`}',1)
# Append after all existing render wrappers, but before closing body if present.
s+='\n<style>'+ (root/'r341.css').read_text()+'</style>\n<script>\n'+(root/'r341.js').read_text()+'\n</script>\n'
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='caf5caaa39f4be39875c3f295c99e5a29deed603ad615654bad882a728ff1a8b'
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for item in sorted(out.iterdir()):
        if item.is_file() and item.suffix in ('.html','.mp3'):z.write(item,item.name)
print('ROOTED v3.41',hashlib.sha256(new).hexdigest())
