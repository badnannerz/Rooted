"""ROOTED v2.83: allow matching-color shape merges at every shop tier."""
from pathlib import Path
import hashlib,sys,subprocess
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build282.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='a9004f37c7e603bcc80daf164528431bc5ab9f5274ca1c55270217a56af43cc1'
start=s.index('id="f190-pure-engine"');a,s=s[:start],s[start:]
def rep(old,new):
 global s
 assert s.count(old)==1,(old[:150],s.count(old));s=s.replace(old,new)
rep("function f111MergeCost(scope='shape',a,b){return scope==='shape+color'?2:scope==='shape'||scope==='color'?1:Infinity;}","function p283Scope(scope,a,b){if(scope==='shape+color'&&a&&b&&p272ShapeColor(a.co,b.co)!=null&&!F87_COLORS.some(([x,y])=>a.co===x&&b.co===y||a.co===y&&b.co===x))return 'shape';return scope;}\nfunction f111MergeCost(scope='shape',a,b){scope=p283Scope(scope,a,b);return scope==='shape+color'?2:scope==='shape'||scope==='color'?1:Infinity;}")
rep("const l=f87List(p,z),mask=f121Mask(scope),cost=f111MergeCost(scope,l?.[i],l?.[j]);","const l=f87List(p,z),mask=f121Mask(p283Scope(scope,l?.[i],l?.[j])),cost=f111MergeCost(scope,l?.[i],l?.[j]);")
rep("if(z==='shop'&&p.tier<2&&!mix)return null;","")
rep("price=String(cost);return "+chr(96)+"<div class=\"f91modes f121modes\">","price=d.mergeScope==='shape+color'?'1–2':String(cost);return "+chr(96)+"<div class=\"f91modes f121modes\">")
rep('Shape-only shop merging unlocks at Tier 2.','Shape merges are available from Tier 1. With both traits selected, matching-color or hybrid-parent shape merges cost 1g if no color recipe applies.')
rep('shop merging is Normal-only, unlocks at Tier 2; caps 15/20/25/30/30. Shape, Number and Color each cost 1g; select any combination (1–3g).','shop merging is available at every tier for matching evolution and orientation. Shape or Color costs 1g; both cost 2g when the color changes, otherwise 1g for compatible shape merges.')
rep('Both: 2g. Select two compatible recruits.','Both: 1–2g (1g if only the shape changes). Select two compatible recruits.')
rep('Merge unavailable · Shape needs matching colors or hybrid + parent; Color needs a recipe. Check gold, evolution, orientation and corner cap.','Merge unavailable · use Shape for matching colors. Check gold, matching evolution and orientation, and the ten-corner cap.')
s=a+s;s=s.replace('v2.82','v2.83').replace("F171_VERSION='2.82","F171_VERSION='2.83")
actual=hashlib.sha256(s.encode()).hexdigest();assert actual=='a34deae7290d5d3a290c194308a3b8afe4e14c438b693426f52120770f5b7ace',actual;print(actual);p.write_text(s,encoding='utf-8')
