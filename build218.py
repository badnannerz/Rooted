"""Build v2.18 on the verified v2.17 release, preserving the earlier build chain."""
from pathlib import Path
import hashlib, subprocess, sys
root = Path(__file__).resolve().parent
out = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive = Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
subprocess.run([sys.executable,str(root/'build217.py'),str(out),str(archive)],check=True)
index=out/'index.html'
s=index.read_text(encoding='utf-8').replace('v2.17','v2.18').replace("F171_VERSION='2.17","F171_VERSION='2.18")
css=(root/'style218.css').read_text(encoding='utf-8')
js=(root/'coach218.js').read_text(encoding='utf-8')
assert s.count('</html>')==1
s=s.replace('</html>','<style>'+css+'</style><script>'+js+'</script>\n</html>')
expected='83c507a3dd9447995a90ac68915dc95a9066c9a33a97790a060940f683cbffa3'
if hashlib.sha256(s.encode('utf-8')).hexdigest()!=expected:
    raise RuntimeError('v2.18 release hash mismatch')
index.write_text(s,encoding='utf-8')
print('ROOTED v2.18 verified:',expected)
