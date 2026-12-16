"""ROOTED v2.53: Purple, Black, multihit penetration, Bastion and Flurry."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build252.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='fe5e4e94b478fd3242977d0e4d4c9f68c7eb5a60c5a8fa08ea85c164966ac84d'
a=s.index('<script type="text/plain" id="f190-pure-engine">'); b=s.index('</script>',a);j=s[a:b]
def rep(old,new,n=1):
    global j
    assert j.count(old)==n,(old[:100],j.count(old),n)
    j=j.replace(old,new)
rep('([1,.875,.935,1.035][u.lv]??1)','([1,.700,.748,.828][u.lv]??1)')
rep('function p214Budget(b,u){','''// Black grants outgoing retaliation, not attack damage or retaliation taken. Strongest living source wins.
const P253_BLACK_COUNTER=[0,.25,.40,.60];
function p253CounterAura(b,u){return Math.max(0,...b.map(x=>x!==u&&x.co===7&&(x.h===undefined||x.h>0)?(P253_BLACK_COUNTER[x.lv]||0)*p214Weight(b,x,u):0));}
function p214Budget(b,u){''')
rep('retaliation=p242Mitigation(v,u).mult','baseRetaliation=p242Mitigation(v,u).mult')
rep('const retaliationProtection=Math.max(f130Protection(boards[turn],u),f148CounterProtection(u,v))','const p253CounterBonus=p253CounterAura(boards[1-turn],v);const retaliation=baseRetaliation*(1+p253CounterBonus);const retaliationProtection=Math.max(f130Protection(boards[turn],u),f148CounterProtection(u,v))')
rep('if(vOffset>0){labels.push("VAMPIRISM GUARD");}','if(rawCounter>0&&p253CounterBonus>0)labels.push("BLACK COUNTER AURA");if(vOffset>0){labels.push("VAMPIRISM GUARD");}')
rep('if(f133Black(u))roles+=a*(r.counter-1)*.5','roles+=a*(f133Black(u)?r.counter:1)*p253CounterAura(b,u)*.5*f113TargetChance(u,b);if(f133Black(u))roles+=a*(r.counter-1)*.5')
rep('retaliation+=u.a*(f133Black(u)?r.counter:1)*(.22+.55*chance)','retaliation+=u.a*(f133Black(u)?r.counter:1)*(1+p253CounterAura(team,u))*(.22+.55*chance)')
rep('Grants adjacent allies '+chr(36)+'{pct(f153Guard(u))} retaliation damage reduction while alive.'+chr(96)+','+chr(96)+'Menagerie:', 'Grants neighbors '+chr(36)+'{pct(f153Guard(u))} retaliation damage reduction while alive, and '+chr(36)+'{pct(P253_BLACK_COUNTER[u.lv]||0)} extra outgoing retaliation at full coverage (strongest living aura).'+chr(96)+','+chr(96)+'Menagerie:')
rep("if(c===5)items.push(['Shield bypass',f171Pct(r.pierce)]);", "if(c===5)items.push(['Shield bypass',f171Pct(r.pierce)]);if(c===7)items.push(['Neighbor outgoing retaliation bonus (full coverage)',f171Pct(P253_BLACK_COUNTER[l])]);")
rep('Black retains 50/75/100% own retaliation reduction.', 'Black retains 50/75/100% own retaliation reduction. Living Black also increases outgoing retaliation of neighbors by 25/40/60% at full coverage; the normal 100/50 edge and 75/75 middle weights apply, strongest aura only. Black hybrids do not grant this new bonus.')
rep('Purple direct and splash damage (including flat strike bonuses) are scaled in every Pure army.', 'Purple direct and splash damage (including flat strike bonuses) are scaled in every Pure army; v2.53 reduces the previous multipliers by 20%.')
rep('Tank · retaliates at 115% attack;','Tank · living Black grants neighbors +25% outgoing retaliation at full coverage; retaliates at 115% attack;')
rep('function p242Pen(u,type=p242Native(u)){',"const P253_MULTI_PEN=[0,.10,.15,.20];\nfunction p253MultiPen(u,type){return type==='physical'&&[2,3,5].includes(u.co)?P253_MULTI_PEN[u.lv]||0:0;}\nfunction p242Pen(u,type=p242Native(u)){")
rep('u.co===12?p241Tier(u,P242_RULES.colorPen)*.5:0));}', 'u.co===12?p241Tier(u,P242_RULES.colorPen)*.5:0)+p253MultiPen(u,type));}')
rep('Shield absorbs either after resistance; existing shield bypass is separate.', 'Yellow, Green and Orange gain 10/15/20% physical armor penetration (Normal/Gold/Platinum), additive with shape penetration and capped at 50%. This applies only to physical damage. Shield absorbs either after resistance; existing shield bypass is separate.')
rep("if(c===5)items.push(['Shield bypass',f171Pct(r.pierce)]);", "if([2,3,5].includes(c))items.push(['Physical armor penetration',f171Pct(P253_MULTI_PEN[l])]);if(c===5)items.push(['Shield bypass',f171Pct(r.pierce)]);")
rep('c===8?p241Tier(u,[.18,.25,.32])','c===8?p241Tier(u,[.25,.35,.45])')
rep('Personal incoming damage reduction 18/25/32%; no shield aura.','Personal incoming damage reduction 25/35/45%; no shield aura.')
rep('Bastion: incoming damage reduction','Bastion: 25/35/45% personal incoming damage reduction')
rep('function p242Pen(u,type=p242Native(u)){', "function p253PentagonPen(u,type){return type==='physical'&&p241Corner(u)===5&&p245Native(u)?P253_MULTI_PEN[u.lv]||0:0;}\nfunction p242Pen(u,type=p242Native(u)){")
rep('+p253MultiPen(u,type));}', '+p253MultiPen(u,type)+p253PentagonPen(u,type));}')
rep('nearby allies gain one extra hit at 15/20/25%.','nearby allies gain one extra hit at 15/20/25%; +10/15/20% physical armor penetration.')
rep('Flurry: extra strikes','Flurry: extra strikes and +10/15/20% physical armor penetration')
rep('Yellow, Green and Orange gain 10/15/20% physical armor penetration (Normal/Gold/Platinum), additive with shape penetration and capped at 50%.','Yellow, Green and Orange gain 10/15/20% physical armor penetration (Normal/Gold/Platinum). Standard Pentagon gains an additional 10/15/20%; Shield does not. Bonuses stack with native shape penetration and cap at 50%.')
s=s[:a]+j+s[b:]
s=s.replace('v2.52','v2.53').replace("F171_VERSION='2.52","F171_VERSION='2.53")
actual=hashlib.sha256(s.encode()).hexdigest();assert actual=='18c857a99cc616506db4431c54fc45b28dbbf7c77a1fd67f961d3d054e454a02',actual;print('ROOTED v2.53',actual)
p.write_text(s,encoding='utf-8')
