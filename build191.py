from pathlib import Path
import sys,subprocess,hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v190' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build190.py'),str(out),str(archive)],check=True)
p=out/'index.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='4c17ea6cb6b50b402d2a25d256434585bca95467c2e2e90292e0cf4357aa3bfc'
s=p.read_text(encoding='utf-8').replace('v1.90','v1.91').replace("F171_VERSION='1.90'","F171_VERSION='1.91'")
marker='<script type="text/plain" id="f190-pure-engine">'
a,b=s.split(marker,1)
b,tail=b.split('</script>',1)
def change(old,new):
    global b
    assert b.count(old)==1,(old,b.count(old))
    b=b.replace(old,new,1)
change('const F112_SHAPE_WEIGHTS=[null,[60,40,0,0,0,0,0],[30,35,35,0,0,0,0],[22,28,30,20,0,0,0],[12,18,25,25,20,0,0],[8,12,18,23,23,16,0],[10,11,13,15,17,18,16]];', 'const F112_SHAPE_WEIGHTS=[null,[60,40,0,0,0,0,0],[40,35,25,0,0,0,0],[34,32,26,8,0,0,0],[29,28,25,18,0,0,0],[23,21,22,22,12,0,0],[18,17,18,20,17,8,2]];')
change('Natural shape unlocks: Tier 1 Circle/Lens, Tier 2 Triangle, Tier 3 Square, Tier 4 Pentagon, Tier 5 Hexagon, Tier 6 Heptagon.', 'Natural Pure shop unlocks: Tier 1 Circle/Lens, Tier 2 Triangle, Tier 3 Square (8%), Tier 4 improves Square availability (18%), Tier 5 Pentagon (12%), Tier 6 Hexagon (8%) and Heptagon (2%).')
change("t===1?'Circle / Lens':F77_SH[F83_CORNERS.indexOf(t+1)],F102_SLOTS[t],F185_SECONDARY[t-1]+'%']))+'<p>*Primary/secondary pool; support colors retain 15% at Tier 3+.","['','Circle / Lens','Triangle (25%)','Square (8%)','Square more common (18%)','Pentagon (12%)','Hexagon (8%) / Heptagon (2%)'][t],F102_SLOTS[t],F185_SECONDARY[t-1]+'%']))+f171Table(['Tier',...Array.from({length:7},(_,i)=>F77_SH[F83_CORNERS.indexOf(i+1)])],[1,2,3,4,5,6].map(t=>[t,...F112_SHAPE_WEIGHTS[t].map(w=>w+'%')]))+'<p>Shape odds are per fresh recruit; stronger shapes appear later and remain rarer. Tier 4 strengthens Square availability and unlocks Rainbow rolls. Shape merges can still create larger shapes earlier. *Primary/secondary pool; support colors retain 15% at Tier 3+.")
p.write_text(a+marker+b+'</script>'+tail,encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='b21837cfe8f403ddbdfbca9a7ea178a2a94cbbbe669e20bd8adbb50ee90af9b2'
print('ROOTED v1.91',hashlib.sha256(p.read_bytes()).hexdigest())
