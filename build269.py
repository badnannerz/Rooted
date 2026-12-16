"""ROOTED v2.69: base Pure Flip balance, independent of Arcane effects."""
from pathlib import Path
import hashlib,sys,subprocess
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build268.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='1dee9386813c994f8b7cc1e9b71d60b2e3fb6a28ba2d5b76c027ecfed0de31e3'
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b)
rep('p245Off(u)?p241Tier(u,c===10?[.12,.20,.28]:c===6?[.10,.16,.22]:[.15,.23,.31]):0','p245Off(u)?p241Tier(u,c===10?[.12,.20,.28]:c===6?[.18,.27,.36]:c===2?[.50,.70,.90]:c===4?[.55,.75,.95]:c===8?[.45,.65,.85]:[.15,.23,.31]):0')
rep('c===1?[.10,.15,.20]:c===5?[.10,.16,.22]:c===7?[.08,.13,.18]:c===9?[.06,.10,.14]','c===1?[.15,.22,.29]:c===5?[.13,.19,.25]:c===7?[.05,.09,.13]:c===9?[.03,.06,.09]')
rep('p245Flip(u)?[.15,.23,.30]:[.05,.075,.10]','p245Flip(u)?[.17,.26,.34]:[.05,.075,.10]')
rep('function p242Pen(u,type=p242Native(u)){return Math.min(.50,','function p242Pen(u,type=p242Native(u)){return Math.min(.50,(p245Flip(u)&&[4,8].includes(p241Corner(u))&&type===p242Native(u)?p241Tier(u,[.10,.15,.20]):0)+')
rep('const shapeGuard=p241Guard(u);if(shapeGuard&&d>0)',"const shapeGuard=p241Guard(u)*(source&&p245Flip(source)&&p241Corner(source)===8&&kind==='direct'?1-p241Tier(source,[.35,.50,.65]):1);if(shapeGuard&&d>0)")
rep('p245DefStar(u)?p241Tier(u,[.25,.50,1])','p245DefStar(u)?p241Tier(u,u.speedMode?[.25,.50,1]:[.20,.40,.75])')
rep('p241Tier(x,[.10,.15,.25]):0),0)));','p241Tier(x,x.speedMode?[.10,.15,.25]:[.08,.12,.20]):0),0)));')
rep("p245Flip(v)&&p241Corner(v)===9&&kind==='splash')r.amount*=1-p241Tier(v,[.15,.25,.35])","p245Flip(v)&&p241Corner(v)===9&&kind==='splash')r.amount*=1-p241Tier(v,[.12,.20,.28])")
for a,b in [('Ring: personal mitigation','Ring: 15/22/29% personal mitigation'),('Lens: focused magic damage','Lens: 50/70/90% bonus damage'),('Diamond: personal attack amplification','Diamond: 55/75/95% bonus damage; +10/15/20 percentage points native penetration'),('Shield: personal mitigation, especially follow-ups','Shield: 13/19/25% personal mitigation, plus follow-up reduction'),('Three-point Star: personal vampirism and damage','Three-point Star: 17/26/34% personal vampirism and 18/27/36% bonus damage'),('Heptagon: personal magic and general mitigation','Heptagon: native resistance and 5/9/13% general mitigation'),('Four-point Star: piercing damage','Four-point Star: 45/65/85% bonus damage, +10/15/20 points native penetration; direct hits ignore 35/50/65% of shape mitigation'),('Nonagon: collateral damage mitigation','Nonagon: 3/6/9% general mitigation and 12/20/28% extra splash mitigation'),('Decagon: personal and team retaliation protection','Decagon: 20/40/75% personal retaliation protection; 8/12/20% to living teammates')]:
 rep(a,b)
rep('roles+=damage*p203Aura(u,b)*.35;','roles+=damage*p203Aura(u,b)*.35;if(p245Flip(u)&&sc===8)roles+=damage*.10*p241Tier(u,[.35,.50,.65]);')
s=s.replace('v2.68','v2.69').replace("F171_VERSION='2.68","F171_VERSION='2.69")
actual=hashlib.sha256(s.encode()).hexdigest();assert actual=='1cf22fe8003520c58b02b0b0823812e43d689a7f8c1af44e0ae9c205d0b35f97',actual;print(actual)
p.write_text(s,encoding='utf-8')
