"""Use a three-point, nine-vertex starburst for the Speed Ninja Star."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v235' not in sys.argv: subprocess.run([sys.executable,str(root/'build235.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='7e80beab827fa9572cba63a3ac18393a5f7d0163cc061e6c2cfd91d4cd7e3354'
s=s.replace('v2.35','v2.36').replace("F171_VERSION='2.35","F171_VERSION='2.36")
# Three outer tips, two concave inner vertices between each pair. Symmetric by 120 degrees.
old='M21 2 27 2 30 17 46 24 30 31 24 46 18 31 2 24 18 17Z'
new='M24 2 29.14 17.87 31.88 22.61 43.05 35 26.74 31.52 21.26 31.52 4.95 35 16.12 22.61 18.86 17.87Z'
assert s.count(old)==1;s=s.replace(old,new)
actual=hashlib.sha256(s.encode()).hexdigest();expected='32c8e294ab084636c9254c7231c0fabe9edd02103c803a566441a830787ef3fc'
if expected!='TO_BE_SET' and actual!=expected: raise RuntimeError('v2.36 hash mismatch '+actual)
p.write_text(s,encoding='utf-8');print('ROOTED v2.36',actual)
