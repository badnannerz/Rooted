"""Fix the Speed cabinet's interaction route, including the mobile A button."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v221' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build221.py'),str(out),str(archive)],check=True)
p=out/'index.html'; s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='39dc8a96ea15e50d599ba9bf3eec479ffbaa77c23dc32f1573618e63d64e9462'
s=s.replace('v2.21','v2.22').replace("F171_VERSION='2.21","F171_VERSION='2.22")
old="{action:'arcade31',id:'speed220',label:'Speed Formations · timed elimination'}"
assert s.count(old)==1
s=s.replace(old,"{action:'speed220',id:'speed220',label:'Speed Formations · timed elimination'}")
old="if(S.area==='arcade')setup(S.area);if(location.hash==='#speed-formations')menu();"
assert s.count(old)==1
s=s.replace(old,"click('interact',()=>interact());\n"+old)
expected='68e8ec8b9c23567078ad48efeb8eed01b7e9f9c79bb5f4b3d6c49a3c41565f9a'
actual=hashlib.sha256(s.encode()).hexdigest()
if actual!=expected: raise RuntimeError('v2.22 release hash mismatch')
p.write_text(s,encoding='utf-8');print('ROOTED v2.22 verified',actual)
