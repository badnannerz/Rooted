"""Enable Brown merges and a three-second post-practice countdown in Speed only."""
from pathlib import Path
import hashlib,subprocess,sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v225' not in sys.argv: subprocess.run([sys.executable,str(root/'build225.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='1af3f3a153b966e802a92a4669caaa9a58bfa3a5908baa8f0f170645bdbe684d'
s=s.replace('v2.25','v2.26').replace("F171_VERSION='2.25","F171_VERSION='2.26")
a=s.index('/* Speed Formations: separate');b=s.index('</script>',a);j=s[a:b]
old='if(mixing&&(!recipe||recipe[2]===8))return null;';assert j.count(old)==1;j=j.replace(old,'if(mixing&&!recipe)return null;')
old='Brown color/both splits produce three primaries.';assert j.count(old)==1;j=j.replace(old,'Merge a secondary with its missing primary to make Brown. Brown color/both splits produce three primaries.')
old='g.start=t+5000*factor(g)';assert j.count(old)==1;j=j.replace(old,'g.start=t+3000*factor(g)')
old='five-second countdown';assert j.count(old)==1;j=j.replace(old,'3, 2, 1, GO! countdown')
s=s[:a]+j+s[b:];actual=hashlib.sha256(s.encode()).hexdigest();expected='2ebaecfdd3adf2f0c13bf4e602ddbcf490e3b183184002e8870c534c307b891c'
if actual!=expected: raise RuntimeError('v2.26 hash mismatch')
p.write_text(s,encoding='utf-8');print('ROOTED v2.26',actual)
