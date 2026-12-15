"""Speed-only shapes 8–10, combat curve, drafting and shape art."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v233' not in sys.argv: subprocess.run([sys.executable,str(root/'build233.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='427d2447dda24bfb66b270aea8d6d8830984b33c550406dfdaa2b58436d90b0b'
s=s.replace('v2.33','v2.34').replace("F171_VERSION='2.33","F171_VERSION='2.34")
a=s.index('<script type="text/plain" id="f190-pure-engine">');b=s.index('</script>',a);j=s[a:b]
def rep(old,new):
 global j
 assert j.count(old)==1,(old,j.count(old));j=j.replace(old,new)
# Keep regular Pure's shape tables at seven outside synchronous Speed calculations.
rep('function p213Shape(u,table,base,kind){const v=', '''function p234Scope(fn){if(F83_CORNERS.length===10)return fn();const lists=[[F83_CORNERS,[8,9,10]],[F77_SH,['Lightning Bolt','Ninja Star','Star']],[F149_SHAPE_HOST,['Thunder Company','Shuriken Guard','Stellar Court']],[F149_SHAPE_THEME,['Thunder','Shuriken','Star']],[F131_SLOTS,[8,9,10].map(n=>Array.from({length:n},(_,i)=>12*n+Math.floor(i*(420-12*n)/n)))]];for(const [a,v] of lists)a.push(...v);try{return fn()}finally{for(const [a,v] of lists)a.length-=v.length}}
function p213Shape(u,table,base,kind){const c=F83_CORNERS[u.sh];if(u.speedMode&&c>7){const anchor={...u,sh:6};return p213Shape(anchor,table,base,kind)*Math.pow(kind==='hp'?1.05:1.06,c-7);}const v=''')
# Bound role interpolation to the original endpoint; new offensive/HP scaling is above.
rep('function p203Frac(u){return (F83_CORNERS[u.sh]-1)/6;}','function p203Frac(u){return Math.min(1,(F83_CORNERS[u.sh]-1)/6);}')
rep('function p209BrownFactor(u){const f=(F83_CORNERS[u.sh]-1)/6;', 'function p209BrownFactor(u){const f=Math.min(1,(F83_CORNERS[u.sh]-1)/6);')
# Existing SVG renderer, including health clip and evolved borders, for both drafting and battle replay.
rep(".join(' ')+'\"/>'))][u.sh];const fill=", """.join(' ')+'\"/>')),'<path d="M27.8 2.2 9.5 22.5 18.3 22.5 7.3 33.8 22.1 33.8 18.3 45.8 40.5 18.1 26.6 18.1Z"/>','<path d="M24 2 29 16 45 11 36 25 44 39 27 35 17 46 15 29 2 22Z"/>','<polygon points="'+Array.from({length:10},(_,i)=>{const a=-Math.PI/2+i*Math.PI/5,r=i%2?10:22;return (24+r*Math.cos(a)).toFixed(2)+','+(24+r*Math.sin(a)).toFixed(2)}).join(' ')+'"/>'][u.sh];const fill=""")
s=s[:a]+j+s[b:]
a=s.index('/* Speed Formations: separate');b=s.index('</script>',a);j=s[a:b]
rep('const SHAPES=[1,3,4,2,5,6,7],','const SHAPES=[1,3,4,2,5,6,7,8,9,10], SPEED_NAMES=["Circle","Triangle","Square","Moon","Pentagon","Hexagon","Heptagon","Lightning Bolt","Ninja Star","Star"],')
rep('return a.length?f99ArmyPower(a,f77Combos(a,false,true)).total:0','return a.length?p234Scope(()=>f99ArmyPower(a,f77Combos(a,false,true)).total):0')
rep('const shape=f112ShopShape(r,t);let co=', '''// New complex shapes are craftable from tier one; rare natural offers enter in tiers 4–6.
 let shape=f112ShopShape(r,t);const rare=f77Rand(r);if(t===4&&rare<.01)shape=7;else if(t===5&&rare<.04)shape=rare<.03?7:8;else if(t===6&&rare<.10)shape=rare<.05?7:rare<.08?8:9;let co=''')
rep('if(c>7)return null;','if(c>10)return null;')
rep('const r=f77Fight(sub);','const r=p234Scope(()=>f77Fight(sub));')
rep("const name=u=>F77_CO[u.co]+' '+F77_SH[u.sh]", "const name=u=>F77_CO[u.co]+' '+SPEED_NAMES[u.sh]")
# Formation feedback uses the same scoped engine tables as power and combat.
assert j.count('[...f104LinkGroups(b),...f77Combos(b).groups]')==2
j=j.replace('[...f104LinkGroups(b),...f77Combos(b).groups]','p234Scope(()=>[...f104LinkGroups(b),...f77Combos(b).groups])')
rep('Circles are fast but much weaker, especially at Gold and Platinum; larger shapes retain more power.', 'Circles strike first but are much weaker, especially evolved. Lightning Bolt (8), Ninja Star (9) and Star (10) add later initiative, more attacks per cycle and higher aggro, sustained damage and health. Bolt and Star split in half when Normal.')
rep('inspectPractice:()=>game?.phase', 'shapeStats:(u)=>p234Scope(()=>({corners:f104Speed(u),aggro:f113Aggro(u),dps:p209DPS({...u,speedMode:true}),hp:f104HP({...u,speedMode:true}),first:f131Next(u,0),slots:F131_SLOTS[f104Speed(u)].slice()})),inspectPractice:()=>game?.phase')
s=s[:a]+j+s[b:]
actual=hashlib.sha256(s.encode()).hexdigest();expected='62710c86d0d0eff228341b6dfd5b3408988ce644244a4e3ff96e04c5482cd79d'
if expected!='TO_BE_SET' and actual!=expected: raise RuntimeError('v2.34 hash mismatch '+actual)
p.write_text(s,encoding='utf-8');print('ROOTED v2.34',actual)
