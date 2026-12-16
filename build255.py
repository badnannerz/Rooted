"""ROOTED v2.55: triple personal Flurry strikes and half-strength neighbor Flurry."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build254.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='7253d1dcc82dd2236403b85d0c89d2844f63878a9826cc84a6c78def0001050a'
def rep(old,new,n=1):
    global s
    assert s.count(old)==n,(old,s.count(old),n)
    s=s.replace(old,new)
rep('function p241Extra(u,team,n){const own=p241Corner(u)===5&&p245Native(u)?n+1:0,ally=p241Aura(team,u,5,[.15,.20,.25],.40);return {own,ally,ownRate:own?p241Tier(u,[.25,.35,.45]):0,count:own+Number(ally>0)};}', '''const P255_RATE=[.25,.35,.45];
function p241Extra(u,team,n){const own=p241Corner(u)===5&&p245Native(u)?2*n:0,weight=(team||[]).reduce((sum,x)=>sum+(x!==u&&p245Native(x)&&p241Corner(x)===5&&(x.h===undefined||x.h>0)?p214Weight(team,x,u):0),0),coverage=Math.min(1,weight),allyHits=n*coverage,allyCount=Math.ceil(allyHits),allyRate=weight?p241Aura(team,u,5,P255_RATE,Infinity)/weight:0;return {own,ally:allyRate,allyHits,allyCount,ownRate:own?p241Tier(u,P255_RATE):0,count:own+allyCount};}''')
rep('shapeExtra.ownRate:shapeExtra.ally):1','shapeExtra.ownRate:shapeExtra.ally*Math.min(1,Math.max(0,shapeExtra.allyHits-(q-baseNative-shapeExtra.own)))):1')
rep('sa.ally/Math.max(1,r.count[c])','sa.ally*sa.allyHits/Math.max(1,r.count[c])')
rep('Double own native hits plus one additional personal hit, all extra hits at 25/35/45% damage; nearby allies gain one extra hit at 15/20/25%; +10/15/20% physical armor penetration.', 'Triple own native strikes; extra hits deal 25/35/45% native strike damage. Living Pentagons grant nearby allies half the personal bonus (up to one extra native set at full coverage, including other Pentagons); positional weights apply, partial final strikes deal proportionally less damage. Neighbor coverage caps at 100%; source evolution sets weighted extra-hit damage. +10/15/20% physical armor penetration.')
rep('Flurry: double native strikes plus one extra personal hit and +10/15/20% physical armor penetration','Flurry: triple native strikes; nearby allies gain up to double native strikes; extra strikes at 25/35/45% damage; +10/15/20% physical armor penetration')
s=s.replace('v2.54','v2.55').replace("F171_VERSION='2.54","F171_VERSION='2.55")
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='ac82c13e1804111a973062fb1b9ac7a3e9ed2072a58cd61940912c81f0381796',actual
print('ROOTED v2.55',actual)
p.write_text(s,encoding='utf-8')
