"""ROOTED v2.80: on-demand shopkeeper coaching and build paths."""
from pathlib import Path
import hashlib,sys,subprocess
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build279.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='ba8a5c10a308b267f4d7b42c268e8430abfc86237802b6bfc37114c8b0a7608f'
needle=" const row=document.createElement('div');row.className='p218-tools';row.append(toggleButton(true));"
assert s.count(needle)==1
s=s.replace(needle,(root/'keeper280.js').read_text(encoding='utf-8')+needle)
needle='if(menu&&!menu.querySelector(\'.p218-coach\'))menu.append(toggleButton(false));'
assert s.count(needle)==1;s=s.replace(needle,"if(!pure&&menu&&!menu.querySelector('.p218-coach'))menu.append(toggleButton(false));")
assert s.count('</html>')==1;s=s.replace('</html>','<style>'+(root/'keeper280.css').read_text(encoding='utf-8')+'</style>\n</html>')
s=s.replace('v2.79','v2.80').replace("F171_VERSION='2.79","F171_VERSION='2.80")
actual=hashlib.sha256(s.encode()).hexdigest();assert actual=='a085d5ddcdac71df9eb32593a1dfa7b6d3fc15dbf6e42f666bc6f8a0a12de37c',actual;print(actual);p.write_text(s,encoding='utf-8')
