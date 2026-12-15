"""Pure one-gold shape adjustment and typed opponent-aware CPU drafting."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v243' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build243.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='bac8d673cb8360fcc2f4685022b384edd1d9daf7227c65eeae9875e486833658'
s=s.replace('v2.43','v2.44').replace("F171_VERSION='2.43","F171_VERSION='2.44")
def rep(s,old,new):
    assert s.count(old)==1, (old[:150],s.count(old))
    return s.replace(old,new,1)
a=s.index('<script type="text/plain" id="f190-pure-engine">');b=s.index('</script>',a);j=s[a:b]
# Keep IDs and all purchased/evolved/equipped attributes; use host-side validation.
helper=r'''
function p244Adjusted(p,z,i,delta){
 if(!p||p.ready||p.gold<1||!['party','shop'].includes(z)||!Number.isInteger(i)||![1,-1].includes(delta))return null;
 const u=f87List(p,z)?.[i];if(!u)return null;const sh=F83_CORNERS.indexOf(F83_CORNERS[u.sh]+delta);
 return sh<0?null:{...u,sh};
}
// Scout only previous deployed armies, never opponents' current draft. Weight damage
// mix by approximate attack throughput and target resistance by initial aggro.
function p244Profile(team){
 if(!team?.length)return null;let phys=0,attack=0,pp=0,mp=0,pr=0,mr=0,weight=0;
 for(const u of team){const mix=p242Mix(u,team),d=Math.max(1,(u.a||1)*f112ColorAtk(u)*p209DPS(u)),w=f113Taunt(u)?3:Math.max(1,p241Corner(u)/4);phys+=d*mix;pp+=d*mix*p242Pen(u,'physical');mp+=d*(1-mix)*p242Pen(u,'magic');attack+=d;pr+=w*p242Resistance(u,'physical');mr+=w*p242Resistance(u,'magic');weight+=w;}
 return {mix:phys/attack,pp:pp/Math.max(1e-9,phys),mp:mp/Math.max(1e-9,attack-phys),pr:pr/weight,mr:mr/weight};
}
function p244Counter(team,enemy,base){
 if(!enemy||!team.length||!base)return 0;const own=p244Profile(team),mit=(res,pen)=>100/(100+res*(1-pen));
 const a=mit(enemy.pr,own.pp),m=mit(enemy.mr,own.mp),p=mit(own.pr,enemy.pp),q=mit(own.mr,enemy.mp);
 // Value actual type matching relative to neutral mixed attacks. Do not double-count
 // intrinsic resistance already included in army power or assume perfect prediction.
 const attack=(own.mix-.5)*(a-m),defense=-(enemy.mix-.5)*(p-q);
 return base*Math.max(-.18,Math.min(.18,.9*(attack+defense)));
}
'''
j=rep(j,'function p242Native(u)',helper+'\nfunction p242Native(u)')
j=rep(j,"if(m.act==='optimizeorder'){if(p.ready||p.auto||p.board.length<2)","if(m.act==='adjustshape'){const u=p244Adjusted(p,m.z,m.i,m.delta);if(!u||p.hp<=0||m.unit!==f87List(p,m.z)[m.i].id)return false;p.gold--;f87List(p,m.z)[m.i]=u;if(m.z==='party')f119AutoFuse(g,p);return true}if(m.act==='optimizeorder'){if(p.ready||p.auto||p.board.length<2)")
j=rep(j,"case 'reversearmy':text='Reversed deployed army order';break;","case 'adjustshape':text=`${m.delta>0?'Added':'Trimmed'} one corner on ${n(list[m.i])} → ${F77_SH[F83_CORNERS.indexOf(F83_CORNERS[list[m.i].sh]+m.delta)]} (${zone})`;break;case 'reversearmy':text='Reversed deployed army order';break;")
j=rep(j,"const changed=b.map(u=>u.id).join(',')!==p.board.map(u=>u.id).join(',');","const changed=b.map(u=>u.id+':'+u.sh).join(',')!==p.board.map(u=>u.id+':'+u.sh).join(',');")
# Reuse existing main-game tool UI, preserving tap/drag behavior of other modes.
j=rep(j,"${mode==='merge'?[[1,'Shape','Add sides']",'''<button data-command="mode-trim" title="Trim one corner · 1 gold" aria-pressed="${mode==='trim'}" ${p.ready||p.gold<1?'disabled':''}>Trim · 1g</button><button data-command="mode-add" title="Add one corner · 1 gold" aria-pressed="${mode==='add'}" ${p.ready||p.gold<1?'disabled':''}>Add · 1g</button>${mode==='merge'?[[1,'Shape','Add sides']''')
j=rep(j,"[d.toolMode])}\nfunction f91Unit",",trim:'Tap a highlighted recruit to remove one corner.',add:'Tap a highlighted recruit to add one corner.'}[d.toolMode])}\nfunction f91Unit") if False else j
j=rep(j,"merge:'Choose Shape and/or Color. Each costs 1g; then select two recruits.'}[d.toolMode]","merge:'Choose Shape and/or Color. Each costs 1g; then select two recruits.',trim:'Tap a highlighted recruit to trim one corner.',add:'Tap a highlighted recruit to add one corner.'}[d.toolMode]")
j=rep(j,"d.toolMode==='split'?!!f87Split(p,b.dataset.zone,+b.dataset.i).length:d.toolMode==='merge'", "['trim','add'].includes(d.toolMode)?!!p244Adjusted(p,b.dataset.zone,+b.dataset.i,d.toolMode==='add'?1:-1):d.toolMode==='split'?!!f87Split(p,b.dataset.zone,+b.dataset.i).length:d.toolMode==='merge'")
j=rep(j,"if(d.toolMode==='split'){return f87SplitDialog(z,i)}", "if(['trim','add'].includes(d.toolMode)){const delta=d.toolMode==='add'?1:-1;if(!p244Adjusted(p,z,i,delta))return f86Note('Cannot adjust: check gold and shape limits.');return f86Send({act:'adjustshape',z,i,delta,unit:u.id})}if(d.toolMode==='split'){return f87SplitDialog(z,i)}")
j=rep(j,"if(f77.toolMode==='split'&&['party','shop'].includes(b.dataset.zone))", "if(['split','trim','add'].includes(f77.toolMode)&&['party','shop'].includes(b.dataset.zone))")
# The old planner already scores the new shape auras, shield/pen/mitigation and
# full formations through f99ArmyPower. Add actual opponent typing to that score.
j=rep(j,"const enemyCombo=enemy.length?f77Combos(enemy,false,true):null,enemyThreat=enemyCombo?f149Profile(enemy,enemyCombo):{},", "const enemyCombo=enemy.length?f77Combos(enemy,false,true):null,enemyThreat=enemyCombo?f149Profile(enemy,enemyCombo):{},typedThreat=p244Profile(enemy),")
j=rep(j,"let value=f99ArmyPower(b,combo,counts).total;for(let i=0;i<b.length;i++)", "let value=f99ArmyPower(b,combo,counts).total;value+=p244Counter(b,typedThreat,value)*(hard?1:.7);for(let i=0;i<b.length;i++)")
j=rep(j,"let rolls=0,changed=0;for(let step=0;step<(easy?9:22);step++)",r'''let adjustments=0;
 function adjustBest(){if(easy||adjustments>=3||p.gold<1||p.board.length<g.settings.shapes||pursuing)return false;const b=p.board,base=score(b);let best=null;for(let i=0;i<b.length;i++)for(const delta of [-1,1]){const u=p244Adjusted(p,'party',i,delta);if(!u)continue;const after=f120Preview(replace(b,i,u)),gain=score(after)-base;if(after.length<Math.min(b.length,g.settings.shapes)&&after.length<b.length-2)continue;if(!best||gain>best.gain)best={gain,m:{act:'adjustshape',z:'party',i,delta,unit:b[i].id}};}if(!best||best.gain<Math.max(5,base*.018))return false;if(act(best.m)){adjustments++;return true}return false;}
 let rolls=0,changed=0;for(let step=0;step<(easy?9:22);step++)''')
j=rep(j,"if(yield* buyBest()){changed++;continue}if(!easy&&changed<12&&transforms())", "if(adjustBest()){changed++;continue}if(yield* buyBest()){changed++;continue}if(!easy&&changed<12&&transforms())")
j=rep(j,"<p><b>Physical / magic:</b>", "<p><b>Trim / Add:</b> For 1g, adjust an army or shop recruit by one corner (1–10). Color, evolution and equipment stay the same. Matching triples may fuse as usual.</p><p><b>Physical / magic:</b>")
s=s[:a]+j+s[b:]
# The later beam-search planner also needs the paid shape adjustment candidate.
a=s.index('Pure progression planner, cross-shop');b=s.index('</script>',a);j=s[a:b]
j=rep(j,"const cache=new Map(),pressure=hp<25,late=round>=6,threat=enemy.length?f149Profile(enemy,f77Combos(enemy,false,true)):null;", "const cache=new Map(),pressure=hp<25,late=round>=6,threat=enemy.length?f149Profile(enemy,f77Combos(enemy,false,true)):null,typedThreat=p244Profile(enemy);")
j=rep(j,"core=now+future*", "core=now+p244Counter(b,typedThreat,now)+future*")
j=rep(j,"if(p.gold>0){\n  for(let i=0;i<b.length;i++)", "if(p.gold>0){\n  for(let i=0;i<b.length;i++)for(const delta of [-1,1]){const u=p244Adjusted(p,'party',i,delta);if(!u)continue;const q=copy(p);q.gold--;q.board[i]=u;emit({act:'adjustshape',z:'party',i,delta,unit:b[i].id},q,`${delta>0?'Add':'Trim'} corner on slot ${i+1}`);}\n  for(let i=0;i<b.length;i++)")
# Correct the coach's seven-shape target enumeration, not merely the AI score.
j=rep(j,"ss.every(s=>s>=1&&s<=7)","ss.every(s=>s>=1&&s<=F83_CORNERS.length)")
j=rep(j,"for(let a=1;a<=7;a++){add('Same shape',Array(goalSlots).fill(a));for(let d=1;d<=3;d++)", "for(let a=1;a<=F83_CORNERS.length;a++){add('Same shape',Array(goalSlots).fill(a));for(let d=1;d<=4;d++)")
j=rep(j,"for(let z=1;z<=7;z++)if(z!==a)","for(let z=1;z<=F83_CORNERS.length;z++)if(z!==a)")
s=s[:a]+j+s[b:]
# Speed retains free crafting: only opponent-aware CPU scoring and active ordering.
a=s.index('/* Speed Formations:');b=s.index('</script>',a);j=s[a:b]
j=rep(j,"function score(b,n,style){const a=b.slice(0,n);let v=power(a,n);", "function score(b,n,style,threat=null){const a=b.slice(0,n);let v=power(a,n);if(threat)v+=p234Scope(()=>p244Counter(a,threat,v));")
j=rep(j,"const b=p.board,cap=g.n+4,offers=", "const evaluate=b=>score(b,g.n,p.style,p.counter244);const b=p.board,cap=g.n+4,offers=")
j=j.replace('score(b,g.n,p.style);let candidates','evaluate(b);let candidates').replace('score(next,g.n,p.style)','evaluate(next)').replace('score(q.board,g.n,p.style)','evaluate(q.board)')
# Active order candidates are included independently of the size-based shortlisting.
j=rep(j,"for(const {a} of candidates.slice(0,width+4))", "const reorders=[];if(g.difficulty>0&&b.length>=g.n&&g.tier>=2){for(let i=0;i<g.n-1;i++)reorders.push({a:{type:'move',id:b[i].id,at:i+1}});}for(const {a} of [...candidates.slice(0,width+4),...reorders])")
j=rep(j,"for(const p of g.players.filter(p=>p.alive)){p.locked=false;", "for(const p of g.players.filter(p=>p.alive)){const scouts=g.players.filter(x=>x!==p&&x.alive&&x.scout244?.length).map(x=>p234Scope(()=>p244Profile(x.scout244)));p.counter244=scouts.length?Object.fromEntries(['mix','pp','mp','pr','mr'].map(k=>[k,scouts.reduce((a,x)=>a+x[k],0)/scouts.length])):null;p.locked=false;")
j=rep(j,"for(const p of live){p.finalPower=power(p.board,g.n);", "for(const p of live){p.scout244=copy(active(p,g.n));p.finalPower=power(p.board,g.n);")
s=s[:a]+j+s[b:]
s=s.replace('</html>','<style>.f91board[data-tool-mode="trim"] .f91eligible,.f91board[data-tool-mode="add"] .f91eligible{outline:2px solid #f1cb73;outline-offset:-2px}.f91board .f121modes{flex-wrap:wrap}.f91board .f121modes button{white-space:nowrap}</style>\n</html>')
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='01de70391167192e48d223a95a00b4992e2820a877c9c39b280bbd7d8483fad4',actual
print('ROOTED v2.44 verified',actual)
p.write_text(s,encoding='utf-8')
