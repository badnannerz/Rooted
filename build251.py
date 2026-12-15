"""ROOTED v2.51: Gray Shield toggles effective taunt, including innate taunt; free Flip."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build250.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='78a3c359005923a368d78ad522074f9b0382807847c7d78cc3b100f3070d6521'
def rep(old,new,n=None):
    global s
    count=s.count(old)
    assert count and (n is None or count==n),(old[:120],count,n)
    s=s.replace(old,new)
# Existing true means force on; absent/false means native default; -1 means force off.
rep('let p250Fallback=false;', '''function p251TauntState(u){return u.tauntShield===-1?-1:u.tauntShield?1:0;}
function p251MergeTaunt(units){return units.map(p251TauntState).find(x=>x!==0)||false;}
let p250Fallback=false;''',1)
rep('const f113Taunt=u=>!!u.tauntShield,','const f113Taunt=u=>p251TauntState(u)===1,',1)
rep('const f113Taunt=u=>p204Innate(u)||!!u.tauntShield||p241Corner(u)===4&&p245Native(u),','const f113Taunt=u=>p251TauntState(u)===-1?false:p251TauntState(u)===1||p204Innate(u)||p241Corner(u)===4&&p245Native(u),',1)
rep('if(p204Innate(u)&&!u.tauntShield)return false;','',1)
rep('tauntShield:!u.tauntShield','tauntShield:f113Taunt(u)?-1:true',2)
rep('if(!u||p204Innate(u))return false;','if(!u)return false;',1)
rep('u.tauntShield=!u.tauntShield;','u.tauntShield=f113Taunt(u)?-1:true;',2)
rep("return p204Innate(u)?'Innate taunt (always on)':u.tauntShield?'Taunt on':'Taunt off';","return f113Taunt(u)?'Taunt on':'Taunt off';",1)
rep("return u.tauntShield?'Taunt on':'Taunt off';","return f113Taunt(u)?'Taunt on':'Taunt off';",1)
rep(' ${p204Innate(u)?\'disabled title="Innate taunt"\':\'\'}','',1)
rep("if(field==='tauntShield'&&p204Innate(u))return;",'',1)
rep("field==='tauntShield'?t.checked:","field==='tauntShield'?(t.checked?true:-1):",1)
# Preserve one explicit setting through crafting; first explicit input wins, first split output inherits.
rep('tauntShield:units.some(u=>u.tauntShield)','tauntShield:p251MergeTaunt(units)')
rep('tauntShield:!!(a.tauntShield||b.tauntShield)','tauntShield:p251MergeTaunt([a,b])')
rep('tauntShield:trio.some(u=>u.tauntShield)','tauntShield:p251MergeTaunt(trio)')
rep('tauntShield:!k&&!!u.tauntShield','tauntShield:!k?p251TauntState(u):false')
rep('tauntShield:i===0&&!!u.tauntShield','tauntShield:i===0?p251TauntState(u):false')
rep('tauntShield:k===0&&!!u.tauntShield','tauntShield:k===0?p251TauntState(u):false')
rep('+!!u.tauntShield','p251TauntState(u)')
rep('!!u.tauntShield','p251TauntState(u)')
# Shop, log, scouting and explicit on/off equipment badges.
rep("u.tauntShield?'Remove shield':'Add shield'","f113Taunt(u)?'Disable taunt':'Enable taunt'")
rep("p.board[m.i].tauntShield?'Equipped':'Removed'","f113Taunt(p.board[m.i])?'Enabled taunt with':'Disabled taunt with'")
rep('u.tauntShield?`<span class="f156equip" title="Gray Shield · equipment taunt">🛡</span>`:\'\'','p251TauntState(u)?`<span class="f156equip" title="Gray Shield · taunt ${f113Taunt(u)?\'enabled\':\'disabled\'}">${f113Taunt(u)?\'🛡\':\'⊘\'}</span>`:\'\'')
rep("u.tauntShield?'taunt':''","f113Taunt(u)?'taunt':''")
rep("u.tauntShield?' · Shield / Taunt':''","f113Taunt(u)?' · Taunt':p251TauntState(u)===-1?' · Taunt disabled':''")
rep("u.tauntShield?' · Shield':''","f113Taunt(u)?' · Taunt':p251TauntState(u)===-1?' · No taunt':''")
rep('2g to add/remove equipment taunt.','2g to toggle any taunt.')
rep('Choose a recruit to toggle equipment taunt. A full army is fine. Other colors can gain or lose equipment taunt. Black, Umbral and Astral always taunt.','Choose any recruit to enable or disable taunt, including innate taunt. Other native abilities remain unchanged.')
rep('Choose a recruit to toggle equipment taunt. A full army is fine. Any color can gain or lose taunt through this shield.','Choose any recruit to enable or disable taunt. Other native abilities remain unchanged.')
rep('Apply again to remove equipment taunt. No army slot needed; no change to color, number, shape or native powers. No color has innate taunt. Merges and fusions retain one shield if any input had one; splitting passes it to the first piece only.','Each application toggles effective taunt, including innate taunt. No army slot needed; other native powers remain unchanged. The first explicit setting in a merge or fusion survives; splitting passes it to the first piece only.')
rep('Toggle a recruit’s equipment taunt. No color has innate taunt; equipped White/Spectral may be targeted but retain retaliation protection.','Toggle any recruit’s effective taunt, including innate taunt. Other native abilities remain unchanged; enabled White/Spectral may be targeted but retain retaliation protection.')
rep('Black, White, Umbral, Spectral, Astral and Gray Shield wearers take direct targeting priority.','Recruits with active taunt take direct targeting priority. Pure Square and Black/White-family innate taunt can be disabled with Gray Shield.')
rep('Innate taunt overrides White and Spectral direct-target protection.','Active taunt overrides White and Spectral direct-target protection.')
rep('Black-family tanks and Gray Shield wearers taunt first','Recruits with active taunt are targeted first')
rep('Direct attacks target innate Black-family tanks and Gray Shield wearers first','Direct attacks target recruits with active taunt first')
rep('Gray Shield wearers draw direct attacks','Recruits with active taunt draw direct attacks')
# Free team-wide Flip, including at zero gold. Keep phase, stale-key and settings validation.
rep("p.ready||p.gold<1||m.key!==p245Key(p,n))return false;p.gold--;p245Apply(p)","p.ready||m.key!==p245Key(p,n))return false;p245Apply(p)",1)
rep('title="Flip army, bench and shop · 1 gold" ${p.ready||p.gold<1?\'disabled\':\'\'}>↻ Flip · 1g','title="Flip army, bench and shop · free" ${p.ready?\'disabled\':\'\'}>↻ Flip · Free',1)
rep('For 1g, switch the entire army','For free, switch the entire army',1)
rep('Flipped army, bench and shop for 1g','Flipped army, bench and shop for free',1)
rep('adjustments>=3||p.gold<1||p.board.length','adjustments>=3||p.board.length',1)
rep("if(p.gold>0){\n  if(f77&&f86View()?.settings?.flipEnabled&&b.length>=f183Limit(p.combatSlots)){const q=copy(p);q.gold--;p245Apply(q);emit({act:'flipteam',key:p245Key(p)},q,'Flip entire stance',false);}","if(f77&&f86View()?.settings?.flipEnabled&&b.length>=f183Limit(p.combatSlots)){const q=copy(p);p245Apply(q);emit({act:'flipteam',key:p245Key(p)},q,'Flip entire stance',false);}\n if(p.gold>0){",1)
s=s.replace('v2.50','v2.51').replace("F171_VERSION='2.50","F171_VERSION='2.51")
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='95f9a1e153b22e2f6823ad557d374ea2ab4a29a8ea3c0bd7bfe19b5487b133e1',actual
p.write_text(s,encoding='utf-8');print('ROOTED v2.51',actual)
