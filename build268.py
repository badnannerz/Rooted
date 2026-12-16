"""ROOTED v2.68: final flipped Arcane wave and one free arena Flip per round."""
from pathlib import Path
import hashlib,sys,subprocess
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build267.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='2c05a39fe7ddd7d3bbaff97de8f93c155196b6ce1dc1058640bd4909107d5926'
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b)
rep('function p245Apply(p){const flag=', 'function p268CanFlip(p){return p.flipUsedRound268!==p.roundNow;}\nfunction p245Apply(p){p.flipUsedRound268=p.roundNow;const flag=')
rep("if(m.act==='flipteam'){if(!g.settings.flipEnabled)return false;", "if(m.act==='flipteam'){if(!g.settings.flipEnabled||!p268CanFlip(p)||p.flipUsedRound268===g.round)return false;")
rep('title="Flip army, bench and shop · free" ${p.ready?\'disabled\':\'\'}>↻ Flip · Free', 'title="Flip army, bench and shop · free, once per round" ${p.ready||!p268CanFlip(p)?\'disabled\':\'\'}>${p268CanFlip(p)?\'↻ Flip · Free\':\'Flip used\'}')
rep('if(g.settings.flipEnabled&&!flipped246){','if(g.settings.flipEnabled&&!flipped246&&p268CanFlip(p)){')
rep('if(f77&&f86View()?.settings?.flipEnabled&&b.length>=f183Limit(p.combatSlots))','if(f77&&f86View()?.settings?.flipEnabled&&p268CanFlip(p)&&b.length>=f183Limit(p.combatSlots))')
rep('return [p.gold,!!p.flip245,p.board.map(keyUnit)', 'return [p.gold,!!p.flip245,p.flipUsedRound268,p.board.map(keyUnit)')
a=s.index('<script type="text/plain" id="f190-pure-engine">');b=s.index('</script>',a)
s=s[:b]+'\n'+(root/'arcane268.js').read_text(encoding='utf-8')+'\n'+s[b:]
s=s.replace('v2.67','v2.68').replace("F171_VERSION='2.67","F171_VERSION='2.68")
actual=hashlib.sha256(s.encode()).hexdigest();assert actual=='1dee9386813c994f8b7cc1e9b71d60b2e3fb6a28ba2d5b76c027ecfed0de31e3',actual;print(actual)
p.write_text(s,encoding='utf-8')
