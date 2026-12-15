"""Speed Formations: lightning bolt mascot on title and cabinet."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v231' not in sys.argv: subprocess.run([sys.executable,str(root/'build231.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='b4779a799edfea2d37a9c84b1e67425c7e650a0e8efc81c3d44fe653b006794c'
s=s.replace('v2.31','v2.32').replace("F171_VERSION='2.31","F171_VERSION='2.32")
a=s.index('/* Speed Formations: separate');b=s.index('</script>',a);j=s[a:b]
def rep(old,new):
 global j
 assert j.count(old)==1,(old,j.count(old));j=j.replace(old,new)
rep('${f86Sun()}<h2>SPEED FORMATIONS', '${bolt232()}<h2>SPEED FORMATIONS')
rep('<circle cx="14" cy="22" r="5" fill="#d95061"/><path d="M23 15l6 10H17z" fill="#f5cf58"/>','<path d="M21 13L11 24h8l-2 7 12-13h-9z" fill="#ffdf73" stroke="#bb8240" stroke-width="1"/>')
rep('function hammerIcon231(){', '''function bolt232(){return `<svg class="s232-bolt" viewBox="0 0 64 64" role="img" aria-label="Lightning bolt mascot"><circle cx="32" cy="32" r="29" fill="#203c39" stroke="#aa8951" stroke-width="1.5"/><path d="M35 5L13 36h18l-5 23 26-34H34z" fill="#ffdb70" stroke="#b58032" stroke-width="2" stroke-linejoin="round"/><path d="M33 11L18 33h16" fill="none" stroke="#fff3ba" stroke-width="2.5" stroke-linecap="round"/><circle cx="33" cy="30" r="1.7" fill="#3b3021"/><circle cx="40" cy="30" r="1.7" fill="#3b3021"/><path d="M34 34q3 3 6 0" stroke="#3b3021" stroke-width="1.5" fill="none" stroke-linecap="round"/></svg>`;}
function hammerIcon231(){''')
# Keep the earlier RGB recipe available now that the manual tray is gone. Unlike identical copies, RGB fusion is a color recipe; the user can still use secondary + missing primary manually.
# Preserve normal RGB recruits unless explicitly combined via the existing color merge: automatic evolution remains matching recruits only.
s=s[:a]+j+s[b:]
s=s.replace('#panel.f78-full:has(.s220){background:linear-gradient(155deg', 'html[data-ruleset=pure] #panel.f78-full:has(.s220){background:linear-gradient(155deg').replace('#panel.f78-full:has(.s220)>.top{background:#141211bf}', 'html[data-ruleset=pure] #panel.f78-full:has(.s220)>.top{background:#141211bf}')
actual=hashlib.sha256(s.encode()).hexdigest();expected='cd72e3c0cf0e1bc00147cc7a09498fa14d7ad280aca231da9030fe14255f8db3'
if actual!=expected: raise RuntimeError('v2.32 hash mismatch '+actual)
p.write_text(s,encoding='utf-8');print('ROOTED v2.32',actual)
