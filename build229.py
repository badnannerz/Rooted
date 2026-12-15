"""Speed Formations: compact, free non-destructive army order tools."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v228' not in sys.argv: subprocess.run([sys.executable,str(root/'build228.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='844707b46b77a11a76d9bddf3eab86ce71364a0bd2c6e7574cf5f2455ff2b1de'
s=s.replace('v2.28','v2.29').replace("F171_VERSION='2.28","F171_VERSION='2.29")
a=s.index('/* Speed Formations: separate');b=s.index('</script>',a);j=s[a:b]
def rep(old,new):
 global j
 assert j.count(old)==1,(old,j.count(old));j=j.replace(old,new)
rep("switch(a.type){case 'drag':", "switch(a.type){case 'optimize':case 'reverse':return order229(g,p,a.type);case 'drag':")
rep("['drag','take','discard','move','split','merge','stationIn','stationOut','stationFuse','stationBreak','fuse'].includes(a.type)","['optimize','reverse','drag','take','discard','move','split','merge','stationIn','stationOut','stationFuse','stationBreak','fuse'].includes(a.type)")
rep('<div class="s224-caption"><b>Army</b><strong title="Army power">⚔ ${Math.round(score)}</strong></div>', '''<div class="s224-caption s229-army-caption"><b>Army</b><div class="s229-order"><button data-order="optimize" title="Maximize deployed formation power without fusion" ${locked||board.length<2?'disabled':''}>Optimize</button><button data-order="reverse" title="Reverse deployed army order" ${locked||board.length<2?'disabled':''}>Reverse</button></div><strong title="Army power">⚔ ${Math.round(score)}</strong></div>''')
rep("if(locked)return;if(el.dataset.station)","if(locked)return;if(el.dataset.order){selected=null;submit(g,p,{type:el.dataset.order},false);draw();return}if(el.dataset.station)")
rep('window.speed220={', '''// Only deployed units are reordered. Never trigger automatic fusion, touch reserves or consume recruits.
function order229(g,p,kind){const a=p.board.slice(0,g.n);if(a.length<2)return false;let best=a.slice();
 if(kind==='reverse')best.reverse();else if(kind==='optimize'){let high=power(a,g.n);const used=Array(a.length).fill(false),order=[];
  function visit(){if(order.length===a.length){const value=power(order,g.n);if(value>high){high=value;best=order.slice()}return;}
   const seen=new Set();for(let i=0;i<a.length;i++){if(used[i])continue;const u=a[i],k=[u.sh,u.co,u.lv,u.n,!!u.tauntShield].join(':');if(seen.has(k))continue;seen.add(k);used[i]=true;order.push(u);visit();order.pop();used[i]=false;}}
  visit();
 }else return false;
 if(best.every((u,i)=>u===a[i]))return false;p.board.splice(0,a.length,...best);return true;
}
window.speed220={''')
s=s[:a]+j+s[b:]
s=s.replace('</html>','''<style>
.s229-army-caption{gap:5px;min-height:24px}.s229-order{display:flex;gap:4px;margin-left:auto;align-items:center}.s220 .s229-order button{min-height:24px;font-size:11px;padding:2px 7px!important;margin:0;border:1px solid #9b8862;border-radius:5px;background:#3a3024;color:#f9e9bf;line-height:1.1}.s220 .s229-order button:disabled{opacity:.4}.s229-army-caption>strong{white-space:nowrap}.s229-army-caption>b{white-space:nowrap}
@media(orientation:landscape) and (max-height:520px){.s229-army-caption{min-height:20px}.s220 .s229-order button{min-height:20px;font-size:10px;padding:1px 5px!important}}
</style>\n</html>''')
actual=hashlib.sha256(s.encode()).hexdigest();expected='14cc8abffea65a40aa61f4a91626f640c1b866b837d1e6a522096be12055e377'
if actual!=expected: raise RuntimeError('v2.29 hash mismatch')
p.write_text(s,encoding='utf-8');print('ROOTED v2.29',actual)
