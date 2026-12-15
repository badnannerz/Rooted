"""ROOTED v2.49: team-only Duality Lab flip and cabinet music selection."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
dual='--duality' in sys.argv
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build248.py'),str(out),str(archive)]+(['--duality'] if dual else []),check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
base='8a4f090ecaa94ea59fdc1f6ee61a729ac0cccdd12a11b78cc782003b33365973' if dual else '1b50f54ddeadc6ddbd8e4f8cf776e77c1a6d0db9f92f9555b7df3e51c28ce50e'
assert hashlib.sha256(s.encode()).hexdigest()==base
s=s.replace('v2.48','v2.49').replace("F171_VERSION='2.48","F171_VERSION='2.49")
if dual:
    old='${b.map((u,i)=>`<button data-p245-lab="${side},${i}" title="${esc(p245Desc(u))}">${i+1} ↻</button>`).join(\'\')}<button data-p245-lab="${side},all">Flip all</button>'
    new='<button data-p245-lab="${side},all">${b.every(u=>p245Flip(u))?\'Flipped · Restore standard\':\'Standard · Flip team\'}</button>'
    assert s.count(old)==1
    s=s.replace(old,new)
    old="if(i==='all')f172Teams[+side]=p245Board(b,b.length);else if(b[+i])b[+i]={...b[+i],flip245:!b[+i].flip245};"
    new="if(i!=='all')return;const flag=!b.every(u=>p245Flip(u));f172Teams[+side]=b.map(u=>({...u,flip245:flag}));"
    assert s.count(old)==1
    s=s.replace(old,new)
old="screen==='Formations'?'formations'"
new="(screen==='Formations'||screen==='Formations: Duality')?'formations'"
assert s.count(old)==2
s=s.replace(old,new)
actual=hashlib.sha256(s.encode()).hexdigest()
if dual:
    assert actual=='8534b7b5fe2e1766c0eb5fbe4a1ba1467cba33c6c5b65af4be9ca5d464216e8b',actual
p.write_text(s,encoding='utf-8');print('ROOTED v2.49', 'Duality' if dual else 'Pure', actual)
