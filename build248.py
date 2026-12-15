"""Add compact power-filtered matchup previews to standard Pure and experimental Duality."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
dual='--duality' in sys.argv
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/('build247.py' if dual else 'build244.py')),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
base='25bb01d5e057e4e85bc8606ec1a017f88a1d11578e41a82a67b0cfcd93a3334d' if dual else '01de70391167192e48d223a95a00b4992e2820a877c9c39b280bbd7d8483fad4'
assert hashlib.sha256(s.encode()).hexdigest()==base
old='2.47' if dual else '2.44'
s=s.replace('v'+old,'v2.48').replace("F171_VERSION='"+old,"F171_VERSION='2.48")
a=s.index('<script type="text/plain" id="f190-pure-engine">');b=s.index('</script>',a)
s=s[:b]+'\n'+(root/'matchups248.js').read_text(encoding='utf-8')+'\n'+s[b:]
actual=hashlib.sha256(s.encode()).hexdigest()
expected='8a4f090ecaa94ea59fdc1f6ee61a729ac0cccdd12a11b78cc782003b33365973' if dual else '1b50f54ddeadc6ddbd8e4f8cf776e77c1a6d0db9f92f9555b7df3e51c28ce50e'
assert actual==expected,actual
p.write_text(s,encoding='utf-8');print('ROOTED v2.48', 'Duality' if dual else 'Pure', actual)
