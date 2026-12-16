"""ROOTED v2.73: Formation Book."""
from pathlib import Path
import hashlib,sys,subprocess,json,zlib,base64
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build272.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='9eb3d8d13dd0c5d603407977121dcdd047ae290f52f56e5e1f98fa6e6c415a70'
assets=json.loads(zlib.decompress(base64.b64decode((root/'book273.b64').read_text())))
marker='</script><script>\n(()=>{const pure=new URL(location.href)'
assert s.count(marker)==1
s=s.replace(marker,assets['book273.js']+'\n'+marker)
s=s.replace('Pure Formation Atlas\';b.onclick=()=>f171Open(\'almanac\')','Formation Book\';b.onclick=()=>f171Open(\'book\')')
s=s.replace('</html>','<style>'+assets['book273.css']+'</style>\n</html>')
s=s.replace('v2.72','v2.73').replace("F171_VERSION='2.72","F171_VERSION='2.73")
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='e775e1ca49837e857b466344de0fbf6faab43993be191f744fbb6c9b6882d977',actual
p.write_text(s,encoding='utf-8');print(actual)
