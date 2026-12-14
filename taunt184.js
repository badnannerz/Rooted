// v1.84: Formation Lab taunt shield, independent of evolution.
function f184Shape(u){
 const svg=f77Shape(u);if(!f113Taunt(u))return svg;
 return svg.replace('<svg viewBox=', '<svg style="overflow:visible" viewBox=').replace(/<g fill="[^"]*" stroke="[^"]*" stroke-width="[^"]*">(.*?)<\/g>/, (g,shape)=>`<g fill="none" stroke="#9ca3af" stroke-width="${u.lv>1?7:5}" stroke-linejoin="round">${shape}</g>${g}`);
}
function f184TauntLabel(u){return f133Black(u)?'Innate taunt':u.tauntShield?'Taunt on':'Taunt off';}
function f184Toggle(side,j){
 f172Save();const b=f172Teams[side],u=b?.[j];if(!u)return false;
 if(!f133Black(u))u.tauntShield=!u.tauntShield;
 f172Invalidate();f173Loaded[side]=null;f172Side=side;f171LabBoard=b;
 f174Messages[side]=`Recruit ${j+1}: ${f184TauntLabel(u)}${f133Black(u)?' · inherent to this color.':'.'}`;
 f171LabRender();return true;
}
const f184Press={active:null,suppress:false};
const f184Target=e=>e.target.closest?.('#fg175-live button[data-fg177-tier]:not(:disabled)');
function f184Down(e){
 f184Press.suppress=false;f184Press.active=null;const b=f184Target(e);
 if(!b||e.button!==0||e.isPrimary===false)return;
 f184Press.active={button:b,id:e.pointerId,x:e.clientX,y:e.clientY,start:performance.now(),canceled:false};
}
function f184Move(e){const p=f184Press.active;if(p&&p.id===e.pointerId&&Math.hypot(e.clientX-p.x,e.clientY-p.y)>10)p.canceled=true;}
function f184Cancel(e){if(f184Press.active?.id===e.pointerId)f184Press.active=null;}
function f184Up(e){
 const p=f184Press.active;if(!p||p.id!==e.pointerId)return;f184Move(e);f184Press.active=null;
 if(p.canceled){f184Press.suppress=true;return;}
 if(f184Target(e)!==p.button||!p.button.isConnected||performance.now()-p.start<500)return;
 f184Press.suppress=true;e.preventDefault();f184Toggle(...p.button.dataset.fg177Tier.split(',').map(Number));
}
function f184Click(e){if(f184Press.suppress&&e.detail!==0){f184Press.suppress=false;e.preventDefault();e.stopImmediatePropagation();}}
function f184Key(e){const b=f184Target(e);if(b&&e.shiftKey&&(e.key==='Enter'||e.key===' ')){e.preventDefault();e.stopImmediatePropagation();if(!e.repeat)f184Toggle(...b.dataset.fg177Tier.split(',').map(Number));}}
for(const [type,handler] of [['pointerdown',f184Down],['pointermove',f184Move],['pointerup',f184Up],['pointercancel',f184Cancel],['click',f184Click],['keydown',f184Key]])document.addEventListener(type,handler,true);
document.addEventListener('contextmenu',e=>{if(f184Target(e))e.preventDefault();},true);
