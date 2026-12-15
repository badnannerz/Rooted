"""Add isolated practice before each Speed Formations tier, including online ready gate."""
from pathlib import Path
import hashlib,subprocess,sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v224' not in sys.argv: subprocess.run([sys.executable,str(root/'build224.py'),str(out),str(archive)],check=True)
p=out/'index.html'; s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='a2578dc9926e89a9c19f366d4ce25bf8fbe6b0995d189fa099f92f336c9cd39f'
s=s.replace('v2.24','v2.25').replace("F171_VERSION='2.24","F171_VERSION='2.25")
a=s.index('/* Speed Formations: separate');b=s.index('</script>',a); pre,js,post=s[:a],s[a:b],s[b:]
def rep(old,new):
 global js
 assert js.count(old)==1,(old,js.count(old));js=js.replace(old,new)
rep('function preview(g,t){g.phase=\'countdown\';g.start=t+5000*factor(g);g.end=g.start+g.duration;g.ready=[false,false];goUntil=0;}', '''// Practice is local and disposable; the authoritative army, station, belt and UID never change.
let practice=null;
function clearPractice(){practice=null;selected=null;tool='move';scope='shape';stationMode='fuse';}
function preview(g,t){clearPractice();g.phase='warmup';g.warmStart=t;g.warmEnd=t+20000*factor(g);g.warmReady=[false,false];g.warmOffers=Array.from({length:Math.ceil(20000*factor(g)/beltPeriod(g))+1},(_,i)=>roll(g,g.tier,g.nextSerial+i));g.ready=[false,false];goUntil=0;}
function practiceGame(){const g=game;if(g.phase!=='warmup')return g;if(!practice){const p=g.players[localIndex];const clone={...p,board:copy(p.board||[]),tray:copy(p.tray||[]),belt:(p.belt||[]).map(u=>u?{...u}:null)};practice={...g,phase:'draft',start:g.warmStart,end:g.warmEnd,duration:g.warmEnd-g.warmStart,step:0,nextSerial:g.tier+3,uid:Math.max(0,...clone.board.concat(clone.tray,clone.belt.filter(Boolean)).map(u=>u.id))+1,players:g.players.map((x,i)=>i===localIndex?clone:{...x,alive:false}),practice:true};}return practice;}
function countdown(g,t){clearPractice();g.phase='countdown';g.start=t+5000*factor(g);g.end=g.start+g.duration;g.warmOffers=null;draw();sync(true);}
function checkWarm(g){if(g.phase==='warmup'&&(now()>=g.warmEnd||(g.online?g.warmReady.every(Boolean):g.warmReady[0])))countdown(g,now());}
function finishWarm(){const g=game;if(g.phase!=='warmup'||g.warmReady[localIndex])return;g.warmReady[localIndex]=true;if(guest()){emit({type:'warmready',tier:g.tier});draw();return;}checkWarm(g);sync(true);draw();}''')
rep('function offer(g,i){return {...roll(g,g.tier,i),id:++g.uid,serial:i}}','function offer(g,i){return {...(g.practice?g.warmOffers[i-(g.tier+3)]:roll(g,g.tier,i)),id:++g.uid,serial:i}}')
rep('function stop(notify=true){','function stop(notify=true){clearPractice();')
rep('ready:g.ready,fusion:g.fusion','ready:g.ready,warmStart:g.warmStart,warmEnd:g.warmEnd,warmReady:g.warmReady,warmOffers:g.warmOffers,fusion:g.fusion')
rep('function submit(g,p,a,auto=g.fusion){if(guest())','function submit(g,p,a,auto=g.fusion){if(g.practice)return game.phase===\'warmup\'&&!game.warmReady[localIndex]&&now()<game.warmEnd&&action(g,p,a,auto);if(guest())')
rep('game=v;const key=JSON.stringify([v.tier,v.phase,v.step,v.order,v.ready,','game=v;if(!old||old.tier!==v.tier||old.phase!==v.phase)clearPractice();const key=JSON.stringify([v.tier,v.phase,v.step,v.order,v.ready,v.warmReady,')
rep("else if(m.type==='speed223continue'&&g.phase==='results')", "else if(m.type==='speed223warmready'&&g.phase==='warmup'){g.warmReady[1]=true;checkWarm(g);sync(true);draw();}else if(m.type==='speed223continue'&&g.phase==='results')")
rep("if(guest())return;const g=game;if(g.phase==='countdown'", "const g=game;if(g.phase==='warmup'){if(!g.warmReady[localIndex]){const q=practiceGame(),step=q.step;advanceBelt(q,Math.min(now(),q.end));if(q.step!==step)draw();}if(!guest()){checkWarm(g);sync();}return;}if(guest())return;if(g.phase==='countdown'")
rep("const g=game,p=g.players[localIndex],t=$('s220-time'),preview=g.phase==='countdown',left=preview?g.duration:Math.max(0,g.end-now());", "const warm=game.phase==='warmup',g=warm?practiceGame():game,p=g.players[localIndex],t=$('s220-time'),preview=g.phase==='countdown',left=warm?Math.max(0,(g.end-now())/factor(g)):preview?g.duration:Math.max(0,g.end-now());")
rep('left/g.duration','left/(warm?20000:g.duration)')
rep('const f=preview||p.locked||!p.alive?0:', 'const f=preview||p.locked||!p.alive||(warm&&game.warmReady[localIndex])?0:')
rep("const g=game,p=g.players[localIndex];if(g.phase==='results')return results();const previewing=g.phase==='countdown',locked=previewing||!p.alive||p.locked,board=p.board,live=g.players.filter(x=>x.alive),score=power(board,g.n);", "const warm=game.phase==='warmup',g=warm?practiceGame():game,p=g.players[localIndex];if(g.phase==='results')return results();const previewing=g.phase==='countdown',locked=previewing||!p.alive||p.locked||(warm&&game.warmReady[localIndex]),board=p.board,live=game.players.filter(x=>x.alive),score=power(board,g.n);")
rep('<b> T${g.tier}/6 </b>', '<b>${warm?\'PRACTICE\':\'T\'+g.tier+\'/6\'}</b>')
rep('id="s220-lock" ${locked?\'disabled\':\'\'}>${previewing?', 'id="s220-lock" ${warm?(game.warmReady[localIndex]?\'disabled\':\'\'):locked?\'disabled\':\'\'}>${warm?(game.warmReady[localIndex]?\'WAITING…\':\'READY · RESET\'):previewing?')
rep("if(!el||locked)return;if(el.dataset.station)", "if(!el)return;if(warm&&el.id==='s220-lock'){finishWarm();return}if(locked)return;if(el.dataset.station)")
rep('function tap(el){const g=game,p=g.players[localIndex]', 'function tap(el){const g=practiceGame(),p=g.players[localIndex]')
rep('Both players must continue after every tier.</p>', 'Both players must continue after every tier.</p><p>Each tier starts with a 20-second practice using a temporary copy of your army and conveyor. Ready skips practice (both humans online). Everything resets before the five-second countdown.</p>')
rep('inspect:()=>game','inspect:()=>game,inspectPractice:()=>game?.phase===\'warmup\'?practiceGame():null')
s=pre+js+post
actual=hashlib.sha256(s.encode()).hexdigest();expected='1af3f3a153b966e802a92a4669caaa9a58bfa3a5908baa8f0f170645bdbe684d'
if actual!=expected: raise RuntimeError('v2.25 release hash mismatch')
p.write_text(s,encoding='utf-8');print('ROOTED v2.25',actual)
