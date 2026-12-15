"""Restore the standard seven-corner Lightning Bolt art in Duality."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'duality-dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v246' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build246.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='6a2c4317d07af75d0b2a79491efd8a302af64be48c595a8325379882314cf3bf'
old='if(c===7&&!p245Flip(u))return \'<path d="M34 2 7 28 20 28 14 46 42 18 28 18 30 9Z"/>\';'
assert s.count(old)==1
# Fall through to the ordinary Pure silhouette; flipped Heptagon is untouched.
s=s.replace(old,'').replace('v2.46','v2.47').replace("F171_VERSION='2.46","F171_VERSION='2.47")
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='25bb01d5e057e4e85bc8606ec1a017f88a1d11578e41a82a67b0cfcd93a3334d',actual
p.write_text(s,encoding='utf-8');print('ROOTED v2.47 Duality verified',actual)
