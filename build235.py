"""Correct flat-top eight-corner lightning bolt and nine-corner starburst geometry."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v234' not in sys.argv: subprocess.run([sys.executable,str(root/'build234.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='62710c86d0d0eff228341b6dfd5b3408988ce644244a4e3ff96e04c5482cd79d'
s=s.replace('v2.34','v2.35').replace("F171_VERSION='2.34","F171_VERSION='2.35")
# One flat top, one classic zigzag, eight distinct non-collinear vertices.
bolt=[(22,3),(38,3),(28,18),(39,18),(12,45),(19,28),(7,28),(15,10)]
# Four sharp rays, with a small bevel at the top ray: nine vertices.
star=[(21,2),(27,2),(30,17),(46,24),(30,31),(24,46),(18,31),(2,24),(18,17)]
def path(pts):return 'M'+' '.join(f'{x} {y}' for x,y in pts)+'Z'
def rep(old,new,n):
 global s
 assert s.count(old)==n,(old,s.count(old));s=s.replace(old,new)
rep('M27.8 2.2 9.5 22.5 18.3 22.5 7.3 33.8 22.1 33.8 18.3 45.8 40.5 18.1 26.6 18.1Z',path(bolt),1)
rep('M24 2 29 16 45 11 36 25 44 39 27 35 17 46 15 29 2 22Z',path(star),1)
# Same silhouette at 64px in the mascot, cabinet and reserved shape metadata.
big=[(round(x*4/3),round(y*4/3)) for x,y in bolt]
rep('M37 3L13 30H24L10 45H29L24 61L53 24H35Z',path(big),2)
rep('37,3 13,30 24,30 10,45 29,45 24,61 53,24 35,24',' '.join(f'{x},{y}' for x,y in big),2)
rep('M34 11L20 27H29','M32 10H42L32 24',1)
# Move mascot facial features into the new silhouette.
rep('<circle cx="33" cy="30" r="1.7" fill="#3b3021"/><circle cx="40" cy="30" r="1.7" fill="#3b3021"/><path d="M34 34q3 3 6 0"','<circle cx="27" cy="29" r="1.7" fill="#3b3021"/><circle cx="34" cy="29" r="1.7" fill="#3b3021"/><path d="M28 33q3 3 6 0"',1)
actual=hashlib.sha256(s.encode()).hexdigest();expected='7e80beab827fa9572cba63a3ac18393a5f7d0163cc061e6c2cfd91d4cd7e3354'
if expected!='TO_BE_SET' and actual!=expected: raise RuntimeError('v2.35 hash mismatch '+actual)
p.write_text(s,encoding='utf-8');print('ROOTED v2.35',actual)
