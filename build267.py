"""ROOTED v2.67: second flipped Arcane wave."""
from pathlib import Path
import hashlib,sys,subprocess,base64,zlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build266.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='bb17d39cb0da3e346239073cf6c5d4494aaef242b10b2794d793e451340b939d'
a=s.index('<script type="text/plain" id="f190-pure-engine">');b=s.index('</script>',a)
j=zlib.decompress(base64.b64decode((root/'arcane267.b64').read_text().strip())).decode('utf-8')
s=s[:b]+'\n'+j+'\n'+s[b:]
s=s.replace('v2.66','v2.67').replace("F171_VERSION='2.66","F171_VERSION='2.67")
actual=hashlib.sha256(s.encode()).hexdigest();assert actual=='2c05a39fe7ddd7d3bbaff97de8f93c155196b6ce1dc1058640bd4909107d5926',actual;print(actual)
p.write_text(s,encoding='utf-8')
