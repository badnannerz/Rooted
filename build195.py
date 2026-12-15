from pathlib import Path
import sys,subprocess,hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v194' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build194.py'),str(out),str(archive)],check=True)
p=out/'index.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='b8c1dc68423f9390381e9737f49ccc9fcac4215c23662be5411e868a419bb0ea'
s=p.read_text(encoding='utf-8').replace('v1.94','v1.95').replace("F171_VERSION='1.94","F171_VERSION='1.95")
marker='<script type="text/plain" id="f190-pure-engine">'
a,b=s.split(marker,1)
b,tail=b.split('</script>',1)
marker2="click('arcadeTravel36',fastArcade36);"
assert b.count(marker2)==1
b=b.replace(marker2,(root/'pure195.js').read_text(encoding='utf-8')+'\n'+marker2,1)
p.write_text(a+marker+b+'</script>'+tail,encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='f087756e14ad9c41f4439f90b6cfe1ada8d0be73c13ebb987a10ba03ee855704'
print('ROOTED v1.95',hashlib.sha256(p.read_bytes()).hexdigest())
