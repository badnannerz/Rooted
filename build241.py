"""v2.41: inherent shape abilities, evolution-specific tactics in Pure/Speed."""
from pathlib import Path
import hashlib,sys,subprocess
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
proto='--prototype' in sys.argv
if '--local' not in sys.argv:
 subprocess.run([sys.executable,str(root/'build240.py'),str(out),str(archive)]+(['--prototype'] if proto else []),check=True)
p=out/'index.html';s=p.read_text()
assert hashlib.sha256(s.encode()).hexdigest()==('74375940e32ec45672c9a463def4abfde2ab8bb50a74a5cf3241381d546ff44a' if proto else '830bcbbfdbd8c00dca7caa0c026d1658c87ad471ae1733c301fc58cba4c439be')
s=s.replace('v2.40','v2.41').replace("F171_VERSION='2.40","F171_VERSION='2.41")
a=s.index('<script type="text/plain" id="f190-pure-engine">');b=s.index('</script>',a);j=s[a:b]
def rep(o,n):
 global j
 assert j.count(o)==1,(o,j.count(o));j=j.replace(o,n)
# All rules are installed only in Pure's engine, used by Speed as well.
rep("'Pentagon','Hexagon','Heptagon'","'Pentagon','Hexagon','Lightning Bolt'")
rep('u.speedMode&&u.sh===6?', 'u.sh===6?')
rep("'Hex Legion','Sevenfold Court'","'Hex Legion','Thunder Squadron'")
if proto: rep("'Prism','Hex','Crown','Octant','Shuriken','Star'","'Prism','Hex','Thunder','Octant','Shuriken','Star'")
else: rep("'Prism','Hex','Crown'];","'Prism','Hex','Thunder'];")
j=j.replace("'Prism','Hex','Crown'","'Prism','Hex','Thunder'")
rep('if(P238_SPEED&&(lo===7||hi===7))','if(lo===7||hi===7)')
rep('if(c===7&&P238_SPEED){','if(c===7){')
j=j.replace('Heptagons','Lightning Bolts').replace('Heptagon','Lightning Bolt')
# Use the same position coverage in every army size; dead units never shift positions.
rep('function f77Fight(g){',r'''const P241_DESC=[null,['Rush','Personal damage +15/22/30%; attacks 20/30/40% faster.'],['Moonlight','Nearby opening armor 10/15/20% of HP; Platinum refreshes once below half HP.'],['Sharpen','Personal damage +20/30/40%; nearby damage +10/15/20%; Platinum first action +15%.'],['Bulwark','Innate taunt; personal HP +15/22/30%, nearby HP +8/12/16%; evolved personal reduction 5/10%.'],['Flurry','Double own native hits, extra hits at 25/35/45% damage; nearby allies gain one extra hit at 15/20/25%.'],['Blood Link','Nearby lifesteal 10/15/20%; personal 5/7.5/10%; applies to collateral attacks.'],['Chain Lightning','First strike per action jumps 2/3/4 times, starting at 25/30/35% damage, decaying each jump.'],['Bastion','Personal incoming damage reduction 18/25/32%; no shield aura.'],['Ricochet','First strike per action hits nearest enemy on each side at 25/35/45%; Platinum reaches two each side.'],['Celestial Guard','Personal retaliation reduction 25/50/100%; army 10/15/25%.']];
function p241Corner(u){return F83_CORNERS[u.sh]||1;}
function p241Tier(u,values){return values[Math.max(0,Math.min(2,(u.lv||1)-1))];}
function p241Aura(team,u,c,values,cap=1){return Math.min(cap,(team||[]).reduce((n,x)=>n+(x!==u&&p241Corner(x)===c&&(x.h===undefined||x.h>0)?p214Weight(team,x,u)*p241Tier(x,values):0),0));}
function p241Damage(u,team){const c=p241Corner(u);return (c===1?p241Tier(u,[.15,.22,.30]):c===3?p241Tier(u,[.20,.30,.40]):0)+p241Aura(team,u,3,[.10,.15,.20],.40);}
function p241Health(u,team){return (p241Corner(u)===4?p241Tier(u,[.15,.22,.30]):0)+p241Aura(team,u,4,[.08,.12,.16],.35);}
function p241Armor(u,team){return p241Aura(team,u,2,[.10,.15,.20],.40);}
function p241Guard(u){return p241Corner(u)===8?p241Tier(u,[.18,.25,.32]):p241Corner(u)===4?p241Tier(u,[0,.05,.10]):0;}
function p241Vamp(u,team){return Math.min(.40,(p241Corner(u)===6?p241Tier(u,[.05,.075,.10]):0)+p241Aura(team,u,6,[.10,.15,.20],.35));}
function p241Retaliation(team,u){return Math.min(1,(p241Corner(u)===10?p241Tier(u,[.25,.50,1]):0)+Math.min(.50,(team||[]).reduce((n,x)=>n+(x!==u&&p241Corner(x)===10&&(x.h===undefined||x.h>0)?p241Tier(x,[.10,.15,.25]):0),0)));}
function p241Extra(u,team,n){const own=p241Corner(u)===5?n:0,ally=p241Aura(team,u,5,[.15,.20,.25],.40);return {own,ally,ownRate:own?p241Tier(u,[.25,.35,.45]):0,count:own+Number(ally>0)};}
function p241Collateral(u,v,enemies){const c=p241Corner(u),living=enemies.filter(x=>x!==v&&x.h>0);if(c===7){const chosen=[],seen=new Set([v]);let last=v;for(let k=0;k<p241Tier(u,[2,3,4]);k++){const x=living.filter(x=>!seen.has(x)).sort((a,b)=>Math.abs(a.order-last.order)-Math.abs(b.order-last.order)||a.order-b.order)[0];if(!x)break;seen.add(x);chosen.push([x,p241Tier(u,[.25,.30,.35])*Math.pow(.65,k)]);last=x;}return chosen;}if(c===9){const n=u.lv===3?2:1;return [...living.filter(x=>x.order<v.order).sort((a,b)=>b.order-a.order).slice(0,n),...living.filter(x=>x.order>v.order).sort((a,b)=>a.order-b.order).slice(0,n)].map(x=>[x,p241Tier(u,[.25,.35,.45])]);}return [];}
function p241Init(boards){for(const team of boards)for(const u of team){const rate=p241Health(u,team);u.max*=1+rate;u.h=u.max;u.unitHP=u.max/u.startStack;u.armor+=u.max*p241Armor(u,team);u.f148ArmorStart=u.armor;}}
function p241MoonRefresh(u){if(u.h<=0||u.h>u.max*.5||u.p241MoonUsed)return;const rate=p241Aura(u.f148Team,u,2,[0,0,.20],.40);if(rate){u.p241MoonUsed=true;u.armor+=u.max*rate;}}
function f77Fight(g){''')
rep('p197Init(boards);snap(', 'p241Init(boards);p197Init(boards);snap(')
rep('const old=u.h,absorb=Math.min(u.armor||0,d*(1-pierce));','d*=1-p241Guard(u);const old=u.h,absorb=Math.min(u.armor||0,d*(1-pierce));')
rep('const lost=Math.max(0,old-Math.max(0,u.h));','p241MoonRefresh(u);const lost=Math.max(0,old-Math.max(0,u.h));')
rep('nativeCount=f110Role(u).count[u.co],count=nativeCount+', 'baseNative=f110Role(u).count[u.co],shapeExtra=p241Extra(u,boards[turn],baseNative),nativeCount=baseNative+shapeExtra.count,count=nativeCount+')
rep('const prismHit=borrowHit&&stillBorrow.prism?', 'const shapeHit=q>=baseNative&&!borrowHit,shapeRatio=shapeHit?(q<baseNative+shapeExtra.own?shapeExtra.ownRate:shapeExtra.ally):1;const prismHit=borrowHit&&stillBorrow.prism?')
rep('nativeSplash=borrowHit?0:splash','nativeSplash=borrowHit||shapeHit?0:splash')
rep('ratio+(q===0?stillBorrow.red:0)','ratio*shapeRatio+(q===0?stillBorrow.red:0)')
rep('(borrowHit?0:(u.tribe.strike||0)*f117Fraction(u))','(borrowHit||shapeHit?0:(u.tribe.strike||0)*f117Fraction(u))')
rep('const support=[];if(q===count-1&&u.h>0)', '''if(q===0){for(const [x,r] of p241Collateral(u,v,live(1-turn))){const before=x.stack,amount=f97Damage(u,x,u.a*ratio*rate*r,'splash',0);extra.push({id:x.id,damage:hit(x,amount.amount),killed:before-x.stack,shapeCollateral:true});labels.push(p241Corner(u)===7?'CHAIN LIGHTNING':'RICOCHET');}}if(shapeHit)labels.push('FLURRY');const support=[];if(q===count-1&&u.h>0)''')
rep('f113Taunt=u=>p204Innate(u)||!!u.tauntShield','f113Taunt=u=>p204Innate(u)||!!u.tauntShield||p241Corner(u)===4')
rep('function f131Next(u,after){const slots=', 'function f131Next(u,after){if(p241Corner(u)===1)return after===0?8:after+Math.round(F131_CYCLE/(1+p241Tier(u,[.20,.30,.40])));const slots=')
rep('f133Black(u)?P201_SELF[u.lv]||0:0)}','f133Black(u)?P201_SELF[u.lv]||0:0,p241Retaliation(b,u))}')
rep('function f97Damage(u,v,raw,kind,q=0){return f148Damage(u,v,f97DamageBase148(u,v,raw,kind,q),kind,q)}','function f97Damage(u,v,raw,kind,q=0){const boost=p241Damage(u,u.f148Team)+(p241Corner(u)===3&&u.lv===3&&u.f148Actions===1&&u.f148Cycle===0?.15:0);return f148Damage(u,v,f97DamageBase148(u,v,raw*(1+boost),kind,q),kind,q)}')
rep('function p203Aura(u,b){return Math.max(0,...b.filter(x=>x.h>0&&f133White(x)).map(x=>(p203White(x)+(x.tribe?.heal||0)/100)*p214Weight(b,x,u)));}', 'function p203Aura(u,b){const native=Math.max(0,...b.filter(x=>x.h>0&&f133White(x)).map(x=>(p203White(x)+(x.tribe?.heal||0)/100)*p214Weight(b,x,u)));return native+Math.min(p241Vamp(u,b),Math.max(0,.65-native));}')
rep('vDamage=damage+extra.reduce((sum,x)=>sum+x.damage,0)', 'vDamage=damage+extra.reduce((sum,x)=>sum+x.damage*(x.shapeCollateral?.65:1),0)')
# Estimate new shape value, without modifying original base stat terms or claiming exact combat power.
rep('roles+=damage-a*p209DPS(u);','''roles+=damage-a*p209DPS(u);const sa=p241Extra(u,b,r.count[c]),sc=p241Corner(u),nOther=Math.max(0,b.length-1);roles+=damage*(p241Damage(u,b)+(sc===1?p241Tier(u,[.20,.30,.40]):0)+sa.ownRate*sa.own/Math.max(1,r.count[c])+sa.ally/Math.max(1,r.count[c])+(sc===7?Math.min(2,nOther)*p241Tier(u,[.25,.30,.35])*.65/Math.max(1,r.count[c]):sc===9?Math.min(2,nOther)*p241Tier(u,[.25,.35,.45])*.75/Math.max(1,r.count[c]):0))+h*(p241Health(u,b)+p241Armor(u,b)+p241Guard(u)*.8+p241Retaliation(b,u)*.25)+damage*p241Vamp(u,b)*.20;''')
# Add concise shape info to regular guide and unit tooltip (existing tooltip contains F77_ABILITY).
rep('<h3>Shape formations · progression and recipes</h3>', '<h3>Shape identities · Normal / Gold / Platinum</h3>${F83_CORNERS.slice().sort((a,b)=>a-b).map(c=>`<p><b>${F77_SH[F83_CORNERS.indexOf(c)]} · ${P241_DESC[c][0]}</b> — ${P241_DESC[c][1]}</p>`).join(\'\')}<p>Nearby effects: 75% each inside; 100% closest / 50% next at edges. Living sources only; opening HP and armor persist. Shape power estimates are approximate.</p><h3>Shape formations · progression and recipes</h3>')
rep('${F77_ABILITY[u.sh]} · ${F83_CORNERS[u.sh]%2?', '${F77_ABILITY[u.sh]} · ${P241_DESC[p241Corner(u)].join(\' — \')} · ${F83_CORNERS[u.sh]%2?')
# Attach exact effect markers to combat events (including passive opening and triggered shields).
rep('const deaths=[],reactive=[];', 'const deaths=[],reactive=[],shapeMarks=[];')
rep('d*=1-p241Guard(u);const old=u.h,', 'const shapeGuard=p241Guard(u);if(shapeGuard&&d>0)shapeMarks.push({kind:p241Corner(u)===8?"bastion":"square",to:u.id});d*=1-shapeGuard;const old=u.h,')
rep('p241MoonRefresh(u);const lost=', 'if(p241MoonRefresh(u))shapeMarks.push({kind:"moon",to:u.id});const lost=')
rep('u.p241MoonUsed=true;u.armor+=u.max*rate;}}','u.p241MoonUsed=true;u.armor+=u.max*rate;return true;}}')
rep('kind:\'formation\',titles:g.p.map', 'kind:\'formation\',shapeFX:boards.flatMap(t=>t.flatMap(u=>[...(p241Armor(u,t)?[{kind:"moon",to:u.id}]:[]),...(p241Health(u,t)?[{kind:"square",to:u.id}]:[])])),titles:g.p.map')
rep('const event={kind:\'attack\',side:turn,','''const shapeFX=shapeMarks.splice(0),c241=p241Corner(u);if(c241===1)shapeFX.push({kind:'rush',from:u.id,to:v.id});if(c241===3||p241Aura(boards[turn],u,3,[.10,.15,.20],.40))shapeFX.push({kind:'triangle',from:u.id,to:v.id});if(shapeHit)shapeFX.push({kind:'flurry',from:u.id,to:v.id});if(p241Vamp(u,boards[turn])&&(vamp||vOffset>0))shapeFX.push({kind:'vamp',from:u.id,to:v.id});if(p241Retaliation(boards[turn],u)&&blockedCounter>0)shapeFX.push({kind:'star',to:u.id});if(c241===7||c241===9){let prev=v.id;for(const x of extra.filter(x=>x.shapeCollateral)){shapeFX.push({kind:c241===7?'chain':'ricochet',from:c241===7?prev:v.id,to:x.id});prev=x.id;}}const event={kind:'attack',shapeFX,side:turn,''')
# Native sound table previously stopped at seven shapes. Extend it for actual playback.
rep('[-7,0,7,0],[0,7,14,21]][sh];notes.forEach', '[-7,0,7,0],[0,7,14,21],[0,-5,0],[12,7,19,12],[0,12,19,24]][sh]||[0,7,12];notes.forEach')
# Render hooks appended at the end of the Pure engine, after prior battle-FX wrappers.
j+='\n'+(root/'fx241.js').read_text()+'\n'
s=s[:a]+j+s[b:]
old='<details><summary>Rules &amp; crafting</summary><p>Tap or drag recruits as they pass.'
assert s.count(old)==1
s=s.replace(old,'''<details><summary>Shape abilities · Normal / Gold / Platinum</summary>${Array.from({length:10},(_,i)=>{const c=i+1;return `<p><b>${['','Circle','Moon','Triangle','Square','Pentagon','Hexagon','Lightning Bolt','Octagon','Ninja Star','Star'][c]} · ${P241_DESC[c][0]}</b> — ${P241_DESC[c][1]}</p>`}).join('')}<p>Nearby auras: inside 75% each, ends 100% and 50%. Ongoing effects need a living source. Shape collateral yields 65% of normal vampirism credit.</p></details><details><summary>Rules &amp; crafting</summary><p>Tap or drag recruits as they pass.''')
# Speed uses compact replays rather than the main battle renderer. Animate against the previous frame
# so even a recruit killed by the current attack is still present at the time its effect plays.
old='function replay(f){const el=$(\'s220-replay\');if(!el||!f?.frames?.length)return;let i=0;const g=game;function step(){if(game!==g||!el.isConnected)return;const frame=f.frames[Math.min(i++,f.frames.length-1)];el.innerHTML=`<small>${esc(g.players[f.a].name)} vs ${esc(g.players[f.b].name)} · ${esc(frame.msg||\'Battle\')}</small>${frame.b.map(b=>`<div class="s220-replay-row">${b.map(u=>f77Shape(u,true)).join(\'\')||\'Defeated\'}</div>`).join(\'\')}`;if(i<f.frames.length)setTimeout(step,Math.max(30,1000/f.frames.length));}step();}'
new='function replay(f){const el=$(\'s220-replay\');if(!el||!f?.frames?.length)return;let i=0;const g=game;function paint(frame,eventFrame=frame){el.innerHTML=`<small>${esc(g.players[f.a].name)} vs ${esc(g.players[f.b].name)} · ${esc(eventFrame.msg||\'Battle\')}</small><div class="p241replay-arena">${frame.b.map(b=>`<div class="s220-replay-row">${b.map(u=>`<span class="p241replay-unit" data-unit="${u.id}">${f77Shape(u,true)}</span>`).join(\'\')||\'Defeated\'}</div>`).join(\'\')}</div>`;}function step(){if(game!==g||!el.isConnected)return;if(i>=f.frames.length){paint(f.frames.at(-1));return;}const frame=f.frames[i],prev=f.frames[Math.max(0,i-1)],ms=frame.event?.shapeFX?.length?170:65;i++;paint(prev,frame);p241Visual(el,frame.event,ms);setTimeout(step,ms);}step();}'
assert s.count(old)==1,s.count(old)
s=s.replace(old,new)
s=s.replace('</html>','<style>'+(root/'fx241.css').read_text()+'</style>\n</html>')
actual=hashlib.sha256(s.encode()).hexdigest();expected='e3adc8b4bb0ddf58f461aa8bae5b07a4995a78eed627f2cc7846e89ee42e70df' if proto else '7c4de7ad4aa395231858010113d9372ac5721355d31397d0b2c4753e27f89a1e'
if '--record' not in sys.argv: assert actual==expected,actual
p.write_text(s);print('ROOTED v2.41 verified',actual)
