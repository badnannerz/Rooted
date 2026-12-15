"""Opt-in standalone Pure 10-shape prototype, based on ROOTED v2.37. Not the production build."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'prototype-dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v237' not in sys.argv: subprocess.run([sys.executable,str(root/'build237.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='d8d65fd21385455660a0d1524d7364a38e20c1603f9e6bd59ea81cfd5fa6f072'
a=s.index('<script type="text/plain" id="f190-pure-engine">');b=s.index('</script>',a);j=s[a:b]
def rep(old,new):
 global j
 assert j.count(old)==1,(old,j.count(old));j=j.replace(old,new)
rep("F77_SH=['Circle','Triangle','Square','Moon','Pentagon','Hexagon','Heptagon']","F77_SH=['Circle','Triangle','Square','Moon','Pentagon','Hexagon','Heptagon','Lightning Bolt','Ninja Star','Star']")
rep('F77_ABILITY=[1,3,4,2,5,6,7].map(n=>`Initiative ${n}/7','F77_ABILITY=[1,3,4,2,5,6,7,8,9,10].map(n=>`Initiative ${n}/10')
rep('const F83_CORNERS=[1,3,4,2,5,6,7]','const F83_CORNERS=[1,3,4,2,5,6,7,8,9,10]')
rep('const F87_CORNERS=[1,3,4,2,5,6,7]','const F87_CORNERS=[1,3,4,2,5,6,7,8,9,10]')
rep('for(const row of F78_ATTACKS){row.length=0;', 'F78_ATTACKS.push([],[],[]);for(const row of F78_ATTACKS){row.length=0;')
rep("'Hex Legion','Sevenfold Court']","'Hex Legion','Sevenfold Court','Thunder Company','Shuriken Guard','Stellar Court']")
rep("'Prism','Hex','Crown']","'Prism','Hex','Crown','Thunder','Shuriken','Star']")
rep('F131_SLOTS=Array.from({length:8}', 'F131_SLOTS=Array.from({length:11}')
rep('if(u.speedMode&&c>7){','if(c>7){') # anchored extension; ordinary units retain original 1–7 curve.
rep('const F112_SHAPE_WEIGHTS=[null,[60,40,0,0,0,0,0],[40,35,25,0,0,0,0],[34,32,26,8,0,0,0],[29,28,25,18,0,0,0],[23,21,22,22,12,0,0],[18,17,18,20,17,8,2]]','const F112_SHAPE_WEIGHTS=[null,[45,35,20],[30,25,20,16,9],[21,20,18,16,12,9,4],[15,15,15,14,12,10,8,7,4],[12,12,12,12,12,10,9,9,7,5],[8,9,10,11,12,12,11,10,9,8]]')
rep('for(let i=0;i<7;i++){r-=w[i];if(r<0)return F83_CORNERS.indexOf(i+1)}return F83_CORNERS.indexOf(t+1)','for(let i=0;i<w.length;i++){r-=w[i];if(r<0)return F83_CORNERS.indexOf(i+1)}return F83_CORNERS.indexOf(w.length)')
rep('c.some(v=>!Number.isInteger(v)||v<1||v>7)','c.some(v=>!Number.isInteger(v)||v<1||v>F83_CORNERS.length)')
rep('for(let sh=0;sh<7;sh++)','for(let sh=0;sh<F83_CORNERS.length;sh++)')
# Extend shape choices without increasing army size or changing shape-pattern mastery caps.
rep('const p192Shapes=Array.from({length:7}','const p192Shapes=Array.from({length:10}')
rep('vals.every(n=>n>=1&&n<=7)','vals.every(n=>n>=1&&n<=10)')
j=j.replace('v+span<=7','v+span<=10')
rep('Math.max(...f174Indices(b.length,k))*v<=6','Math.max(...f174Indices(b.length,k))*v<=9')
rep('Math.floor(6/span)','Math.floor(9/span)')
rep('Math.min(s.start,7-span*step)','Math.min(s.start,10-span*step)')
rep('Math.min(s.start,7-span)','Math.min(s.start,10-span)')
rep('allowed=Array.from({length:7}','allowed=Array.from({length:10}')
rep('for(let s=1;s<=7;s++)add(\'same\'','for(let s=1;s<=10;s++)add(\'same\'')
j=j.replace('for(let start=1;start<=7;start++)','for(let start=1;start<=10;start++)').replace('start+step*(n-1)<=7','start+step*(n-1)<=10').replace('start+step*(n-1)/2<=7','start+step*(n-1)/2<=10').replace('ss.some(s=>s<1||s>7)','ss.some(s=>s<1||s>10)')
# All shape pairs in the original atlas, not just the first seven shapes.
# Override guide's outdated shop labels and add precise current odds.
rep("['','Circle / Moon','Triangle (25%)','Square (8%)','Square more common (18%)','Pentagon (12%)','Hexagon (8%) / Heptagon (2%)'][t]","['','Circle / Moon / Triangle','Square / Pentagon','Hexagon / Heptagon','Lightning Bolt / Ninja Star','Star','All ten shapes'][t]")
rep("...Array.from({length:7},(_,i)=>F77_SH[F83_CORNERS.indexOf(i+1)])","...Array.from({length:10},(_,i)=>F77_SH[F83_CORNERS.indexOf(i+1)])")
rep("...F112_SHAPE_WEIGHTS[t].map(w=>w+'%')","...Array.from({length:10},(_,i)=>(F112_SHAPE_WEIGHTS[t][i]||0)+'%')")
rep("ROOTED PURE · v2.37 prototype","PURE · TEN-SHAPE PROTOTYPE")
# Expand current attack order diagram bounds and colors.
rep("'#d6c378'],rows=F131_SLOTS","'#d6c378','#f0d05a','#b2a2dc','#e6a25f'],rows=F131_SLOTS")
rep('viewBox="0 0 340 201"','viewBox="0 0 340 276"')
rep('M117 195H327','M117 270H327');rep('x="222" y="195"','x="222" y="270"')
rep('Heptagon; one through seven attacks per cycle','Heptagon, Lightning Bolt, Ninja Star, Star; one through ten attacks per cycle')
# Update shape stat reference arrays where the length is shape count.
j=j.replace('Array.from({length:7},(_,i)=>{const sh=F83_CORNERS.indexOf(i+1)','Array.from({length:10},(_,i)=>{const sh=F83_CORNERS.indexOf(i+1)')
s=s[:a]+j+s[b:];p.write_text(s,encoding='utf-8'); print('Pure 10 prototype',hashlib.sha256(s.encode()).hexdigest())
