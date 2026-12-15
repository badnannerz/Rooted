from pathlib import Path
import sys,subprocess,hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v196' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build196.py'),str(out),str(archive)],check=True)
p=out/'index.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='065a85cde587a9e80ab5b6b2ce3307e56be20fa336936177a0598a43bd19a19e'
s=p.read_text(encoding='utf-8').replace('v1.96','v1.97').replace("F171_VERSION='1.96","F171_VERSION='1.97")
marker='<script type="text/plain" id="f190-pure-engine">'
a,b=s.split(marker,1)
b,tail=b.split('</script>',1)
def change(old,new):
    global b
    assert b.count(old)==1,(old,b.count(old))
    b=b.replace(old,new,1)
change(" snap('Formations clash!'", " p197Init(boards);snap('Formations clash!'")
change('return {id,sh,co,n,a,h,max,armor,lv,stack,startStack,tauntShield,retaliationProtection:', 'return {id,sh,co,n,a,h,max,armor,lv,stack,startStack,tauntShield,...(u.openingArmor!==undefined?{openingArmor:u.openingArmor}:{}),retaliationProtection:')
change('f148ActionStart(u);let actionBlocked=0;', 'p197Expire(u);f148ActionStart(u);let actionBlocked=0;')
change('if(raised.some(x=>x.id===u.id))break}}', 'if(raised.some(x=>x.id===u.id))break}if(u.openingArmor!==undefined)p197End(boards,u,frames.at(-1));}')
change('u.f148Cycle=cycle;u.f148Actions=0;', 'u.f148Cycle=cycle;if(cycle>0)p197Expire(u);u.f148Actions=0;')
change('hp=h+v.armor;atkSum+=damage;', 'hp=h+v.armor+(b.length===3?.35*p197Budget(u,h):0);atkSum+=damage;')
change('stats+=v.a*f112ColorAtk(u)*F104_DPS[init]+v.h*f112ColorHP(u)*f104HP(u)+v.armor;', 'stats+=v.a*f112ColorAtk(u)*F104_DPS[init]+v.h*f112ColorHP(u)*f104HP(u)+v.armor+(b.length===3?.35*p197Budget(u,h):0);')
change("const P195_COLOR={'0,1':.8711,'1,3':1.1544,'3,0':.8445};", "const P195_COLOR={'0,1':.8749,'1,3':1.0957,'3,0':.8519};")
change('const P195_SHAPE={AD:1.0137,DS:1.0261,SU:1.1024,UA:1.0171,AS:.967,DU:1.0374};', 'const P195_SHAPE={AD:1.0226,DS:1.0626,SU:1.0787,UA:1.0039,AS:1.0102,DU:1.0511};')
change("click('arcadeTravel36',fastArcade36);",(root/'pure197.js').read_text(encoding='utf-8')+'\n'+"click('arcadeTravel36',fastArcade36);")
p.write_text(a+marker+b+'</script>'+tail,encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='8aabb978c420b8570cf288e0817eb533d32a7be38a16eac129a0325e79892acc'
print('ROOTED v1.97',hashlib.sha256(p.read_bytes()).hexdigest())
