"""Replace the two-corner Lens with a crescent Moon in both engines; reserve the 8-corner bolt."""
from pathlib import Path
import hashlib, re, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v232' not in sys.argv: subprocess.run([sys.executable,str(root/'build232.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='cd72e3c0cf0e1bc00147cc7a09498fa14d7ad280aca231da9030fe14255f8db3'
s=s.replace('v2.32','v2.33').replace("F171_VERSION='2.32","F171_VERSION='2.33")
# Only the geometric shape is renamed. Keep the actual optical beacon lens in the RPG story.
for old,new in [('Lenses','Moons'),('lenses','moons'),('Lens','Moon'),('lens','moon')]:
 s=re.sub(r'\b'+old+r'\b',lambda m: m.group() if old=='lens' and any(x in s[max(0,m.start()-70):m.end()+70] for x in ['Eternal Sentinel','The lens fits every beacon','Final beacon lens']) else new,s)
# Two-corner unit ID stays 3 and corner count stays 2. All recruit art shares this path.
def rep(old,new,n):
 global s
 assert s.count(old)==n,(old,s.count(old));s=s.replace(old,new)
rep('M2 24 Q24 -12 46 24 Q24 60 2 24 Z','M34 3 A22 22 0 1 0 34 45 Q12 24 34 3 Z',2)
rep('M3 0Q12 -14 21 0Q12 14 3 0Z','M16 -8 A9 9 0 1 0 16 8 Q6 0 16 -8 Z',2)
rep('x="24" y="${u.sh===1?34:30}"','x="${u.sh===3?15:24}" y="${u.sh===1?34:30}"',2)
rep('Math.min(f117Label(u).length>=2?16:19,','Math.min(u.sh===3?(f117Label(u).length>=2?11:15):f117Label(u).length>=2?16:19,',2)
rep('[6,42],[2,45]','[3,45],[2,45]',1)
# Reserved geometry deliberately excluded from shop, merge, Lab and combat arrays.
rep('const F83_CORNERS=[1,3,4,2,5,6,7];','const F83_CORNERS=[1,3,4,2,5,6,7];const F233_RESERVED_SHAPE=Object.freeze({name:"Lightning Bolt",corners:8,points:"37,3 13,30 24,30 10,45 29,45 24,61 53,24 35,24"});',2)
rep('M35 5L13 36h18l-5 23 26-34H34z','M37 3L13 30H24L10 45H29L24 61L53 24H35Z',1)
rep('M33 11L18 33h16','M34 11L20 27H29',1)
rep('M21 13L11 24h8l-2 7 12-13h-9z','M37 3L13 30H24L10 45H29L24 61L53 24H35Z',1)
rep('fill="#ffdf73" stroke="#bb8240" stroke-width="1"','transform="translate(9 11) scale(.34)" fill="#ffdf73" stroke="#bb8240" stroke-width="2"',1)
actual=hashlib.sha256(s.encode()).hexdigest();expected='427d2447dda24bfb66b270aea8d6d8830984b33c550406dfdaa2b58436d90b0b'
if expected!='TO_BE_SET' and actual!=expected: raise RuntimeError('v2.33 hash mismatch '+actual)
p.write_text(s,encoding='utf-8');print('ROOTED v2.33',actual)
