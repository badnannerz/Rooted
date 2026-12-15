"""Speed Formations: drag and drop with authoritative atomic moves/merges."""
from pathlib import Path
import hashlib,subprocess,sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v226' not in sys.argv: subprocess.run([sys.executable,str(root/'build226.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='2ebaecfdd3adf2f0c13bf4e602ddbcf490e3b183184002e8870c534c307b891c'
s=s.replace('v2.26','v2.27').replace("F171_VERSION='2.26","F171_VERSION='2.27")
a=s.index('/* Speed Formations: separate');b=s.index('</script>',a);j=s[a:b]
def rep(old,new):
 global j
 assert j.count(old)==1,(old,j.count(old));j=j.replace(old,new)
rep("switch(a.type){case 'take':","switch(a.type){case 'drag':return dragAction(g,p,a,auto);case 'take':")
rep("['take','discard','move','split','merge','stationIn','stationOut','stationFuse','stationBreak','fuse'].includes(a.type)","['drag','take','discard','move','split','merge','stationIn','stationOut','stationFuse','stationBreak','fuse'].includes(a.type)")
rep('function clearPractice(){practice=null;', 'function clearPractice(){clearDrag227();practice=null;')
rep('window.speed220={', (root/'drag227.js').read_text()+'\nwindow.speed220={')
rep('Tap recruits as they pass.', 'Tap or drag recruits as they pass. Move returns recruits to the conveyor; Merge combines dragged shapes using the selected scope.')
s=s[:a]+j+s[b:];s=s.replace('</html>','<style>'+(root/'drag227.css').read_text()+'</style>\n</html>')
actual=hashlib.sha256(s.encode()).hexdigest();expected='5d12351940ae94328d44f4ca7f46aa024086689936fe6d1a95bb837d9c37f006'
if actual!=expected: raise RuntimeError('v2.27 hash mismatch')
p.write_text(s,encoding='utf-8');print('ROOTED v2.27',actual)
