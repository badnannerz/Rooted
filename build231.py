"""Speed Formations: automatic fusion, draggable evolution hammer, and new gradient."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v230' not in sys.argv: subprocess.run([sys.executable,str(root/'build230.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='a77fe56e4d47cab0b15e5277be8fd9a618d8e5a632cacfd64ecf731cc0611ac8'
s=s.replace('v2.30','v2.31').replace("F171_VERSION='2.30","F171_VERSION='2.31")
a=s.index('/* Speed Formations: separate');b=s.index('</script>',a);j=s[a:b]
def rep(old,new):
 global j
 assert j.count(old)==1,(old,j.count(old));j=j.replace(old,new)
# Force auto fusion even for old local preferences, and reject obsolete tray actions.
rep("phase:'setup',fusion,turbo:","phase:'setup',fusion:true,turbo:")
rep("switch(a.type){case 'optimize':", "auto=true;switch(a.type){case 'hammer':return hammer231(g,p,a);case 'optimize':")
rep("['optimize','reverse','drag','take','discard','move','split','merge','stationIn','stationOut','stationFuse','stationBreak','fuse'].includes(a.type)","['hammer','optimize','reverse','drag','take','discard','move','split','merge','fuse'].includes(a.type)")
# Keep old internal functions for CPU's Brown recipe, remove inaccessible tray commands.
start=j.index(" case 'stationIn':");end=j.index(" case 'brown':",start);j=j[:start]+j[end:]
rep("['board','belt','tray'].includes(a.from)||!src", "['board','belt'].includes(a.from)||!src")
rep("['board','belt','tray'].includes(a.from)||!['board','belt','tray'].includes(a.to)","['board','belt'].includes(a.from)||!['board','belt'].includes(a.to)")
rep("function fuse(g,p,manual=false){let count=0", """function fuse(g,p,manual=false){
 // Hammer siblings stay separate until the player takes the group apart. Then ordinary automatic fusion resumes.
 const groups=new Map();p.board.forEach((u,i)=>{if(u.breakGroup){const a=groups.get(u.breakGroup)||[];a.push(i);groups.set(u.breakGroup,a)}});
 const protectedGroups=new Set([...groups].filter(([k,a])=>a.length===3&&a[2]-a[0]===2).map(([k])=>k));
 for(const u of [...p.board,...(p.belt||[]).filter(Boolean)])if(u.breakGroup&&!protectedGroups.has(u.breakGroup))delete u.breakGroup;
 let count=0""")
rep("function readyFusion(b){", """function hammer231(g,p,a){
 if(!Number.isSafeInteger(a.id)||!['board','belt'].includes(a.zone))return false;
 const b=p.board,src=a.zone==='board'?b:p.belt,i=src.findIndex(u=>u?.id===a.id),v=i>=0?breakRecipe(src[i]):null;
 if(!v||b.length+(src===b?2:3)>g.n+4)return false;
 const group=++g.uid,copies=v.map(u=>({...u,id:++g.uid,breakGroup:group}));
 if(src===b)b.splice(i,1,...copies);else{src[i]=null;b.push(...copies);}return true;
}
function readyFusion(b){""")
rep("fusion:$('s220-fusion').value==='1'", "fusion:true")
rep('<label>Fusion<select id="s220-fusion"><option value="1">Automatic</option><option value="0">Manual station</option></select></label>','')
rep(",['fusion',+prefs.fusion]",'')
rep('Use the separate three-slot Fusion / Break station to evolve matching copies, reverse an evolution, or combine Red + Yellow + Blue (same shape and tier) into Brown. Brown can break into three primaries at the station, even with odd shapes. The station never auto-fuses and its recruits do not fight.', 'Three matching adjacent recruits automatically evolve. Drag the hammer onto Gold or Platinum to break it into three matching lower-evolution recruits; leave enough room on your army and bench. Separate the broken trio before rejoining to fuse again.')
rep("['move','merge','split','station','discard']", "['move','merge','split','discard']")
# Replace entire reserve+tray+station control block with compact single row and icon.
a1=j.index('<div class="s224-utility"');b1=j.index('<button class="primary s220-lock"',a1)
j=j[:a1]+'''<div class="s224-utility s231-utility" ${locked?'inert':''}><section class="s224-reserve"><div class="s224-caption">Bench <span>${Math.max(0,board.length-g.n)}/4</span></div><div class="s220-bench">${Array.from({length:4},(_,i)=>tile(board[g.n+i],'board',g.n+i)).join('')}</div></section><button id="s231-hammer" data-hammer="1" aria-label="Break Gold or Platinum" title="Drag onto Gold or Platinum" aria-pressed="${tool==='break'}">${hammerIcon231()}</button></div>'''+j[b1:]
rep("if(el.dataset.station){stationMode=el.dataset.station;tool='station';selected=null;draw();return}if(el.dataset.stationAct){const kind=el.dataset.stationAct;submit(g,p,kind==='stationFuse'?{type:kind}:{type:'stationBreak',kind},false);draw();return}","if(el.dataset.hammer){tool=tool==='break'?'move':'break';selected=null;draw();return}")
a1=j.index(" if(zone==='tray'){",j.index('function tap(el)'));b1=j.index(" if(tool==='move')",a1);j=j[:a1]+j[b1:]
rep("else if(tool==='break'&&zone==='board'&&u)a={type:'break',id:u.id};", "else if(tool==='break'&&u)a={type:'hammer',zone,id:u.id};")
rep("const t=e.target.closest('#s220-content .s220-tile[data-id]'),c=dragContext227();", "const t=e.target.closest('#s220-content .s220-tile[data-id],#s231-hammer'),c=dragContext227();")
rep("id:+t.dataset.id,from:t.dataset.zone,x:e.clientX", "id:+t.dataset.id,from:t.dataset.hammer?'hammer':t.dataset.zone,x:e.clientX")
rep("const {g,p}=c;const a={type:'drag',from:d.from", "const {g,p}=c;if(d.from==='hammer'){const ok=t.dataset.id&&submit(g,p,{type:'hammer',zone:t.dataset.zone,id:+t.dataset.id});selected=null;draw();if(!ok&&!guest())toast('Gold / Platinum · needs room');return;}const a={type:'drag',from:d.from")
rep('window.speed220={', '''function hammerIcon231(){return `<svg viewBox="0 0 40 40" width="34" height="34" aria-hidden="true"><path d="M15 21L29 35" stroke="#b6824f" stroke-width="7" stroke-linecap="round"/><path d="M15 21L29 35" stroke="#f2c48b" stroke-width="2" stroke-linecap="round"/><path d="M5 10L13 2 29 18 21 26Z" fill="#bcd5d0" stroke="#f4ddab" stroke-width="2" stroke-linejoin="round"/><path d="M7 10L13 5 25 17" fill="none" stroke="#fff5d7" stroke-width="2"/></svg>`;}
window.speed220={''')
s=s[:a]+j+s[b:]
s=s.replace('</html>','''<style>
#panel.f78-full:has(.s220){background:linear-gradient(155deg,#090b0c 0%,#281c18 30%,#493122 49%,#173e3b 78%,#0d5557 100%)}
#panel.f78-full:has(.s220)>.top{background:#141211bf}
.s220 .s224-utility.s231-utility{display:flex;align-items:center;justify-content:center;gap:8px;max-width:470px;width:100%;margin:0 auto;flex:none}.s231-utility .s224-reserve{flex:1;min-width:0;background:#182c2cc9}.s231-utility .s220-bench{max-width:320px;margin:auto}.s220 #s231-hammer{flex:none;width:44px;height:44px;display:grid;place-items:center;padding:3px!important;margin:0;border:1px solid #c6ad77;border-radius:8px;background:#38281c;touch-action:none;cursor:grab}.s220 #s231-hammer[aria-pressed=true]{background:#93683d;outline:2px solid #fce1a0}.s220 #s231-hammer svg{pointer-events:none;max-width:100%;max-height:100%}
.s220 .s224-hud~.s223-belt-wrap .s220-tile{background:radial-gradient(ellipse at 50% 20%,#3d4d43,#1d3031)}
@media(orientation:landscape) and (max-height:520px){.s220 #s220-content:has(.s224-hud){grid-template-rows:auto 4px auto minmax(65px,1fr) auto auto}.s220 #s220-content:has(.s228-practice){grid-template-rows:auto 8px auto minmax(65px,1fr) auto auto}.s224-tools{grid-row:5;grid-column:1}.s231-utility{grid-row:5;grid-column:2}.s220 #s220-content:has(.s224-hud)>.s220-lock{grid-row:6}.s220 #s231-hammer{width:36px;height:36px}}
</style>\n</html>''')
actual=hashlib.sha256(s.encode()).hexdigest();expected='b4779a799edfea2d37a9c84b1e67425c7e650a0e8efc81c3d44fe653b006794c'
if actual!=expected: raise RuntimeError('v2.31 hash mismatch')
p.write_text(s,encoding='utf-8');print('ROOTED v2.31',actual)
