"""ROOTED v2.70: verified Pure shape balance and targeted Arcane improvements."""
from pathlib import Path
import hashlib,sys,subprocess
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build269.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='1cf22fe8003520c58b02b0b0823812e43d689a7f8c1af44e0ae9c205d0b35f97'
def r(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
r('c===4?[.55,.75,.95]','c===4?[.95,1.35,1.50]')
r('Diamond: 55/75/95% bonus damage','Diamond: 95/135/150% bonus damage')
r('u.speedMode?[.25,.50,1]:[.20,.40,.75]','u.speedMode?[.25,.50,1]:[.15,.30,.55]')
r('x.speedMode?[.10,.15,.25]:[.08,.12,.20]','x.speedMode?[.10,.15,.25]:[.04,.07,.11]')
r('Decagon: 20/40/75% personal retaliation protection; 8/12/20% to living teammates','Decagon: 15/30/55% personal retaliation protection; 4/7/11% to living teammates')
r('c===10?[.12,.20,.28]','c===10?[.55,.75,.75]')
r('Radiance: personal magic damage and retaliation resistance','Radiance: 55/75/75% bonus damage and retaliation resistance')
r('Math.min(1.35,p261Rate(g)*1.8)','Math.min(1,p261Rate(g)*1.25)')
r('p261Rate(g)*2*p241Tier(donor,[.25,.35,.45])','p261Rate(g)*1.35*p241Tier(donor,[.25,.35,.45])')
r('Casal Circle borrows Bastion mitigation and Ninja Star ricochet from its companions.','Casal Circle borrows 37.5/62.5/93.75% of living Bastion mitigation and 40.5/67.5/101.25% of living Ninja Star ricochet.')
r("cs:[0,co,1],lv:3,detail,match:name","cs:key==='conduitprism'||key==='conduitbastion'?[6,co,7]:[0,co,1],lv:3,detail,match:name")
r('Actual allied counter damage from either companion heals the weakest other living member for 12/20/30% of damage.','Actual counter damage from any of the three members heals the weakest other living member for 18/30/45% of damage.')
r("if(g&&v!==g.anchor&&counter>0){const x=p267Weak(g,v);if(x){p261Heal(x,counter*p261Rate(g)*.40,enemies,events);labels.push('AZURE SEAL');}}","if(g&&counter>0){const x=p267Weak(g,v);if(x){p261Heal(x,counter*p261Rate(g)*.60,enemies,events);labels.push('AZURE SEAL');}}")
r('Healing received by the three members grants armor equal to 15/25/37.5% of actual healing, capped at 25% max HP per battle per member.','The three members gain 6/10/15 percentage points of vampirism (90% total cap). Actual healing grants armor equal to 24/40/60% of healing, capped at 25% max HP per battle per member.')
r('e.heal*p261Rate(g)*.50,Math.max(0,x.max*.25-(x.p266SealArmor||0))','e.heal*p261Rate(g)*.80,Math.max(0,x.max*.25-(x.p266SealArmor||0))')
needle='const p268EclipseBefore=p261Eclipse;'
r(needle,"const p270VampBefore=p203Aura;p203Aura=function(u,b){return Math.min(.90,p270VampBefore(u,b)+p261Rate(p261Active(u,'sanctuaryseal',true))*.20);};\n"+needle)
s=s.replace('v2.69</title>','v2.70</title>').replace('· v2.69</small>','· v2.70</small>').replace('Light v2.69 • KJV','Light v2.70 • KJV').replace("F171_VERSION='2.69 Pure'","F171_VERSION='2.70 Pure'").replace("includes('v2.69')","includes('v2.70')").replace("replace('v2.69','v2.69 Pure')","replace('v2.70','v2.70 Pure')")
actual=hashlib.sha256(s.encode()).hexdigest();assert actual=='968909a807e98f2c0584defbb0f0c075fc262d5c0b13cd0142f572864435ec94',actual;print(actual)
p.write_text(s,encoding='utf-8')
