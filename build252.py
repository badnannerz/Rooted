"""ROOTED v2.52: Gray Shield costs one gold per taunt toggle."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build251.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='95f9a1e153b22e2f6823ad557d374ea2ab4a29a8ea3c0bd7bfe19b5487b133e1'
def rep(old,new,n):
    global s
    assert s.count(old)==n,(old,s.count(old),n)
    s=s.replace(old,new)
rep("case 'shield':{if(p.tier<3||p.gold<2||!Number.isInteger(i)||!p.board[i])return false;const u=p.board[i];p.gold-=2;", "case 'shield':{if(p.tier<3||p.gold<1||!Number.isInteger(i)||!p.board[i])return false;const u=p.board[i];p.gold-=1;",2)
rep('2 gold per application. Tap the gray shield','1 gold per application. Tap the gray shield',2)
rep('2g to toggle any taunt.','1g to toggle any taunt.',2)
rep('Gray Shield 2 gold;','Gray Shield 1 gold;',2)
rep("p.ready||p.auto||p.gold<2||!p.board.length?'disabled':''","p.ready||p.auto||p.gold<1||!p.board.length?'disabled':''",2)
rep('<span>2g</span></button>`}\nfunction f156ShieldPick','<span>1g</span></button>`}\nfunction f156ShieldPick',2)
rep('p.ready||p.auto||p.tier<3||p.gold<2||!p.board.length','p.ready||p.auto||p.tier<3||p.gold<1||!p.board.length',2)
rep('Gray Shield · 2g','Gray Shield · 1g',2)
rep('Available Tier 3+, costs 2g per application.','Available Tier 3+, costs 1g per application.',2)
rep('p.tier<3||p.gold<2||b.length<2||b.some(f113Taunt)','p.tier<3||p.gold<1||b.length<2||b.some(f113Taunt)',1)
s=s.replace('v2.51','v2.52').replace("F171_VERSION='2.51","F171_VERSION='2.52")
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='fe5e4e94b478fd3242977d0e4d4c9f68c7eb5a60c5a8fa08ea85c164966ac84d',actual
print('ROOTED v2.52',actual)
p.write_text(s,encoding='utf-8')
