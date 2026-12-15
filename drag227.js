// Pointer-based drafting works across conveyor redraws; the host revalidates all unit IDs.
function dragAction(g,p,a,auto){
 const zones={board:p.board,belt:p.belt,tray:p.tray??(p.tray=[])};
 if(!['board','belt','tray'].includes(a.from)||!['board','belt','tray'].includes(a.to)||!Number.isSafeInteger(a.id)||!Number.isSafeInteger(a.target)||!Number.isInteger(a.slot)||a.slot<0||!['move','merge'].includes(a.mode)||!['shape','color','both'].includes(a.scope))return false;
 const src=zones[a.from],dst=zones[a.to],i=src.findIndex(u=>u?.id===a.id),lim=a.to==='board'?g.n+4:a.to==='tray'?3:dst.length;
 if(i<0||a.slot>=lim||a.id===a.target)return false;
 const j=a.target?dst.findIndex(u=>u?.id===a.target):a.slot;
 if(j<0||j>=lim||(!a.target&&dst[j])||(!a.target&&a.to==='belt'&&a.step!==g.step))return false;
 const u=src[i],v=dst[j],remove=(arr,k,zone)=>zone==='belt'?arr[k]=null:arr.splice(k,1),put=(arr,k,x,zone)=>zone==='belt'?arr[k]=x:arr.splice(Math.min(k,arr.length),0,x);
 if(a.mode==='merge'&&v&&a.from!=='tray'&&a.to!=='tray'){
  const merged=mergeRecipe(v,u,a.scope);if(!merged)return false;delete merged.breakGroup;dst[j]=merged;remove(src,i,a.from);
 }else if(src===dst){
  if(a.from==='belt'){src[i]=v||null;src[j]=u;}
  else{src.splice(i,1);src.splice(Math.min(j,src.length),0,u);}
 }else if(a.to==='belt'||a.to==='tray'||dst.length>=lim){
  if(v){src[i]=v;dst[j]=u;}else{if(a.to!=='belt'&&dst.length>=lim)return false;remove(src,i,a.from);put(dst,j,u,a.to);}
 }else{remove(src,i,a.from);put(dst,j,u,a.to);}
 if(auto&&a.to!=='tray'&&a.from!=='tray')fuse(g,p);return true;
}
let drag227=null, suppress227=0;
function dragContext227(){if(!game||screen!==NAME||!['warmup','draft'].includes(game.phase))return null;const g=practiceGame(),p=g.players[localIndex];return p.alive&&!p.locked&&!(game.phase==='warmup'&&game.warmReady[localIndex])&&now()<g.end?{g,p}:null;}
function clearDrag227(){if(drag227?.ghost)drag227.ghost.remove();drag227=null;document.querySelectorAll('.s227-drop').forEach(e=>e.classList.remove('s227-drop'));}
function dragTarget227(x,y){const e=document.elementFromPoint(x,y);return e?.closest('#s220-content .s220-tile[data-zone]')||null;}
function markDrag227(x,y){const d=drag227;if(!d?.ghost)return;d.ghost.style.left=x+'px';d.ghost.style.top=y+'px';document.querySelectorAll('.s227-drop').forEach(e=>e.classList.remove('s227-drop'));const t=dragTarget227(x,y);if(t)t.classList.add('s227-drop');}
document.addEventListener('pointerdown',e=>{if(!e.isPrimary||e.button!==0)return;clearDrag227();suppress227=0;const t=e.target.closest('#s220-content .s220-tile[data-id]'),c=dragContext227();if(!t||!c)return;drag227={pid:e.pointerId,id:+t.dataset.id,from:t.dataset.zone,x:e.clientX,y:e.clientY,tier:game.tier,phase:game.phase,svg:t.innerHTML,size:Math.min(76,Math.max(38,t.getBoundingClientRect().width*.8))};},true);
document.addEventListener('pointermove',e=>{const d=drag227;if(!d||d.pid!==e.pointerId)return;if(!d.ghost){if(Math.hypot(e.clientX-d.x,e.clientY-d.y)<7)return;const ghost=document.createElement('div');ghost.className='s227-ghost';ghost.style.width=ghost.style.height=d.size+'px';ghost.innerHTML=d.svg;document.body.append(ghost);d.ghost=ghost;}e.preventDefault();markDrag227(e.clientX,e.clientY);},{capture:true,passive:false});
document.addEventListener('pointerup',e=>{const d=drag227;if(!d||d.pid!==e.pointerId)return;if(!d.ghost){clearDrag227();return;}const t=dragTarget227(e.clientX,e.clientY),c=dragContext227();clearDrag227();suppress227=performance.now()+500;e.preventDefault();if(!t||!c||game.tier!==d.tier||game.phase!==d.phase)return;const {g,p}=c;const a={type:'drag',from:d.from,to:t.dataset.zone,id:d.id,target:+t.dataset.id||0,slot:+t.dataset.i,step:g.step,mode:tool==='merge'?'merge':'move',scope};selected=null;const ok=submit(g,p,a,g.fusion);draw();if(!ok&&!guest())toast('Invalid drop / full');},{capture:true,passive:false});
document.addEventListener('pointercancel',clearDrag227,true);window.addEventListener('blur',clearDrag227);document.addEventListener('click',e=>{if(performance.now()<suppress227&&e.target.closest('#s220-content')){e.preventDefault();e.stopImmediatePropagation();suppress227=0;}},true);
