"""ROOTED v2.71: verified Arcane crafting difficulty and balance."""
from pathlib import Path
import hashlib,sys,subprocess,json
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build270.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='968909a807e98f2c0584defbb0f0c075fc262d5c0b13cd0142f572864435ec94'
for a,b in json.loads((root/'arcane271.json').read_text(encoding='utf-8')):
    assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b)
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='492737aa32cc2ace8d6392c56175d71926d872cbd0ec4f4d4454cff32046f107',actual
p.write_text(s,encoding='utf-8');print(actual)
