"""Speed Formations pacing, visible conveyor, and two-human tournament protocol."""
from pathlib import Path
import hashlib,subprocess,sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v222' not in sys.argv: subprocess.run([sys.executable,str(root/'build222.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='68e8ec8b9c23567078ad48efeb8eed01b7e9f9c79bb5f4b3d6c49a3c41565f9a'
s=s.replace('v2.22','v2.23').replace("F171_VERSION='2.22","F171_VERSION='2.23")
a=s.index('/* Speed Formations: separate');b=s.index('</script>',a)
s=s[:a]+(root/'speed223.js').read_text(encoding='utf-8')+s[b:]
s=s.replace('</html>','<style>'+(root/'speed223.css').read_text(encoding='utf-8')+'</style>\n</html>')
expected='90cece89809e1f6dce38e98f08502e67716697d755d1588144a3f24a681101cf'
actual=hashlib.sha256(s.encode()).hexdigest()
if actual!=expected: raise RuntimeError('v2.23 release hash mismatch')
p.write_text(s,encoding='utf-8');print('ROOTED v2.23 verified',actual)
