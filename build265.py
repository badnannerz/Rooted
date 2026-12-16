"""ROOTED v2.65: complete the 30 standard Arcane recipes."""
from pathlib import Path
import hashlib,sys,subprocess,base64,zlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build264.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='c04c1ad3af80e7d266d936e982fe4be74d9bc90c8cdd4ee381d5b7f98f70ac78'
a=s.index('<script type="text/plain" id="f190-pure-engine">')
old='["CRIMSON THUNDER","STORM CIRCUIT","AMETHYST AEGIS"].includes(x)'
assert s.count(old)==1
s=s.replace(old,'["CRIMSON THUNDER","STORM CIRCUIT","AMETHYST AEGIS","CRIMSON RICOCHET"].includes(x)')
b=s.index('</script>',a)
j=zlib.decompress(base64.b64decode((root/'arcane265.b64').read_text().strip())).decode('utf-8')
s=s[:b]+'\n'+j+'\n'+s[b:]
s=s.replace('v2.64','v2.65').replace("F171_VERSION='2.64","F171_VERSION='2.65")
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='7a024b2760bce1dd1ab969b3c9f3d347e643fec591fb66ee39105ba1c7c37282',actual
p.write_text(s,encoding='utf-8');print(actual)
