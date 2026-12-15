"""v2.38: shared Moon art, Speed-specific Bolt, new shapes/alliances and wide formations."""
from pathlib import Path
import sys,hashlib,subprocess,re
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
prototype='--prototype' in sys.argv
if '--local' not in sys.argv:
 subprocess.run([sys.executable,str(root/('build_pure10.py' if prototype else 'build237.py')),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(); oldhash=hashlib.sha256(s.encode()).hexdigest()
assert oldhash==('f30e180c0df990f35a597b06b5c1d7d18b1b2035b5a899f8d8bfd5d01abe797a' if prototype else 'd8d65fd21385455660a0d1524d7364a38e20c1603f9e6bd59ea81cfd5fa6f072'),oldhash
s=s.replace('v2.37','v2.38').replace("F171_VERSION='2.37","F171_VERSION='2.38")
def rep(s,o,n,count=1):
 assert s.count(o)==count,(o[:140],s.count(o));return s.replace(o,n)
s=rep(s,'M34 3 A22 22 0 1 0 34 45 Q12 24 34 3 Z','M19.48 2.47 A22 22 0 1 0 45.53 28.52 A18.5 18.5 0 0 1 19.48 2.47 Z',2)
s=rep(s,'M16 -8 A9 9 0 1 0 16 8 Q6 0 16 -8 Z','M10.15 -8.81 A9 9 0 1 0 20.81 1.85 A7.57 7.57 0 0 1 10.15 -8.81 Z',2)
s=rep(s,'x="${u.sh===3?15:24}" y="${u.sh===1?34:30}"','x="${u.sh===3?17:24}" y="${u.sh===3?35:u.sh===1?34:30}"',2)
a=s.index('<script type="text/plain" id="f190-pure-engine">');b=s.index('</script>',a);j=s[a:b]
def r(o,n,count=1):
 global j;j=rep(j,o,n,count)
# Speed swaps heptagon art at the existing 7-corner ID, never changes the ID or stat curve.
bolt='M20 3 37 3 28 19 40 19 12 45 19 27 7 27Z'
octagon='<polygon points="15.58,3.67 32.42,3.67 44.33,15.58 44.33,32.42 32.42,44.33 15.58,44.33 3.67,32.42 3.67,15.58"/>'
star='M24 2 30 19 40 23 45 38 28 35 19 42 3 39 15 25 14 14Z'
r('<path d="M22 3 38 3 28 18 39 18 12 45 19 28 7 28 15 10Z"/>',octagon)
r('M24 2 29.14 17.87 31.88 22.61 43.05 35 26.74 31.52 21.26 31.52 4.95 35 16.12 22.61 18.86 17.87Z',star)
r('function f77Shape(u,combat=false){const shape=','function f77Shape(u,combat=false){const shape=u.speedMode&&u.sh===6?\'<path d="'+bolt+'"/>\':')
# Preserve native shapes outside scoped Speed battles, even in prototype.
old=j[j.index('function p234Scope(fn)'):j.index('function p213Shape',j.index('function p234Scope(fn)'))]
new='''let P238_SPEED=false;
function p234Scope(fn){if(P238_SPEED)return fn();const lists=F83_CORNERS.length===10?[]:[[F83_CORNERS,[8,9,10]],[F77_SH,['Octagon','Ninja Star','Star']],[F149_SHAPE_HOST,['Octagonal Citadel','Shuriken Guard','Stellar Court']],[F149_SHAPE_THEME,['Octant','Shuriken','Star']],[F131_SLOTS,[8,9,10].map(n=>Array.from({length:n},(_,i)=>12*n+Math.floor(i*(420-12*n)/n)))]];for(const [a,v] of lists)a.push(...v);const keep=[F77_SH[6],F149_SHAPE_HOST[7],F149_SHAPE_THEME[7]];F77_SH[6]='Lightning Bolt';F149_SHAPE_HOST[7]='Thunder Squadron';F149_SHAPE_THEME[7]='Thunder';P238_SPEED=true;try{return fn()}finally{P238_SPEED=false;[F77_SH[6],F149_SHAPE_HOST[7],F149_SHAPE_THEME[7]]=keep;for(const [a,v] of lists)a.length-=v.length}}
'''
r(old,new)
if prototype:
 r("'Heptagon','Lightning Bolt','Ninja Star','Star'","'Heptagon','Octagon','Ninja Star','Star'") # only pure F77_SH, speed script separately
 r("'Sevenfold Court','Thunder Company','Shuriken Guard','Stellar Court'","'Sevenfold Court','Octagonal Citadel','Shuriken Guard','Stellar Court'")
 r("'Crown','Thunder','Shuriken','Star'","'Crown','Octant','Shuriken','Star'")
 j=j.replace('Hexagon / Heptagon','Hexagon / Heptagon').replace('Lightning Bolt / Ninja Star','Octagon / Ninja Star').replace('Heptagon, Lightning Bolt, Ninja Star, Star','Heptagon, Octagon, Ninja Star, Star')
# Alternating pairs each have a distinct name plus an existing tactical family. Existing pairs unaffected except Speed Bolt.
old="function f115ShapeStyle(a,b){return F115_SHAPE_STYLES[[F83_CORNERS[a],F83_CORNERS[b]].sort((x,y)=>x-y).join(',')]||null}"
new='''const P238_MOTIFS=['','Orbit','Moon','Spear','Square','Prism','Hex','Crown','Octant','Shuriken','Stellar'];
const P238_STYLES={};
function p238Style(lo,hi,bolt=false){const motif=bolt&&lo===7?'Thunder':P238_MOTIFS[lo];const family=hi===7?['Thunderclap','finish',.70,.20,.10]:hi===8?['Fortress','directGuard',.10,.50,.40]:hi===9?['Blade','pierce',.65,.20,.15]:['Constellation','multiGuard',.35,.40,.25];const [suffix,key,a,h,armor]=family;return {name:motif+' '+suffix,a,h,armor,key:hi===9&&lo%2===0?'wound':hi===8&&lo%2===0?'splashGuard':key,factor:hi===7?.85:.9};}
for(let hi=8;hi<=10;hi++)for(let lo=1;lo<hi;lo++)P238_STYLES[lo+','+hi]=p238Style(lo,hi);
function f115ShapeStyle(a,b){const [lo,hi]=[F83_CORNERS[a],F83_CORNERS[b]].sort((x,y)=>x-y),k=lo+','+hi;if(P238_SPEED&&(lo===7||hi===7))return p238Style(lo,hi,true);return P238_STYLES[k]||F115_SHAPE_STYLES[k]||null;}
'''
r(old,new)
if prototype:
 r('for(const [k,r] of Object.entries(F115_SHAPE_STYLES)){','for(const [k,r] of Object.entries({...F115_SHAPE_STYLES,...P238_STYLES})){',1)
# Same-shape stat budget emphasis, with no new multiplier. Bolt offensive, octagon defensive, ninja precision, star balanced.
old='function f164Same(sh,n){const c=F83_CORNERS[sh],t=f164Budget(Array(n).fill(c),n),m=f165Cohesion(c,n);return {a:t*.47*m,h:Math.max(t*.60,F82_COMMON[n]+Math.min(8,Math.max(0,c-2)*1.5))*m,armor:Math.max(t*.12,Math.min(4,Math.max(0,c-2)*.75))*m};}'
new='''function f164Same(sh,n){const c=F83_CORNERS[sh],t=f164Budget(Array(n).fill(c),n),m=f165Cohesion(c,n),b={a:t*.47*m,h:Math.max(t*.60,F82_COMMON[n]+Math.min(8,Math.max(0,c-2)*1.5))*m,armor:Math.max(t*.12,Math.min(4,Math.max(0,c-2)*.75))*m};if(c===7&&P238_SPEED){const d=b.h*.18;b.h-=d;b.a+=d;}else if(c===8){const d=b.a*.22;b.a-=d;b.h+=d*.55;b.armor+=d*.45;}else if(c===9){const d=b.h*.12;b.h-=d;b.a+=d;}else if(c===10){const d=b.armor*.20;b.armor-=d;b.a+=d*.45;b.h+=d*.55;}return b;}'''
r(old,new)
# Wide patterns: steps 4 and 5; true exact sequences only. Three-unit mirrored patterns already count as Grand; add regular pyramid bonus for wide ABA only (instead of alternating ordinary bonus).
r("[1,2,3].includes(Math.abs(d))","[1,2,3,4].includes(Math.abs(d))",2)
# Retain old classification of 3 ABA in other contexts; wide skip-4 three-pyramid gets a regular pyramid plus matching grand.
r('Number.isInteger(m)&&m>=2&&[1,2,3,4].includes(Math.abs(d))','Number.isInteger(m)&&(m>=2||(m===1&&Math.abs(d)===4))&&[1,2,3,4].includes(Math.abs(d))')
r("['Alternating shapes',3,(a,u)=>u[0].sh!==u[1].sh&&u.every((x,i)=>x.sh===u[i%2].sh)","['Alternating shapes',3,(a,u)=>u[0].sh!==u[1].sh&&!(u.length===3&&Math.abs(F83_CORNERS[u[0].sh]-F83_CORNERS[u[1].sh])===4)&&u.every((x,i)=>x.sh===u[i%2].sh)")
r("['Pyramid',5,(a,u)=>{return f148Shape(u.map(x=>F83_CORNERS[x.sh]))==='peak'}","['Pyramid',3,(a,u)=>{return f148Shape(u.map(x=>F83_CORNERS[x.sh]))==='peak'}")
r("name==='Pyramid'?[0,0,0,0,0,18,0,54]","name==='Pyramid'?[0,0,0,5,0,18,0,54]")
r("return step===3?' – Wide Variation'","return step===4?' – Great Leap':step===3?' – Wide Variation'")
r('return Math.min(5,Math.min(...c)+extra)','return Math.min(step===4?7:5,Math.min(...c)+extra)')
r('let P212_WIDE=[[0,0,0],[0,0,0],[0,.24,.24],[0,.24,.33]]','let P212_WIDE=[[0,0,0,0],[0,0,0,.10],[0,.24,.24,.30],[0,.24,.33,.39]]')
# In ten-shape prototype expose wide legal patterns in Lab and catalog. On 7-shape regular, step-4/5 triple pyramid still fits but leave its UI unchanged except artwork.
if prototype:
 r('for(let step of [1,2,3])','for(let step of [1,2,3,4])')
 r('if([5,7].includes(n)&&start+step*(n-1)/2<=10)','if(([5,7].includes(n)||(n===3&&step===4))&&start+step*(n-1)/2<=10)')
 r("[3,'Skip two · step 3']].filter","[3,'Skip two · step 3'],[4,'Skip three · step 4']].filter")
 r("if(['peak','valley'].includes(kind)&&![5,7].includes(n))return null;","if(['peak','valley'].includes(kind)&&![3,5,7].includes(n))return null;if(n===3&&['peak','valley'].includes(kind))step=Math.max(4,step);")
 # distinguish a 3-unit wide pyramid from alternation in quick editor
 r("function p193Pattern(b){const x=f174Info(b);return", "function p193Pattern(b){const x=f174Info(b);if(b.length===3&&f148Shape(x.ss)==='peak')return x.ss[1]>x.ss[0]?'peak':'valley';return")
 r("[1,2,3,4].includes(Math.abs(d))","[1,2,3,4].includes(Math.abs(d))",2) # assertion
 # Allow wide step options for 3-pyramids only; default clamp handled in builder below.
 r("const step=span?Math.min(s.step,Math.floor(9/span)):1;return p193SetShape(v,Math.min(s.start,10-span*step),s.other,step);","const step=span?Math.max(b.length===3&&['peak','valley'].includes(v)?4:1,Math.min(s.step,Math.floor(9/span))):1;return p193SetShape(v,Math.min(s.start,10-span*step),s.other,step);")
 r(".filter(([v])=>Math.max(...f174Indices(b.length,k))*v<=9)",".filter(([v])=>Math.max(...f174Indices(b.length,k))*v<=9&&!(b.length===3&&['peak','valley'].includes(k)&&v<4))")
 # append updated guide rather than outdated legacy prose claiming 7-corner maximum.
 j=j.replace('Pure recognizes constant corner steps 1, 2 and 3. Step 3 skips two corners (1–4–7).','Pure recognizes exact corner steps 1–4. Step 4 skips three corners (1–5–9). Five-recruit pyramids can use step 4 (1–5–9–5–1).')
# Wider normal recognition only for Speed or prototype; regular Pure seven-shape unchanged.
if not prototype:
 r('[1,2,3,4].includes(Math.abs(d))','(P238_SPEED?[1,2,3,4]:[1,2,3]).includes(Math.abs(d))',2)
 r('!(u.length===3&&Math.abs(F83_CORNERS[u[0].sh]-F83_CORNERS[u[1].sh])===4)','!(P238_SPEED&&u.length===3&&Math.abs(F83_CORNERS[u[0].sh]-F83_CORNERS[u[1].sh])===4)')
# A wide full ladder needs extra cohesion to compensate for the exposed low-corner unit.
r('return P212_WIDE[Math.min(...b.map(u=>u.lv))]?.[step-1]||0;',"const lv=Math.min(...b.map(u=>u.lv));return (P212_WIDE[lv]?.[step-1]||0)+(step===4?(['up','down'].includes(k)?(P238_SPEED?(k==='up'?[0,.32,.60,.75]:[0,.32,.42,.57]):[0,.12,.24,.38])[lv]:k==='peak'&&b.length===5&&lv===3?(P238_SPEED&&c[0]>c[1]?.50:.10):0):0);")
# Maintain an alternating pair's tactical identity when a three-unit wide pyramid also qualifies.
r("groups.push({name,ix,bonus,shapeMaster,shapeTitle:","if(name==='Pyramid'&&j-i===3){const alt=f115ShapeAlt(b[i].sh,b[i+1].sh,3);if(alt.alliance){bonus.alliance=alt.alliance;bonus.rate=alt.rate;}}groups.push({name,ix,bonus,shapeMaster,shapeTitle:")
# Extended shape validity is runtime-scoped for Speed; prototype is already ten shapes.
if not prototype:
 r('c.some(v=>!Number.isInteger(v)||v<1||v>7)','c.some(v=>!Number.isInteger(v)||v<1||v>F83_CORNERS.length)')
r('F160_SHAPE_MASTER[i+1]-F160_SHAPE_MASTER[i]','(F160_SHAPE_MASTER[i+1]??F160_SHAPE_MASTER[i])-F160_SHAPE_MASTER[i]')
# Preserve alternating pair identity in Threes: wide ABA receives both recognition types,
# but only one ordinary shape bonus (pyramid takes priority in exact wide ABA).
# For four/five recruit alternating builds, all pairs retain their named perk.
# Correct power/preview's hard-coded seven choices in extended build.
r("length:trait==='sh'?7:10","length:trait==='sh'?F83_CORNERS.length:10")
s=s[:a]+j+s[b:]
# Speed UI names, help, mascot matching seven-vertex silhouette.
a=s.index('/* Speed Formations: separate');b=s.index('</script>',a);j=s[a:b]
r('"Heptagon","Lightning Bolt","Ninja Star","Star"','"Lightning Bolt","Octagon","Ninja Star","Star"')
r('Lightning Bolt (8), Ninja Star (9) and Star (10)','Lightning Bolt (7), Octagon (8), Ninja Star (9) and Star (10)')
r('Bolt and Star split in half when Normal.','Octagon and Star split in half when Normal.')
# Current mascot paths used at 64px; scale exact new seven vertex silhouette.
old='M29 4 51 4 37 24 52 24 16 60 25 37 9 37 20 13Z'
new='M26.67 4 49.33 4 37.33 25.33 53.33 25.33 16 60 25.33 36 9.33 36Z'
assert j.count(old)==2,(j.count(old),old);j=j.replace(old,new)
s=s[:a]+j+s[b:]
# Grand ability dialog: no full-screen overlay by default, minimal copy, compact readable close control.
s=rep(s,'<p>Shape length and evolution potency: ${Math.round(strength*100)}%. Ties divide potency equally. At least two formation members must survive.</p><button type="button" class="p215-close" autofocus>Close</button>','<small>${Math.round(strength*100)}% potency · 2+ living members</small><button type="button" class="p215-close" autofocus aria-label="Close">×</button>',1)
s=s.replace('</html>','''<style>#p215-ability-dialog{width:min(88vw,340px);max-height:min(55dvh,320px);padding:12px 38px 12px 14px;border-radius:10px}#p215-ability-dialog h2{font-size:16px;line-height:1.2;margin:4px 0}#p215-ability-dialog p{font-size:13px;line-height:1.35;margin:6px 0}#p215-ability-dialog small{font-size:11px;line-height:1.3}#p215-ability-dialog .p215-close{position:absolute;right:5px;top:5px;width:30px;min-height:30px;margin:0;padding:0;font-size:20px}button.p215-ability{padding:2px 5px!important;min-height:22px;font-size:11px!important;line-height:1.15!important}</style>\n</html>''')
actual=hashlib.sha256(s.encode()).hexdigest()
expected='189e592bad67cd8e93706f9a364d73ca55bbb406c7263956702f8148af3b77e2' if prototype else '56d540ef7b90819e6c5eb5edea88200180a92777674ad623aee4f3f966b8a2f9'
assert actual==expected,actual
print('v2.38 verified', 'prototype' if prototype else 'production',actual);p.write_text(s)
