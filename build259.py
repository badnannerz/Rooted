from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build258.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='6a76ddfb90f87fd224c7348772b81da71d0d9bbb76dafdada0c5ced6ba0ddea3'
a=s.index('<script type="text/plain" id="f190-pure-engine">');b=s.index('</script>',a);prefix,suffix=s[:a],s[b:];s=s[a:b]
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(o,s.count(o),count)
    s=s.replace(o,n)
rep("function f111MergeCost(scope='shape'){const mask=f121Mask(scope);return mask>0?Number(!!(mask&1))+Number(!!(mask&2))+Number(!!(mask&4)):Infinity}","function f111MergeCost(scope='shape',a,b){const mask=f121Mask(scope);return mask>0?((mask&1)?(a&&b&&a.co!==b.co?2:1):0)+Number(!!(mask&2))+Number(!!(mask&4)):Infinity}\nfunction p259AdjustCost(delta){return delta===1?2:delta===-1?1:Infinity;}")
rep('cost=f111MergeCost(scope);if(!l','cost=f111MergeCost(scope,l?.[i],l?.[j]);if(!l')
rep('p.gold-=f111MergeCost(m.scope);u.id=++g.uid;p.shop','p.gold-=f111MergeCost(m.scope,p.shop[i],p.shop[j]);u.id=++g.uid;p.shop')
rep("m.act==='colormix'?f111MergeCost(m.scope):pick.cost","m.act==='colormix'?f111MergeCost(m.scope,l[m.i],l[m.j]):pick.cost")
rep('p.gold-=f111MergeCost(m.scope);u.id=++g.uid;p.board','p.gold-=f111MergeCost(m.scope,p.board[m.i],p.board[m.j]);u.id=++g.uid;p.board')
rep("p.ready||p.gold<1||!['party','shop'].includes(z)","p.ready||p.gold<p259AdjustCost(delta)||!['party','shop'].includes(z)")
rep('p.gold--;f87List(p,m.z)[m.i]=u','p.gold-=p259AdjustCost(m.delta);f87List(p,m.z)[m.i]=u')
rep("cost=mask?f111MergeCost(d.mergeScope):0;return", "cost=mask?f111MergeCost(d.mergeScope):0,price=(mask&1)?cost+'–'+(cost+1):String(cost);return")
rep("mode==='merge'?' · '+cost+'g':''","mode==='merge'?' · '+price+'g':''")
rep('title="Add one corner · 1 gold" aria-pressed="${mode===\'add\'}" ${p.ready||p.gold<1?\'disabled\':\'\'}>Add · 1g','title="Add one corner · 2 gold" aria-pressed="${mode===\'add\'}" ${p.ready||p.gold<2?\'disabled\':\'\'}>Add · 2g')
rep('title="${tip} · 1g" aria-pressed="${!!(mask&bit)}" ${p.ready?\'disabled\':\'\'}>${label} · 1g','title="${tip} · ${bit===1?\'1g same color / 2g different colors\':\'1g\'}" aria-pressed="${!!(mask&bit)}" ${p.ready?\'disabled\':\'\'}>${label} · ${bit===1?\'1–2g\':\'1g\'}')
rep('Choose Shape and/or Color. Each costs 1g; then select two recruits.','Choose Shape (1g same color, 2g different colors) and/or Color (+1g); then select two recruits.')
rep("trim:'Tap a highlighted recruit to trim one corner.',add:'Tap a highlighted recruit to add one corner.'","trim:'Tap a highlighted recruit to trim one corner for 1g.',add:'Tap a highlighted recruit to add one corner for 2g.'")
rep("const u=f121Merge(p,z,i,j,'add',scope);if(!u)return f86Note", "const cost=f111MergeCost(scope,f91Unit(z,i),f91Unit(z,j)),u=f121Merge(p,z,i,j,'add',scope);if(!u)return f86Note")
rep("' · MERGED · '+f111MergeCost(scope)+'g ✦'","' · MERGED · '+cost+'g ✦'")
rep('f111MergeCost(scope)+3?6:0)-2*(f111MergeCost(scope)-1)','f111MergeCost(scope,b[i],b[j])+3?6:0)-2*(f111MergeCost(scope,b[i],b[j])-1)')
rep('f111MergeCost(o.scope)','f111MergeCost(o.scope,p.shop[o.i],p.shop[o.j])',3)
rep('gain=score(after)-base;if(after.length','gain=score(after)-base-2*(p259AdjustCost(delta)-1);if(after.length')
rep('${f111MergeCost(scope)}g</div>${f171Art([u])}','${f111MergeCost(scope,a,v)}g</div>${f171Art([u])}')
rep('Merge Shape, Number and Color independently for 1 gold each when the recipe is legal.','Merge Shape for 1g with matching colors or 2g with different colors; Color adds 1g when legal.')
rep('Each chosen attribute costs 1g. Merge consumes','Shape costs 1g for matching colors or 2g for different colors; Color costs 1g. Merge consumes')
rep('merge 1g per selected trait / split 1g flat · shield 2g','shape merge 1g same color / 2g different colors · color merge 1g · trim 1g / add 2g · split 1g · shield 1g')
rep('Merge shape and color for 1g each.','Shape merge costs 1g with matching colors or 2g with different colors. Color merge costs 1g; combined operations add both costs. Trim costs 1g and Add costs 2g.')
rep('Shape, Number and Color are separate 1g toggles.','Shape costs 1g with matching colors or 2g with different colors; Color and Number cost 1g each where available.')
s=prefix+s+suffix
rep('cost=f102Cost(b)+f111MergeCost(scope);','cost=f102Cost(b)+f111MergeCost(scope,a,b);')
rep('q.gold--;q.board[i]=u;emit({act:\'adjustshape\'','q.gold-=p259AdjustCost(delta);q.board[i]=u;emit({act:\'adjustshape\'')
rep("q.gold-=f111MergeCost(scope);q.board[i]","q.gold-=f111MergeCost(scope,b[i],b[j]);q.board[i]")
rep('p.gold<f111MergeCost(scope)+f102Cost(u))continue;const q=copy(p);q.gold-=f111MergeCost(scope);','p.gold<f111MergeCost(scope,shop[i],shop[j])+f102Cost(u))continue;const q=copy(p);q.gold-=f111MergeCost(scope,shop[i],shop[j]);')
s=s.replace('v2.58','v2.59').replace("F171_VERSION='2.58","F171_VERSION='2.59")
actual=hashlib.sha256(s.encode()).hexdigest()
# Speed: one deterministic merge operation, independent of selected split scope.
a=s.index('/* Speed Formations: separate, numberless real-time tournament cabinet. */');b=s.index('</script>',a);prefix,suffix=s[:a],s[b:];s=s[a:b]
start=s.index('function mergeRecipe(');end=s.index('function evolutionCompatible',start)
s=s[:start]+'''function p259SpeedColor(a,b){
 if(a===b)return Number.isInteger(a)&&a>=0&&a<=12?a:null;
 const primary=[0,1,3],secondary=[2,4,5],hybrids={9:[7,8],11:[6,8],12:[6,7]};
 if(hybrids[a]?.includes(b))return a;if(hybrids[b]?.includes(a))return b;
 if(primary.includes(a)&&primary.includes(b))return F87_COLORS.find(([x,y])=>a===x&&b===y||a===y&&b===x)?.[2]??null;
 if(primary.includes(a)&&secondary.includes(b)||primary.includes(b)&&secondary.includes(a))return 8;
 return null;
}
function mergeRecipe(a,b){if(!a||!b||a.id===b.id||a.lv!==b.lv||![1,2,3].includes(a.lv))return null;
 const c=corner(a)+corner(b),co=p259SpeedColor(a.co,b.co);if(co===null||!Number.isInteger(c)||c<2||c>10)return null;
 return {...a,sh:sh(c),co,n:1,...f86Base(1,a.lv,co),tauntShield:p251MergeTaunt([a,b])};}
'''+s[end:]
rep("for(const x of b){for(const mode of ['shape','color','both']){const v=mergeRecipe(x,u,mode);if(v)add({type:'merge',id:x.id,other:u.id,scope:mode},(corner(v)-corner(x))*6+(v.co!==x.co?12:0)+(x.lv-1)*10)}}}","for(const x of b){const v=mergeRecipe(x,u);if(v)add({type:'merge',id:x.id,other:u.id},(corner(v)-corner(x))*6+(v.co!==x.co?12:0)+(x.lv-1)*10)}}")
rep("for(const mode of ['shape','color','both']){const v=mergeRecipe(x,y,mode);if(v)add({type:'merge',id:x.id,other:y.id,scope:mode},(corner(v)-corner(x))*5+(v.co!==x.co?9:0)+(i>=g.n&&j>=g.n?5:-10));}}", "const v=mergeRecipe(x,y);if(v)add({type:'merge',id:x.id,other:y.id},(corner(v)-corner(x))*5+(v.co!==x.co?9:0)+(i>=g.n&&j>=g.n?5:-10));}")
rep('<div class="s220-controls">${[\'shape\',\'color\',\'both\'].map(v=>`<button data-scope="${v}" aria-pressed="${scope===v}">${v[0].toUpperCase()+v.slice(1)}</button>`).join(\'\')}</div>', '''${tool==='split'?`<div class="s220-controls">${['shape','color','both'].map(v=>`<button data-scope="${v}" aria-pressed="${scope===v}">${v[0].toUpperCase()+v.slice(1)}</button>`).join('')}</div>`:tool==='merge'?'<div class="s224-caption">Merge: same color, hybrid + parent, primaries, or primary + secondary. Corners add automatically (max 10).</div>':''}''')
rep('Free crafting. One elimination each tier.', 'Free crafting. Merge combines corners and colors automatically: same color, hybrid + parent, primary + primary, or primary + secondary (Brown). Maximum 10 corners; same evolution required. One elimination each tier.')
rep("if(!ok&&!guest())toast('Invalid drop / full');", "if(!ok&&!guest())toast(a.mode==='merge'?'Incompatible colors, evolution or corner limit':'Invalid drop / full');")
s=prefix+s+suffix
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='1fe9d160e2f2c4df0432e7ddc27ed98061d6294e64eb2f759636f2884f37f85e',actual
print('ROOTED v2.59 final',actual)
p.write_text(s,encoding='utf-8')
