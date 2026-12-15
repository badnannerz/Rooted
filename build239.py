"""v2.39: live Grand Ability potency in Pure and Speed, keeping opening stats."""
from pathlib import Path
import hashlib,sys,subprocess
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
proto='--prototype' in sys.argv
if '--local' not in sys.argv:
 subprocess.run([sys.executable,str(root/'build238.py'),str(out),str(archive)]+(['--prototype'] if proto else []),check=True)
p=out/'index.html';s=p.read_text()
assert hashlib.sha256(s.encode()).hexdigest()==('189e592bad67cd8e93706f9a364d73ca55bbb406c7263956702f8148af3b77e2' if proto else '56d540ef7b90819e6c5eb5edea88200180a92777674ad623aee4f3f966b8a2f9')
s=s.replace('v2.38','v2.39').replace("F171_VERSION='2.38","F171_VERSION='2.39")
def rep(o,n):
 global s
 assert s.count(o)==1,(o,s.count(o));s=s.replace(o,n)
rep('function g216Rates(u){','''function g239Attrition(u,g){if(!u.speedMode&&document.documentElement.dataset.ruleset!=='pure')return 1;const living=g.ix.reduce((n,i)=>n+Number(u.f148Team[i]?.h>0),0);return living>=2?living/g.ix.length:0;}
function g216Rates(u){''')
rep('if(!g?.g216)return {};const rates={};','if(!g?.g216)return {};const liveFactor=g239Attrition(u,g),rates={};')
rep('v*g.strength*G216_SCALE/g.g216.dom.length','v*g.strength*G216_SCALE*liveFactor/g.g216.dom.length')
rep('At least two recipe members must live. No extra Grand coordination stats;',"'+(document.documentElement.dataset.ruleset==='pure'?'Grand potency scales with the living fraction of original formation members (for five recruits: 100%, 80%, 60%, 40%, then zero). Resurrected members restore their share. Previously granted armor, healing and starting bonuses are not removed.':'At least two recipe members must live.')+' No extra Grand coordination stats;")
rep('% potency · 2+ living members',"% starting potency · ${document.documentElement.dataset.ruleset==='pure'?'scales with living members; off below 2':'2+ living members'}")
expected='bf4b6d83b0e87db7fa63534d14562e4aa533606e36e4c7a23b9f23891ed33494' if proto else '28e4c403f215d16bb0f915e0b89af74b98a660d65f4bd0332601677ca891cdf8'
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual==expected,actual
p.write_text(s);print('ROOTED v2.39 verified',actual)
