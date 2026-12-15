from pathlib import Path
import sys,subprocess,hashlib,zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v206' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build206.py'),str(out),str(archive)],check=True)
p=out/'index.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='6d91371616bdde72ab97659ca5137b1054fb34f5bfdc9d61617273f01ecfd3f4'
s=p.read_text(encoding='utf-8').replace('v2.06','v2.07').replace("F171_VERSION='2.06","F171_VERSION='2.07")
marker='<script type="text/plain" id="f190-pure-engine">'
a,b=s.split(marker,1); b,tail=b.split('</script>',1)
def change(old,new):
    global b
    assert b.count(old)==1,(old,b.count(old))
    b=b.replace(old,new,1)
def line(prefix,new):
    global b
    i=b.index(prefix);j=b.index('\n',i);b=b[:i]+new+b[j:]
line('function f87Split(p,z,i){',"""function f87Split(p,z,i){const l=f87List(p,z);if(!l||p.gold<1||!Number.isInteger(i)||l.length>=f87Limit(p,z))return [];const u=l[i];if(!u||u.lv!==1)return [];const c=F87_CORNERS[u.sh],mix=F87_COLORS.find(x=>x[2]===u.co);if(!mix||c%2||c<2)return [];const sh=F87_CORNERS.indexOf(c/2);if(sh<0)return [];const credit=f106Sell(u),base=f86Base(1,1,u.co),a=Math.max(0,u.a-base.a),h=Math.max(0,u.h-base.h);const pair=mix.slice(0,2).map((co,k)=>{const b=f86Base(1,1,co);return {sh,co,n:1,lv:1,tauntShield:!k&&!!u.tauntShield,a:b.a+(k?a-Math.floor(a/2):Math.floor(a/2)),h:b.h+(k?h-Math.floor(h/2):Math.floor(h/2)),saleCredit:k?credit-Math.floor(credit/2):Math.floor(credit/2)}});pair.cost=1;pair.scope='shape+color';return [pair]}""")
line('function f87SplitDialog(z,i){',"""function f87SplitDialog(z,i){const p=f86View().me,d=f91State(),u=f87List(p,z)?.[i];if(!u||p.ready)return;if(u.lv!==1)return f86Note('Gold and Platinum cannot split in Pure.');if(!F87_COLORS.some(x=>x[2]===u.co))return f86Note('Only composite colors can split.');if(F87_CORNERS[u.sh]%2)return f86Note('Splitting requires an even number of corners.');const pair=f87Split(p,z,i)[0];if(!pair)return f86Note('Split unavailable · requires 1g and a free slot.');d.toolPicks=[];if(f86Send({act:'colorsplit',z,i,k:0})){f78Sound({kind:'formation',size:3});f86Note('✦ '+f87Name(pair[0])+' + '+f87Name(pair[1])+' · SPLIT · 1g ✦');}}""")
change("if(![1,4].includes(bit)||!['merge','split'].includes(f77.toolMode))return;","if(![1,4].includes(bit)||f77.toolMode!=='merge')return;")
change("Split${mode==='split'?' · '+cost+'g':''}","Split · 1g")
change("${[[1,'Shape',mode==='split'?'Halve even shape':'Add sides'],[4,'Color',mode==='split'?'Separate composite color':'Mix compatible colors']].map", "${mode==='merge'?[[1,'Shape','Add sides'],[4,'Color','Mix compatible colors']].map")
change("${p.ready||!['merge','split'].includes(mode)?'disabled':''}>${label} · 1g</button>`).join('')}","${p.ready?'disabled':''}>${label} · 1g</button>`).join(''):''}")
change("f87Split(p,b.dataset.zone,+b.dataset.i).some(pair=>pair.scope===d.mergeScope)","!!f87Split(p,b.dataset.zone,+b.dataset.i).length")
change('Choose Shape and/or Color, then tap one highlighted Normal recruit to split. Each costs 1g.','Tap a highlighted Normal composite recruit to split its corners and color for 1g.')
change('Choose Shape and/or Color, then tap a highlighted recruit.','Tap a highlighted Normal composite recruit to split for 1g.')
change('In Split mode, choose Shape and/or Color using the shared buttons, then tap a highlighted Normal recruit once. Shape halves even corner counts; Color separates a composite color. Each selected attribute costs 1g. There is no split popup. Circle counts as one corner; Lens can split into two Circles. Unselected attributes remain unchanged.','In Split mode, tap a highlighted Normal composite recruit once for 1g. Even corners divide equally and color separates into its two recipe ingredients. Primary colors, White, Black, Brown and Rainbow cannot split. No attribute selectors or popup.')
change('Only Normal recruits can split eligible shapes or colors. Tap Split, select Shape and/or Color, then tap a highlighted recruit once; both attributes cost 2g together.','Only Normal Green, Purple, Orange, Umbral, Spectral and Astral recruits with even corners can split. Tap Split and a highlighted recruit once for 1g; both shape and color divide automatically. Primary colors, White, Black, Brown and Rainbow cannot split.')
change('Selective splitting: even number halves population; even shape halves corners; only Green, Purple, Orange, Umbral, Spectral and Astral split color. Rainbow only splits shape and remains blank. Unselected attributes are copied; earned growth, resale credit and shields are divided, never duplicated. Each attribute costs 1g and needs room.','Splitting costs 1g and requires a free slot, Normal tier, even corners and a composite color (Green, Purple, Orange, Umbral, Spectral or Astral). Both corners and color ingredients divide. Resale credit and shields are shared, never duplicated. Rainbow and base colors cannot split.')
change('Split a legal shape into two distinct random non-Rainbow colors, each number 1 (1g).','Rainbow cannot split in Pure.')
change('Rainbow is a rare Tier 4+ blank wildcard; eligible shapes can split into two random colors, each number 1.','Rainbow is a rare Tier 4+ blank wildcard and cannot split.')
change('Split selected shape/number only when even; color only for a mixed color. Unselected attributes copy to both pieces, but sale credit and earned growth are shared. Rainbow merges by shape only and remains blank; a legal special Rainbow split produces two random distinct colors of number 1. Black, White and Brown have no color split.','Split costs 1g and divides both even corners and a composite color into its ingredients. Only Normal composites can split; primary colors, Black, White, Brown and Rainbow cannot. Resale credit is shared. Rainbow merges by shape only and remains blank.')
change('merge/split 1g per selected trait','merge 1g per selected trait / split 1g flat')
change('Merge or split selected traits','Merge selected traits or split a composite recruit')
change('Two same-tier recruits; select actual traits and preview a legal merge or split using game functions.','Two same-tier recruits; select traits to preview a merge, or preview an automatic 1g composite split using game functions.')
p.write_text(a+marker+b+'</script>'+tail,encoding='utf-8')
print('ROOTED v2.07',hashlib.sha256(p.read_bytes()).hexdigest())
