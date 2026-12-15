from pathlib import Path
import sys,subprocess,hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v205' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build205.py'),str(out),str(archive)],check=True)
p=out/'index.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='28cda1105829282ac0e472c7c28813c923f6dc1e31cb94a130d341cd0ccb8294'
s=p.read_text(encoding='utf-8').replace('v2.05','v2.06').replace("F171_VERSION='2.05","F171_VERSION='2.06")
marker='<script type="text/plain" id="f190-pure-engine">'
a,b=s.split(marker,1)
b,tail=b.split('</script>',1)
def change(old,new):
    global b
    assert b.count(old)==1,(old,b.count(old))
    b=b.replace(old,new,1)
change("if(![1,2,4].includes(bit)||f77.toolMode!=='merge')return;", "if(![1,4].includes(bit)||!['merge','split'].includes(f77.toolMode))return;")
change("root.querySelectorAll('[data-zone]').forEach(b=>{b.onclick=e=>", "root.querySelectorAll('[data-zone]').forEach(b=>{if(f77.toolMode==='split'&&['party','shop'].includes(b.dataset.zone)){b.style.touchAction='manipulation';b.onclick=e=>{e.preventDefault();e.stopPropagation();f91Tap(b.dataset.zone,+b.dataset.i)};return;}b.onclick=e=>")
change('>Split · 1g/attr</button>',">Split${mode==='split'?' · '+cost+'g':''}</button>")
change("[[1,'Shape','Add sides'],[4,'Color','Mix compatible colors']]", "[[1,'Shape',mode==='split'?'Halve even shape':'Add sides'],[4,'Color',mode==='split'?'Separate composite color':'Mix compatible colors']]")
change("p.ready||mode!=='merge'?'disabled':''", "p.ready||!['merge','split'].includes(mode)?'disabled':''")
change("d.toolMode=d.toolMode===mode?'':mode;d.toolPicks=[];", "d.toolMode=d.toolMode===mode?'':mode;if(d.toolMode&&!['shape','color','shape+color','none'].includes(d.mergeScope))d.mergeScope='shape';d.toolPicks=[];")
change("Tap a recruit, then choose which attributes to split", "Choose Shape and/or Color, then tap one highlighted Normal recruit to split. Each costs 1g.")
change("d.toolMode==='split'?!!f87Split(p,b.dataset.zone,+b.dataset.i).length", "d.toolMode==='split'?f87Split(p,b.dataset.zone,+b.dataset.i).some(pair=>pair.scope===d.mergeScope)")
start=b.index('function f87SplitDialog(z,i){');end=b.index('\n',start)
b=b[:start]+'''function f87SplitDialog(z,i){const p=f86View().me,d=f91State(),u=f87List(p,z)?.[i],scope=d.mergeScope??'shape';if(!u||p.ready)return;if(u.lv!==1)return f86Note('Gold and Platinum cannot split in Pure.');if(![1,4,5].includes(f121Mask(scope)))return f86Note('Select Shape and/or Color first.');const opts=f87Split(p,z,i),k=opts.findIndex(pair=>pair.scope===scope);if(k<0)return f86Note('Split unavailable · check selected attributes, gold and free slot.');const pair=opts[k];d.toolPicks=[];if(f86Send({act:'colorsplit',z,i,k})){f78Sound({kind:'formation',size:3});f86Note('✦ '+f87Name(pair[0])+' + '+f87Name(pair[1])+' · SPLIT · '+pair.cost+'g ✦');}}'''+b[end:]
start=b.index('f86Inspect=function(z,i){f87OldInspect(z,i);');end=b.index('\n',start)
b=b[:start]+'''f86Inspect=function(z,i){f87OldInspect(z,i);if(!['party','shop'].includes(z))return;const p=f86View().me,u=f87List(p,z)?.[i],dialog=document.querySelector('.f86dialog');if(!u||!dialog||u.lv!==1||!f87Split(p,z,i).length)return;const btn=document.createElement('button');btn.textContent='Use Split tool';btn.disabled=p.ready;btn.onclick=()=>{dialog.closest('.f86overlay')?.remove();if(f91State().toolMode!=='split')f91Mode('split');else f86Note('Choose Shape and/or Color, then tap a highlighted recruit.');};dialog.append(btn);};'''+b[end:]
change('In Split mode, tap a secondary recruit to split into a random legal pair. Splitting divides numbers into near-equal halves and conserves corners. Circle counts as 1 side and Lens as 2; triangle through heptagon count as 3–7. Circle and Lens cannot split into two different legal shapes. A secondary triangle splits into circle + lens; a square into circle + triangle; all splits conserve sides. Normal primary colors cannot split. Split pieces must have different shapes. Pure White and pure Black cannot split.', 'In Split mode, choose Shape and/or Color using the shared buttons, then tap a highlighted Normal recruit once. Shape halves even corner counts; Color separates a composite color. Each selected attribute costs 1g. There is no split popup. Circle counts as one corner; Lens can split into two Circles. Unselected attributes remain unchanged.')
change('Only Normal recruits can split eligible shapes or colors.', 'Only Normal recruits can split eligible shapes or colors. Tap Split, select Shape and/or Color, then tap a highlighted recruit once; both attributes cost 2g together.')
p.write_text(a+marker+b+'</script>'+tail,encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='6d91371616bdde72ab97659ca5137b1054fb34f5bfdc9d61617273f01ecfd3f4'
print('ROOTED v2.06',hashlib.sha256(p.read_bytes()).hexdigest())
