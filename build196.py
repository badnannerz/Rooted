from pathlib import Path
import sys,subprocess,hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v195' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build195.py'),str(out),str(archive)],check=True)
p=out/'index.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='f087756e14ad9c41f4439f90b6cfe1ada8d0be73c13ebb987a10ba03ee855704'
s=p.read_text(encoding='utf-8').replace('v1.95','v1.96').replace("F171_VERSION='1.95","F171_VERSION='1.96")
marker='<script type="text/plain" id="f190-pure-engine">'
a,b=s.split(marker,1)
b,tail=b.split('</script>',1)
def change(old,new):
    global b
    assert b.count(old)==1,(old,b.count(old))
    b=b.replace(old,new,1)
change('))*F104_DPS[init],hp=h+v.armor;', '))*F104_DPS[init]*p196PurpleScale(u,b.length),hp=h+v.armor;')
change('const d=(direct+splash)*rate*(1+.20*r.pierce)*(1+.025*(7-speed));','const d=(direct+splash)*rate*(1+.20*r.pierce)*(1+.025*(7-speed))*p196PurpleScale(u,n);')
marker2="click('arcadeTravel36',fastArcade36);"
change(marker2,(root/'pure196.js').read_text(encoding='utf-8')+'\n'+marker2)
p.write_text(a+marker+b+'</script>'+tail,encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='065a85cde587a9e80ab5b6b2ce3307e56be20fa336936177a0598a43bd19a19e'
print('ROOTED v1.96',hashlib.sha256(p.read_bytes()).hexdigest())
