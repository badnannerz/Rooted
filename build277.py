"""ROOTED v2.77: portrait-friendly Pure Arena crafting toolbar."""
from pathlib import Path
import hashlib,sys,subprocess
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build276.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='a6f449b1f1191f5e53cf226ad0619fbdb335067671f811536b86d9e1ba711579'
assert s.count('</html>')==1
s=s.replace('</html>','<style>'+(root/'portrait277.css').read_text(encoding='utf-8')+'</style>\n</html>')
s=s.replace('v2.76','v2.77').replace("F171_VERSION='2.76","F171_VERSION='2.77")
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='544757e56cb957b9332edfc33fedf7e3821c54bada66f1399fa7ae04d86228a6',actual
print(actual);p.write_text(s,encoding='utf-8')
