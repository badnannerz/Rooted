"""Shape-first Speed Formations drafting UI; no engine or protocol changes."""
from pathlib import Path
import hashlib,subprocess,sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v223' not in sys.argv: subprocess.run([sys.executable,str(root/'build223.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='90cece89809e1f6dce38e98f08502e67716697d755d1588144a3f24a681101cf'
s=s.replace('v2.23','v2.24').replace("F171_VERSION='2.23","F171_VERSION='2.24")
a=s.index('function draw(){if(!game||!screenBody)return;');a=s.index('const html=`',a)+len('const html=`');b=s.index('`;\n $(\'s220-content\').innerHTML=html;',a)
s=s[:a]+(root/'layout224.html').read_text().strip()+s[b:]
old="if(!ok&&$('s220-hint'))$('s220-hint').textContent='Invalid craft or no room. Check recipe, evolution and bench capacity.';"
assert s.count(old)==1;s=s.replace(old,"if(!ok&&!guest())toast('Invalid craft / full');")
s=s.replace('</html>','<style>'+(root/'layout224.css').read_text()+'</style>\n</html>')
actual=hashlib.sha256(s.encode()).hexdigest();expected='a2578dc9926e89a9c19f366d4ce25bf8fbe6b0995d189fa099f92f336c9cd39f'
if actual!=expected: raise RuntimeError('v2.24 release hash mismatch')
p.write_text(s,encoding='utf-8');print('ROOTED v2.24',actual)
