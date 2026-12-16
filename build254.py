"""ROOTED v2.54: one additional personal Pentagon Flurry strike."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build253.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='18c857a99cc616506db4431c54fc45b28dbbf7c77a1fd67f961d3d054e454a02'
def rep(old,new,n=1):
    global s
    assert s.count(old)==n,(old,s.count(old),n)
    s=s.replace(old,new)
rep('const own=p241Corner(u)===5&&p245Native(u)?n:0,ally=', 'const own=p241Corner(u)===5&&p245Native(u)?n+1:0,ally=')
rep('Double own native hits, extra hits at 25/35/45% damage;', 'Double own native hits plus one additional personal hit, all extra hits at 25/35/45% damage;')
rep('Flurry: extra strikes and +10/15/20% physical armor penetration','Flurry: double native strikes plus one extra personal hit and +10/15/20% physical armor penetration')
s=s.replace('v2.53','v2.54').replace("F171_VERSION='2.53","F171_VERSION='2.54")
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='7253d1dcc82dd2236403b85d0c89d2844f63878a9826cc84a6c78def0001050a',actual
print('ROOTED v2.54',actual)
p.write_text(s,encoding='utf-8')
