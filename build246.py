"""Duality experiment: keep global Flip and restore one-gold Trim/Add."""
from pathlib import Path
import hashlib,sys,subprocess
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve(); archive=Path(sys.argv[2]).resolve()
if '--from-v245' not in sys.argv: subprocess.run([sys.executable,str(root/'build245.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text();assert hashlib.sha256(s.encode()).hexdigest()=='5b72e9e70ae3cfa90deef0add30f2cf8dd94bf50d21b44aba48f3084a55eac81'
s=s.replace('v2.45','v2.46').replace("F171_VERSION='2.45","F171_VERSION='2.46")
a=s.index('<script type="text/plain" id="f190-pure-engine">');b=s.index('</script>',a);j=s[a:b]
def rep(o,n):
 global j
 assert j.count(o)==1,(o[:100],j.count(o));j=j.replace(o,n,1)
rep('function p244Adjusted(p,z,i,delta){return null;','function p244Adjusted(p,z,i,delta){')
rep("if(m.act==='adjustshape')return false;", "if(m.act==='adjustshape'){const u=p244Adjusted(p,m.z,m.i,m.delta);if(!u||g.phase!=='recruit'||p.hp<=0||m.unit!==f87List(p,m.z)[m.i].id||m.stance!==!!p.flip245||m.shape!==f87List(p,m.z)[m.i].sh)return false;p.gold--;f87List(p,m.z)[m.i]=u;if(m.z==='party')f119AutoFuse(g,p);return true}")
rep('<button data-command="flipteam"', '''<button data-command="mode-trim" title="Trim one corner · 1 gold" aria-pressed="${mode==='trim'}" ${p.ready||p.gold<1?'disabled':''}>Trim · 1g</button><button data-command="mode-add" title="Add one corner · 1 gold" aria-pressed="${mode==='add'}" ${p.ready||p.gold<1?'disabled':''}>Add · 1g</button><button data-command="flipteam"''')
rep("{act:'adjustshape',z,i,delta,unit:u.id}","{act:'adjustshape',z,i,delta,unit:u.id,stance:!!p.flip245,shape:u.sh}")
start=j.index(' function adjustBest(){');end=j.index(' let rolls=0,changed=0;',start)
j=j[:start]+''' function adjustBest(){if(easy||adjustments>=3||p.gold<1||p.board.length<g.settings.shapes||pursuing)return false;const b=p.board,n=f183Limit(g.settings.shapes),base=score(b);let best=null;if(!flipped246){const gain=score(p245Board(b))-base;if(gain>=Math.max(5,base*.02))best={gain,m:{act:'flipteam',key:p245Key(p,n)}};}for(let i=0;i<b.length;i++)for(const delta of [-1,1]){const u=p244Adjusted(p,'party',i,delta);if(!u)continue;const after=f120Preview(replace(b,i,u)),gain=score(after)-base;if(after.length<Math.min(b.length,g.settings.shapes)&&after.length<b.length-2)continue;if(!best||gain>best.gain)best={gain,m:{act:'adjustshape',z:'party',i,delta,unit:b[i].id,stance:!!p.flip245,shape:b[i].sh}};}if(!best||best.gain<Math.max(5,base*.018))return false;if(act(best.m)){adjustments++;if(best.m.act==='flipteam')flipped246=true;return true}return false;}
'''+j[end:]
rep('let adjustments=0;','let adjustments=0,flipped246=false;')
rep('Damage type remains unchanged; attack/defense role, penetration/resistance and inherent abilities change.</p>', 'Damage type remains unchanged; attack/defense role, penetration/resistance and inherent abilities change.</p><p><b>Trim / Add:</b> Pay 1g to remove or add one corner to an army or shop recruit (1–10). The recruit retains the current stance, color, evolution and equipment; matching triples may fuse.</p>')
s=s[:a]+j+s[b:]
a=s.index('Pure progression planner, cross-shop');b=s.index('</script>',a);j=s[a:b]
rep("if(b.length>=f183Limit(p.combatSlots)){const q=copy(p);q.gold--;p245Apply(q);emit({act:'flipteam',key:p245Key(p)},q,'Flip entire stance',false);}","""if(b.length>=f183Limit(p.combatSlots)){const q=copy(p);q.gold--;p245Apply(q);emit({act:'flipteam',key:p245Key(p)},q,'Flip entire stance',false);}
  for(let i=0;i<b.length;i++)for(const delta of [-1,1]){const u=p244Adjusted(p,'party',i,delta);if(!u)continue;const q=copy(p);q.gold--;q.board[i]=u;emit({act:'adjustshape',z:'party',i,delta,unit:b[i].id,stance:!!p.flip245,shape:b[i].sh},q,`${delta>0?'Add':'Trim'} corner on slot ${i+1}`);}""")
s=s[:a]+j+s[b:]
actual=hashlib.sha256(s.encode()).hexdigest();assert actual=='6a2c4317d07af75d0b2a79491efd8a302af64be48c595a8325379882314cf3bf',actual;print('Duality v2.46',actual);p.write_text(s)
