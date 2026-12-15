// Replay-only visual cues. No battle simulation state or RNG is changed here.
function p241Visual(el,event,delay=160){
 if(!event||!el?.isConnected)return;const arena=el.querySelector('.f78arena')||el.querySelector('.p241replay-arena')||el;
 const rect=arena.getBoundingClientRect();if(!rect.width||!rect.height)return;const ns='http://www.w3.org/2000/svg';
 const point=id=>{const e=arena.querySelector(`[data-unit="${id}"]`);if(!e)return null;const r=e.getBoundingClientRect();return {x:r.left+r.width/2-rect.left,y:r.top+r.height/2-rect.top,r:Math.min(25,Math.max(10,r.width*.38))};};
 const svg=document.createElementNS(ns,'svg');svg.setAttribute('viewBox',`0 0 ${rect.width} ${rect.height}`);svg.setAttribute('class','p241-fx');svg.setAttribute('aria-hidden','true');svg.style.setProperty('--p241-time',Math.max(65,delay*.85)+'ms');
 const add=(tag,attrs)=>{const n=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(attrs))n.setAttribute(k,v);svg.append(n);return n;};
 const path=(d,c,w=2,extra={})=>add('path',{d,fill:'none',stroke:c,'stroke-width':w,'stroke-linecap':'round','stroke-linejoin':'round',...extra});
 const ring=(p,c,kind='circle')=>{if(!p)return;const {x,y,r}=p;if(kind==='shield')path(`M${x-r} ${y-r*.65} Q${x} ${y-r*1.35} ${x+r} ${y-r*.65} L${x+r*.8} ${y+r*.45} Q${x} ${y+r*1.45} ${x-r*.8} ${y+r*.45}Z`,c,2.6,{fill:c,'fill-opacity':.13});else if(kind==='square')add('rect',{x:x-r,y:y-r,width:2*r,height:2*r,rx:3,fill:c,'fill-opacity':.10,stroke:c,'stroke-width':2.5});else if(kind==='octagon'){const pts=Array.from({length:8},(_,i)=>{const a=(i+.5)*Math.PI/4;return `${x+Math.cos(a)*r*1.15},${y+Math.sin(a)*r*1.15}`}).join(' ');add('polygon',{points:pts,fill:c,'fill-opacity':.10,stroke:c,'stroke-width':3});}else if(kind==='star'){const pts=Array.from({length:10},(_,i)=>{const a=i*Math.PI/5-Math.PI/2,rad=r*(i%2?.7:1.3);return `${x+Math.cos(a)*rad},${y+Math.sin(a)*rad}`}).join(' ');add('polygon',{points:pts,fill:c,'fill-opacity':.10,stroke:c,'stroke-width':2.4});}else add('circle',{cx:x,cy:y,r,fill:'none',stroke:c,'stroke-width':2.4});};
 const line=(a,b,c,w=2,dash='')=>{if(a&&b)path(`M${a.x} ${a.y}L${b.x} ${b.y}`,c,w,dash?{'stroke-dasharray':dash}:{});};
 const bolt=(a,b)=>{if(!a||!b)return;const dx=b.x-a.x,dy=b.y-a.y,l=Math.hypot(dx,dy)||1,px=-dy/l,py=dx/l;let d=`M${a.x} ${a.y}`;for(let i=1;i<7;i++){const t=i/7,k=(i%2?1:-1)*Math.min(9,l*.11);d+=`L${a.x+dx*t+px*k} ${a.y+dy*t+py*k}`;}d+=`L${b.x} ${b.y}`;path(d,'#53c9ff',5);path(d,'#fff6a5',2);ring(b,'#fff6a5');};
 const from=point(event.from),to=point(event.to);
 for(const m of event.shapeFX||[]){const a=point(m.from)||from,b=point(m.to)||to;switch(m.kind){
 case 'rush':if(a&&b){const dx=b.x-a.x,dy=b.y-a.y,l=Math.hypot(dx,dy)||1;for(let k=-1;k<=1;k++)path(`M${a.x-dy/l*k*6} ${a.y+dx/l*k*6}L${b.x-dy/l*k*6} ${b.y+dx/l*k*6}`,'#ffad69',k?1.3:3,{'stroke-dasharray':'12 5'});}break;
 case 'moon':ring(b,'#83dbff','shield');break;
 case 'triangle':if(b){const r=b.r;path(`M${b.x-r} ${b.y+r*.55} L${b.x+r} ${b.y-r*.7} M${b.x-r*.55} ${b.y+r} L${b.x+r*.7} ${b.y-r}`,'#ff875b',3);if(a&&a!==b)line(a,b,'#ffbf80',1.4,'5 4');}break;
 case 'square':ring(b,'#83e2b2','square');break;
 case 'flurry':if(b){for(let k=-1;k<=1;k++)path(`M${b.x-b.r} ${b.y+k*7+7} l${b.r*1.8} -12`,'#ffcf77',2.6);}break;
 case 'vamp':if(a&&b){path(`M${b.x} ${b.y} Q${(a.x+b.x)/2+18} ${(a.y+b.y)/2-10} ${a.x} ${a.y}`,'#e84980',3,{'stroke-dasharray':'5 3'});ring(a,'#a9ef94');}break;
 case 'chain':bolt(a,b);break;
 case 'bastion':ring(b,'#72afe9','octagon');break;
 case 'ricochet':if(a&&b){line(a,b,'#da9cff',2.4,'7 3');const r=9;path(`M${b.x} ${b.y-r}l3 6 5 4 -8 -1 -6 5 2 -8Z`,'#efe0ff',1.7,{fill:'#bd8afa'});}break;
 case 'star':ring(b,'#fff2a0','star');break;
 }}
 if(!svg.childNodes.length)return;arena.classList.add('p241-fx-host');arena.append(svg);setTimeout(()=>svg.remove(),Math.max(100,delay));
}
const p241OldFX=f78BattleFX;f78BattleFX=function(el,event,delay){p241OldFX(el,event,delay);p241Visual(el,event,delay);};
