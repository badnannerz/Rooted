from pathlib import Path
import sys,subprocess,hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v191' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build191.py'),str(out),str(archive)],check=True)
p=out/'index.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='b21837cfe8f403ddbdfbca9a7ea178a2a94cbbbe669e20bd8adbb50ee90af9b2'
s=p.read_text(encoding='utf-8').replace('v1.91','v1.92').replace("F171_VERSION='1.91'","F171_VERSION='1.92'")
marker='<script type="text/plain" id="f190-pure-engine">'
a,b=s.split(marker,1)
b,tail=b.split('</script>',1)
b=b.replace("F171_VERSION='1.88 Pure'","F171_VERSION='1.92 Pure'")
marker2="click('arcadeTravel36',fastArcade36);"
assert b.count(marker2)==1
b=b.replace(marker2,(root/'pure192.js').read_text(encoding='utf-8')+'\n'+marker2,1)
p.write_text(a+marker+b+'</script>'+tail,encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='8aee7544651311a53f110d387323d8ee59c66ffc4e1211d520b0e54eba7824d7'
print('ROOTED v1.92',hashlib.sha256(p.read_bytes()).hexdigest())
