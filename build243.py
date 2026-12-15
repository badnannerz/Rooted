"""Promote the tested ten-shape Pure branch to production; keep Classic intact."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v242-prototype' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build242.py'),str(out),str(archive),'--prototype'],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='923ec423c39dd5c329525880bfe14851e4a91ae232d04966a8fe1f46cbb7ecb3'
s=s.replace('v2.42','v2.43').replace("F171_VERSION='2.42","F171_VERSION='2.43")
old='PURE · TEN-SHAPE PROTOTYPE'
assert s.count(old)==1
s=s.replace(old,'ROOTED PURE · v2.43')
# The guide's inherited version constant was never bumped from 2.15.
a=s.index('<script type="text/plain" id="f190-pure-engine">');b=s.index('</script>',a);j=s[a:b]
old="F171_VERSION='2.15 Pure'"
assert j.count(old)==1
j=j.replace(old,"F171_VERSION='2.43 Pure'")
s=s[:a]+j+s[b:]
actual=hashlib.sha256(s.encode()).hexdigest()
expected='bac8d673cb8360fcc2f4685022b384edd1d9daf7227c65eeae9875e486833658'
assert actual==expected,actual
p.write_text(s,encoding='utf-8');print('ROOTED v2.43 verified',actual)
