"""ROOTED v2.76: nine-corner castle Nonagon and eight-lobed Octagon artwork."""
from pathlib import Path
import hashlib,sys,subprocess
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build274.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='346863854c3fc47a285cf2a3da6cbce42be31e24e5889e00b0569be2b6fc78ea'
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b)
rep('p245Poly(8,10),p245Poly(9),p274Sun()][c]',"p245Poly(8,10),'<polygon points=\"4,5 14,5 14,17 34,17 34,5 44,5 44,32 24,45 4,32\"/>',p274Sun()][c]")
rep('<polygon points="15.58,3.67 32.42,3.67 44.33,15.58 44.33,32.42 32.42,44.33 15.58,44.33 3.67,32.42 3.67,15.58"/>','<path d="M18.45 10.60 Q24.00 -6.00 29.55 10.60 Q45.21 2.79 37.40 18.45 Q54.00 24.00 37.40 29.55 Q45.21 45.21 29.55 37.40 Q24.00 54.00 18.45 37.40 Q2.79 45.21 10.60 29.55 Q-6.00 24.00 10.60 18.45 Q2.79 2.79 18.45 10.60Z"/>')
s=s.replace('v2.74','v2.76').replace("F171_VERSION='2.74","F171_VERSION='2.76")
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='a6f449b1f1191f5e53cf226ad0619fbdb335067671f811536b86d9e1ba711579',actual
print(actual)
p.write_text(s,encoding='utf-8')
