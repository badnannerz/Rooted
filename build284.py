"""ROOTED v2.84: show damage type in the existing attack indicator."""
from pathlib import Path
import hashlib,sys,subprocess
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build283.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='a34deae7290d5d3a290c194308a3b8afe4e14c438b693426f52120770f5b7ace'
start=s.index('id="f190-pure-engine"');a,s=s[:start],s[start:]
def rep(old,new):
 global s
 assert s.count(old)==1,(old[:150],s.count(old));s=s.replace(old,new)
rep('function p242Resistance(u,type)', '''function p284DamageIcon(u,team=[]){if(u.speedMode||P238_SPEED)return '⚔';const ref=team.find(x=>x.id===u.id)||u,type=u.damageType||p242Type(ref,team);return `<span title="${type==='magic'?'Magic':type==='mixed'?'Mixed physical / magic':'Physical'} damage" aria-label="${type==='magic'?'Magic':type==='mixed'?'Mixed physical and magic':'Physical'} damage">${type==='magic'?'🪄':type==='mixed'?'⚔🪄':'⚔'}</span>`;}
function p242Resistance(u,type)''')
rep('<b>⚔'+chr(36)+'{f104Num(u.a)}','<b>'+chr(36)+'{p284DamageIcon(u,board)}'+chr(36)+'{f104Num(u.a)}')
rep('<b>⚔ '+chr(36)+'{u.a} · ♥','<b>'+chr(36)+'{p284DamageIcon(u,action===\'select\'?(me?.board||[]):[])} '+chr(36)+'{u.a} · ♥')
rep('<b>⚔ '+chr(36)+'{preview.a} · ♥','<b>'+chr(36)+'{p284DamageIcon(u,zone===\'party\'?active:zone===\'rival\'?(v.other.prev||[]):[])} '+chr(36)+'{preview.a} · ♥')
rep('· ⚔'+chr(36)+'{o.unit.a} ♥','· '+chr(36)+'{p284DamageIcon(o.unit)}'+chr(36)+'{o.unit.a} ♥')
s=a+s;s=s.replace('v2.83','v2.84').replace("F171_VERSION='2.83","F171_VERSION='2.84")
actual=hashlib.sha256(s.encode()).hexdigest();assert actual=='942f042382c9b69c6c787de75ab39b87c94d8717a1d069a19818c56a2f442798',actual;print(actual);p.write_text(s,encoding='utf-8')
