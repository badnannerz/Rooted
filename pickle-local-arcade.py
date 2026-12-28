from pathlib import Path
from hashlib import sha256
import argparse,json,zipfile
a=argparse.ArgumentParser();a.add_argument('out',type=Path);a.add_argument('--archive',type=Path);args=a.parse_args()
p=args.out/'index.html'
b=p.read_bytes();assert sha256(b).hexdigest()=='1af0499e46bc9c67d74dcaca272646b9fec0b6ae6071157d0abdb1d5388bad12'
s=b.decode()
def one(a,b):
 global s
 assert s.count(a)==1,(a[:90],s.count(a))
 s=s.replace(a,b,1)
one("function pickleLayout55(c){const w=c.width,h=c.height,", "function pickleLocalRotate55(c,d){return d.mode==='local'&&c.width>c.height}\nfunction pickleLayout55(c,d){const rot=d&&pickleLocalRotate55(c,d),w=rot?c.height:c.width,h=rot?c.width:c.height,")
one("const w=Math.max(1,Math.round(rect.width*scale)),h=Math.max(1,Math.round(rect.height*scale));if(c.width!==w||c.height!==h){c.width=w;c.height=h}const ctx=c.getContext('2d'),g=d.g,L=pickleLayout55(c);ctx.imageSmoothingEnabled=false;", "const pw=Math.max(1,Math.round(rect.width*scale)),ph=Math.max(1,Math.round(rect.height*scale));if(c.width!==pw||c.height!==ph){c.width=pw;c.height=ph}const rot=pickleLocalRotate55(c,d),w=rot?ph:pw,h=rot?pw:ph,ctx=c.getContext('2d'),g=d.g,L=pickleLayout55(c,d);ctx.setTransform(rot?0:1,rot?1:0,rot?-1:0,rot?0:1,rot?pw:0,0);ctx.imageSmoothingEnabled=false;")
one("const b=g.b,own=g.p[d.side];let [mx,my]=pos(own.tx,own.ty);if(Math.hypot(own.tx-own.x,own.ty-own.y)>.015){r(mx-5,my,11,1,'#f0e3a0');r(mx,my-5,1,11,'#f0e3a0')}", "const b=g.b;for(const side of d.mode==='local'?[0,1]:[d.side]){const own=g.p[side],[mx,my]=pos(own.tx,own.ty),color=side===d.side?'#f0e3a0':'#f69a72';if(Math.hypot(own.tx-own.x,own.ty-own.y)>.015){r(mx-5,my,11,1,color);r(mx,my-5,1,11,color)}}")
one("ctx.fillText(g.phase==='serve'?(g.server===d.side?'YOUR SERVE · SWIPE':'OPPONENT SERVING'):g.msg,w/2,L.y+L.h+18);ctx.textAlign='left';}", "if(d.mode==='local'){const msg=g.phase==='serve'?'P'+(g.server+1)+' SERVE · SWIPE':g.msg;ctx.fillText('P1 · '+g.score[0]+' — '+msg,w/2,L.y+L.h+17);ctx.save();ctx.translate(w/2,L.y-13);ctx.rotate(Math.PI);ctx.fillText('P2 · '+g.score[1]+' — '+msg,0,0);ctx.restore()}else ctx.fillText(g.phase==='serve'?(g.server===d.side?'YOUR SERVE · SWIPE':'OPPONENT SERVING'):g.msg,w/2,L.y+L.h+18);ctx.textAlign='left';ctx.setTransform(1,0,0,1,0,0);}")
one('<button id="pickleSolo55" class="primary">PRESS TO PLAY · CPU</button><button id="pickleFriend55">','<button id="pickleSolo55" class="primary">PRESS TO PLAY · CPU</button><button id="pickleLocal55">SAME DEVICE · 2 PLAYERS</button><p class="pickleLocalHelp55">Sit at opposite ends. Each player taps and swipes on their own half; rotate the device for side-by-side play.</p><button id="pickleFriend55">')
one("click('pickleSolo55',()=>pickleStart55('cpu',pickleChoice56()));click('pickleFriend55'", "click('pickleSolo55',()=>pickleStart55('cpu',pickleChoice56()));click('pickleLocal55',()=>pickleStart55('local',pickleChoice56()));click('pickleFriend55'")
one("function pickleStart55(mode,cc=pickleChoice56()){",'''// Unified face-to-face input: a pointer is owned by the half where it starts.
// Landscape rotates the vertical court, then maps screen coordinates back.
function pickleLocalPoint55(c,d,e){
 const r=c.getBoundingClientRect(),rx=e.clientX-r.left,ry=e.clientY-r.top,rot=pickleLocalRotate55(c,d);
 return {x:rot?ry:rx,y:rot?r.width-rx:ry,w:rot?r.height:r.width,h:rot?r.width:r.height};
}
function pickleLocalBind55(c,d){
 const touches=new Map(),owners=[null,null];
 const clear=id=>{const t=touches.get(id);if(t){owners[t.side]=null;touches.delete(id)}};
 const point=e=>pickleLocalPoint55(c,d,e),push=(t,e)=>{const p=point(e);t.pts.push([t.side?p.w-p.x:p.x,t.side?p.h-p.y:p.y]);if(t.pts.length>600)t.pts.splice(1,1)};
 c.onpointerdown=e=>{
  if(d.g.phase==='over'||touches.has(e.pointerId))return;
  const p=point(e),side=p.y>=p.h/2?0:1;
  if(owners[side]!==null)return;
  e.preventDefault();const t={side,pts:[],w:p.w,h:p.h};owners[side]=e.pointerId;touches.set(e.pointerId,t);push(t,e);c.setPointerCapture(e.pointerId);
 };
 c.onpointermove=e=>{const t=touches.get(e.pointerId);if(!t)return;e.preventDefault();const p=point(e);if(p.w!==t.w||p.h!==t.h){clear(e.pointerId);return}for(const v of e.getCoalescedEvents?.()||[e])push(t,v)};
 c.onpointerup=e=>{
  const t=touches.get(e.pointerId);if(!t)return;e.preventDefault();
  const p=point(e);if(p.w!==t.w||p.h!==t.h){clear(e.pointerId);return}
  push(t,e);clear(e.pointerId);const unit=Math.min(p.w,p.h),shot=pickleGesture55(t.pts,unit);
  if(shot.path<Math.max(10,unit*.035)){
   const L=pickleLayout55(c,d),x=(p.x*(pickleLocalRotate55(c,d)?c.height:c.width)/p.w-L.x)/L.w,y=(p.y*(pickleLocalRotate55(c,d)?c.width:c.height)/p.h-L.y)/L.h;
   if(x>=0&&x<=1&&y>=0&&y<=1&&(t.side===0?y>=.5:y<.5))pickleInput55('move',{x,y},t.side);
  }else pickleInput55('shot',shot,t.side);
 };
 c.onpointercancel=c.onlostpointercapture=e=>clear(e.pointerId);
}
function pickleSideName55(d,i){return d.mode==='local'?'P'+(i+1):ktArcadeSideName(i,i===d.side?'YOU':d.mode==='cpu'?'CPU':'FRIEND')}
function pickleLocalModes55(){pickleStop55(false);pickleTitle55()}
// Some mobile browsers suppress synthetic click after a multi-touch sequence.
// A normal touch release on these mode buttons must still work.
function pickleLocalButton55(id,fn){const b=$(id);let down=null,handled=false;b.onpointerdown=e=>{if(e.pointerType==='touch')down=e.pointerId};b.onpointercancel=()=>{down=null};b.onpointerup=e=>{if(e.pointerType==='touch'&&e.pointerId===down){down=null;handled=true;e.preventDefault();fn()}};b.onclick=()=>{if(!handled)fn()}}
function pickleStart55(mode,cc=pickleChoice56(),firstServer=0){''')
one("done:false};picklePanel55(\u0060<div class=\"pickle55-field\"><canvas id=\"pickleCanvas55\" aria-label=\"Pickleball court. Tap to move, swipe to hit.\"></canvas><div class=\"pickle55-hud\"><b id=\"pickleScore55\">${esc(ktArcadeSideName(d.side,'YOU'))} 0 : 0 ${esc(ktArcadeSideName(1-d.side,mode==='cpu'?'CPU':'FRIEND'))}</b><small id=\"pickleInfo55\">RALLY 0</small></div><div id=\"pickleEnd55\" hidden></div><small class=\"pickle55-help\">TAP TO MOVE · SWIPE TO HIT</small></div>\u0060,true);const c=$('pickleCanvas55');let pid=null,pts=[];", "done:false,firstServer:mode==='local'&&firstServer===1?1:0};if(mode==='local')d.g.server=d.firstServer;picklePanel55(\u0060<div class=\"pickle55-field ${mode==='local'?'pickle55-local':''}\"><canvas id=\"pickleCanvas55\" aria-label=\"${mode==='local'?'Two-player Pickleball court. Each player taps or swipes their own half.':'Pickleball court. Tap to move, swipe to hit.'}\"></canvas><div class=\"pickle55-hud\"><b id=\"pickleScore55\">${esc(pickleSideName55(d,d.side))} 0 : 0 ${esc(pickleSideName55(d,1-d.side))}</b><small id=\"pickleInfo55\">RALLY 0</small></div><div id=\"pickleEnd55\" hidden></div>${mode==='local'?'<button id=\"pickleLocalExit55\" class=\"pickle55-local-exit\">Modes</button>':''}<small class=\"pickle55-help\">${mode==='local'?'P1 vs P2 · TAP TO MOVE · SWIPE TO HIT':'TAP TO MOVE · SWIPE TO HIT'}</small></div>\u0060,true);const c=$('pickleCanvas55');if(mode==='local'){picklePaint55(c,d);pickleLocalBind55(c,d);pickleLocalButton55('pickleLocalExit55',pickleLocalModes55)}else{let pid=null,pts=[];")
one("c.onpointercancel=c.onlostpointercapture=()=>{pid=null;pts=[]};if(mode==='online')rb57Init", "c.onpointercancel=c.onlostpointercapture=()=>{pid=null;pts=[]}}if(mode==='online')rb57Init")
one("function pickleInput55(kind,m){const d=pickle55;", "function pickleInput55(kind,m,side){const d=pickle55;")
one("if(kind==='move')pickleMove55(d.g,d.side,m.x,m.y);else if(kind==='shot')pickleShot55(d.g,d.side,m)", "const i=d.mode==='local'&&(side===0||side===1)?side:d.side;if(kind==='move')pickleMove55(d.g,i,m.x,m.y);else if(kind==='shot')pickleShot55(d.g,i,m)")
one("}else{pickleCPU55(d,dt);pickleStep55(d.g,dt);", "}else{if(d.mode==='cpu')pickleCPU55(d,dt);pickleStep55(d.g,dt);")
one("${ktArcadeSideName(d.side,'YOU')} ${g.score[d.side]} : ${g.score[1-d.side]} ${ktArcadeSideName(1-d.side,d.mode==='cpu'?'CPU':'FRIEND')}", "${pickleSideName55(d,d.side)} ${g.score[d.side]} : ${g.score[1-d.side]} ${pickleSideName55(d,1-d.side)}")
one("Math.max(d.mode==='online'?(d.rb57?.confirmedState?.best||0):g.best,pickleScore64(g.cc).best)", "(d.mode==='local'?g.best:Math.max(d.mode==='online'?(d.rb57?.confirmedState?.best||0):g.best,pickleScore64(g.cc).best))")
one("d.done=true;const result=d.mode==='online'?d.rb57.confirmedState:g,r=pickleScore64(result.cc);","d.done=true;if(d.mode==='local'){const e=$('pickleEnd55');e.hidden=false;e.innerHTML=\u0060<h2>PLAYER ${g.winner+1} WINS!</h2><p>${g.score[0]} – ${g.score[1]} · Best rally ${g.best}</p><button id=\"pickleAgain55\">Rematch</button><button id=\"pickleModes55\">Choose mode</button>\u0060;pickleLocalButton55('pickleAgain55',()=>pickleStart55('local',g.cc,1-d.firstServer));pickleLocalButton55('pickleModes55',pickleLocalModes55)}else{const result=d.mode==='online'?d.rb57.confirmedState:g,r=pickleScore64(result.cc);")
one("if(d.mode==='online')replayMount75(d,'pickle',e,'pickleAgain55')}if(replayTick75", "if(d.mode==='online')replayMount75(d,'pickle',e,'pickleAgain55')}}if(replayTick75")
one("if(pickle55){const r=pickleScore64(pickle55.g.cc);", "if(pickle55&&pickle55.mode!=='local'){const r=pickleScore64(pickle55.g.cc);")
one("#pickleEnd55 button{width:auto;min-width:140px}", "#pickleEnd55 button{width:auto;min-width:140px}.pickleLocalHelp55{font-size:12px;color:#c6d6d4}.pickle55-local-exit{position:absolute;right:max(8px,env(safe-area-inset-right));bottom:max(22px,env(safe-area-inset-bottom));padding:6px 10px!important;min-height:34px;width:auto!important;z-index:4;background:#132a36ed;border-color:#b8c6ba66;font-size:12px}.pickle55-local .pickle55-hud{font-size:13px}.pickle55-local .pickle55-help{font-size:9px}.pickle55-local #pickleEnd55{z-index:6}")
# Build marker independent of original release version.
one('<meta charset="utf-8">','<meta charset="utf-8"><meta name="rooted-pickle-local-build" content="pickle-local-1">')
p.write_text(s)
digest=sha256(p.read_bytes()).hexdigest()
(args.out/'arcade-pickle-local-status.json').write_text(json.dumps({'feature':'pickle-local-1','sha256':digest}))
if args.archive:
 with zipfile.ZipFile(args.archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  for f in sorted(args.out.iterdir()):
   if f.is_file() and f.suffix in ('.html','.mp3'):z.write(f,f.name)
print('Pickle Pop local SHA-256',digest)
