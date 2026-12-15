"""Speed Formations: dedicated insertion targets between deployed recruits."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v229' not in sys.argv: subprocess.run([sys.executable,str(root/'build229.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='14cc8abffea65a40aa61f4a91626f640c1b866b837d1e6a522096be12055e377'
s=s.replace('v2.29','v2.30').replace("F171_VERSION='2.29","F171_VERSION='2.30")
a=s.index('/* Speed Formations: separate');b=s.index('</script>',a);j=s[a:b]
def rep(old,new):
 global j
 assert j.count(old)==1,(old,j.count(old));j=j.replace(old,new)
rep("function dragAction(g,p,a,auto){",'''function insert230(g,p,a,auto){
 const b=p.board,src=({board:b,belt:p.belt,tray:p.tray})[a.from];
 if(!['board','belt','tray'].includes(a.from)||!src||a.to!=='board'||!Number.isSafeInteger(a.id)||!Number.isSafeInteger(a.target)||!Number.isInteger(a.slot)||a.slot<0||a.slot>=g.n)return false;
 const i=src.findIndex(u=>u?.id===a.id),at=a.target?b.findIndex(u=>u.id===a.target):a.slot;
 if(i<0||at<0||at>=g.n||(!a.target&&b[at])||a.target===a.id||src!==b&&b.length>=g.n+4)return false;
 const u=src[i];if(src===p.belt)src[i]=null;else src.splice(i,1);
 const dest=Math.min(b.length,at-(src===b&&i<at?1:0));b.splice(dest,0,u);
 if(auto&&a.from!=='tray')fuse(g,p);return true;
}
function dragAction(g,p,a,auto){if(a.mode==='insert')return insert230(g,p,a,auto);''')
rep("return e?.closest('#s220-content .s220-tile[data-zone]')||null;", "return e?.closest('#s220-content .s230-gap,#s220-content .s220-tile[data-zone]')||null;")
rep("target:+t.dataset.id||0,slot:+t.dataset.i,step:g.step,mode:tool==='merge'?'merge':'move'", "target:+(t.dataset.anchor||t.dataset.id)||0,slot:+t.dataset.i,step:g.step,mode:t.classList.contains('s230-gap')?'insert':tool==='merge'?'merge':'move'")
rep("Array.from({length:g.n},(_,i)=>tile(board[i],'board',i)).join('')", "Array.from({length:g.n},(_,i)=>gap230(board,i,locked)+tile(board[i],'board',i)).join('')")
rep('function order229(g,p,kind){','''function gap230(board,i,locked){return `<div class="s230-gap" data-zone="board" data-i="${i}" data-anchor="${board[i]?.id||0}" title="Insert before slot ${i+1}" aria-label="Insert before slot ${i+1}" ${locked?'inert':''}><i></i></div>`;}
function order229(g,p,kind){''')
s=s[:a]+j+s[b:]
s=s.replace('</html>','''<style>
.s220 .s224-hud~.s220-board{grid-template-columns:repeat(var(--count),clamp(12px,3.3vw,18px) minmax(0,1fr));gap:1px;padding:3px}.s230-gap{display:flex;align-items:center;justify-content:center;min-width:0;touch-action:none;position:relative;border-radius:5px}.s230-gap i{display:block;width:2px;height:38%;border-radius:3px;background:#b6a77a;opacity:.48;pointer-events:none}.s230-gap.s227-drop{background:#e9c97d44;outline:1px solid #ffe1a0}.s230-gap.s227-drop i{width:4px;height:76%;background:#ffe1a0;opacity:1;box-shadow:0 0 5px #ffe1a0}.s230-gap[inert]{opacity:.25}
</style>\n</html>''')
actual=hashlib.sha256(s.encode()).hexdigest();expected='a77fe56e4d47cab0b15e5277be8fd9a618d8e5a632cacfd64ecf731cc0611ac8'
if actual!=expected: raise RuntimeError('v2.30 hash mismatch')
p.write_text(s,encoding='utf-8');print('ROOTED v2.30',actual)
