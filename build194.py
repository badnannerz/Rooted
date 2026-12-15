from pathlib import Path
import sys,subprocess,hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v193' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build193.py'),str(out),str(archive)],check=True)
p=out/'index.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='1e613437412b3964f183a050678cc9791751f8357f64042b9bfc707bf0c94ee9'
s=p.read_text(encoding='utf-8').replace('v1.93','v1.94').replace("F171_VERSION='1.93", "F171_VERSION='1.94")
marker='<script type="text/plain" id="f190-pure-engine">'
a,b=s.split(marker,1)
b,tail=b.split('</script>',1)
def change(old,new):
    global b
    assert b.count(old)==1,(old,b.count(old))
    b=b.replace(old,new,1)
change('.60,.75,1.10*lv,2.5/1.15/3','.66,.75,2.05*lv,.70')
change('.11,0,.42*lv,0,0,0,0,0,.08','.06,0,.48*lv,0,0,0,0,0,.08')
change('Blast · 110% attack; 42% splash per neighbor (84% Gold / 126% Platinum)','Blast · 205% attack; 48% splash per neighbor (96% Gold / 144% Platinum)')
change('Purple direct: 110% / 220% / 330%','Purple direct: 205% / 410% / 615%')
change('Purple 223.1% / 446.2% / 669.3%','Purple 346.15% / 692.3% / 1038.45%')
change('Purple splash is 42 / 84 / 126%','Purple splash is 48 / 96 / 144%')
change('Cascade · three 60% hits, each with 11% splash to neighbors','Cascade · three 66% hits, each with 6% splash to neighbors')
change('Barrage · three 72.46% hits; retarget on defeat; evolved armor penetration','Barrage · three 70% hits; retarget on defeat; evolved armor penetration')
change('Orange Heavy Barrage has 3 / 6 / 9 strikes at 72.46% ATK','Orange Heavy Barrage has 3 / 6 / 9 strikes at 70% ATK')
change('Green Triple Cascade has 3 / 6 / 9 strikes at 60% ATK with 11% splash','Green Triple Cascade has 3 / 6 / 9 strikes at 66% ATK with 6% splash')
change('Orange 250% / 500% / 750%, Green 282.9% / 565.8% / 848.7%','Orange 241.5% / 483% / 724.5%, Green 269.1% / 538.2% / 807.3%')
change(',"4,5":[1.05,.98],"5,2":[1.20,.85],"2,4":[1.06,.99]','')
change('Purple beats Orange, Orange beats Green, Green beats Purple.','Orange, Green and Purple have neutral mutual color affinity in Pure; their attacks and formations determine the matchup.')
change('The six attack colors form two counter triangles; secondary colors gain +15% ATK and +8% HP.','Primary colors have a counter triangle; secondary colors have neutral mutual affinity and gain +15% ATK and +8% HP. True Green and Orange tribes divide flat strike and splash bonuses by their average native hit count (3 / 6 / 9) so repeated hits share the bonus budget.')
change('result.pureCounter=({0:.12,1:.52,2:.10,3:.10,4:.32,5:.10}[co]||0)*Math.max(0,(n-2)/5);return result','if([2,5].includes(co)){const div=3*avg;result.strike=(result.strike||0)/div;result.splash=(result.splash||0)/div;}result.pureCounter=({0:.12,1:.52,3:.10}[co]||0)*Math.max(0,(n-2)/5);return result')
change('True same-color runs of 3–7 get these specialized bonuses.','True same-color runs of 3–7 get these specialized bonuses. Green and Orange divide flat strike and splash bonuses across their average native hit count.')
p.write_text(a+marker+b+'</script>'+tail,encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='b8c1dc68423f9390381e9737f49ccc9fcac4215c23662be5411e868a419bb0ea'
print('ROOTED v1.94',hashlib.sha256(p.read_bytes()).hexdigest())
