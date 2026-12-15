"""Consolidate Scripture Arcade cabinets, retaining the bottom-left station."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v220' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build220.py'),str(out),str(archive)],check=True)
p=out/'index.html'; s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='cab229e5b5f537803cd4d03df89d6b2d8c758cc58891d9faa99e649401181b9f'
s=s.replace('v2.20','v2.21').replace("F171_VERSION='2.20","F171_VERSION='2.21")
for old in ["add('arcCab_learn',5,7,1,1,{action:'arcade31',id:'learn',label:'Verse station · learn next'});", "add('arcCab_review',14,7,1,1,{action:'arcade31',id:'review',label:'Review station · due verses'});", "add('arcCab_chapter',14,10,1,1,{action:'arcade31',id:'chapter',label:'Chapter challenge station'});", "add('arcCab_psalms',10,7,1,1,{action:'arcade31',id:'psalms33',label:'Psalms Arcade · memorize a whole psalm'});"]:
    assert s.count(old)==2
    s=s.replace(old,'')
old="add('arcCab_chain',5,10,1,1,{action:'arcade31',id:'chain',label:'Sequence station'});"
assert s.count(old)==2
s=s.replace(old,"add('arcCab_chain',5,10,1,1,{action:'arcade31',id:'scripture221',label:'Scripture Arcade · all study modes'});")
expected='39dc8a96ea15e50d599ba9bf3eec479ffbaa77c23dc32f1573618e63d64e9462'
actual=hashlib.sha256(s.encode()).hexdigest()
if actual!=expected: raise RuntimeError('v2.21 release hash mismatch')
p.write_text(s,encoding='utf-8');print('ROOTED v2.21 verified',actual)
