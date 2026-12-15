from pathlib import Path
import sys,subprocess,hashlib,json
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v200' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build200.py'),str(out),str(archive)],check=True)
p=out/'index.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='2511428296d91ad959d816a4579a4b6c259f0c7de485a5303c0847b6614652f6'
s=p.read_text(encoding='utf-8').replace('v2.00','v2.05').replace("F171_VERSION='2.00","F171_VERSION='2.05")
# Character offsets refer to the exact, version-renamed v2.00 HTML above.
for i,n,replacement in reversed(json.loads((root/'patch205.json').read_text(encoding='utf-8'))):
    s=s[:i]+replacement+s[i+n:]
assert hashlib.sha256(s.encode('utf-8')).hexdigest()=='f1926b4242f0aafa1749737c678ad9f881680a36981d19997007f82efcd183cb'
s=s.replace('// v2.05 preview: opposed support shape identities','// v2.05: opposed support shape identities').replace('Pure support shape specialization · preview','Pure support shape specialization')
p.write_text(s,encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='28cda1105829282ac0e472c7c28813c923f6dc1e31cb94a130d341cd0ccb8294'
print('ROOTED v2.05',hashlib.sha256(p.read_bytes()).hexdigest())
