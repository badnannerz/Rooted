"""ROOTED v2.79: classify three-recruit Pure shape patterns as alternating."""
from pathlib import Path
import hashlib,sys,subprocess
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build278.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='171dc451e0ab598869d4e173f7bd44574823dcf9569ecee889cdd83de54ca50d'
start=s.index('id="f190-pure-engine"');a,s=s[:start],s[start:]
for old,new in [
 ('if(goalSlots%2){add(\'Pyramid\'', 'if(goalSlots>=5&&goalSlots%2){add(\'Pyramid\''),
 ('if(goalSlots>=4)for(let z=1;', 'if(goalSlots>=3)for(let z=1;'),
 ('(m>=2||(m===1&&Math.abs(d)===4))','(m>=2||(P238_SPEED&&m===1&&Math.abs(d)===4))'),
]:
 assert s.count(old)==1,(old,s.count(old));s=s.replace(old,new)
s=a+s
s=s.replace('v2.78','v2.79').replace("F171_VERSION='2.78","F171_VERSION='2.79")
actual=hashlib.sha256(s.encode()).hexdigest();assert actual=='ba8a5c10a308b267f4d7b42c268e8430abfc86237802b6bfc37114c8b0a7608f',actual;print(actual);p.write_text(s,encoding='utf-8')
