"""Speed Formations: subtle native formation celebrations and a bar-only practice timer."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v227' not in sys.argv: subprocess.run([sys.executable,str(root/'build227.py'),str(out),str(archive)],check=True)
p=out/'index.html'; s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='5d12351940ae94328d44f4ca7f46aa024086689936fe6d1a95bb837d9c37f006'
s=s.replace('v2.27','v2.28').replace("F171_VERSION='2.27","F171_VERSION='2.28")
a=s.index('/* Speed Formations: separate'); b=s.index('</script>',a); j=s[a:b]
def rep(old,new):
 global j
 assert j.count(old)==1,(old,j.count(old));j=j.replace(old,new)
rep("if(t)t.textContent=(left/1000).toFixed(1)+'s';", "if(t)t.textContent=warm?'':(left/1000).toFixed(1)+'s';")
rep('<div class="s224-hud"><b>${warm?', '<div class="s224-hud ${warm?\'s228-practice\':\'\'}"><b>${warm?')
rep('<strong id="s220-time"></strong>', '<strong id="s220-time" ${warm?\'hidden\':\'\'}></strong>')
rep('<div class="s220-meter"><i id="s220-progress"></i></div>', '<div class="s220-meter" role="progressbar" aria-label="${warm?\'Practice time remaining\':\'Round time remaining\'}"><i id="s220-progress"></i></div>')
rep("if(b)b.style.width=(100*clamp(left/(warm?20000:g.duration),0,1))+'%';", "if(b){const percent=100*clamp(left/(warm?20000:g.duration),0,1);b.style.width=percent+'%';b.parentElement.setAttribute('aria-valuenow',Math.round(percent));}")
rep("function clearPractice(){clearDrag227();", "function clearPractice(){clear228();clearDrag227();")
rep("if(g.phase==='results')return results();", "if(g.phase==='results'){clear228();return results();}")
rep("$('s220-content').innerHTML=html;updateTime();const root=$('s220-content');", "$('s220-content').innerHTML=html;updateTime();const root=$('s220-content');formation228(root,g,board,locked);")
rep('window.speed220={', '''// Reuse native formation ranks, palette, freshness keys and arpeggios, without a screen-wide announcement.
let feedback228=null;
function clear228(){feedback228=null;}
function formation228(root,g,board,locked){
 const b=board.slice(0,g.n),phase=game.phase,key=game.tier+':'+phase+':'+localIndex;
 const sig=JSON.stringify(b.map(u=>[u.id,u.sh,u.co,u.lv,!!u.tauntShield]));
 const current=feedback228;
 if(!current||current.key!==key){const d={key,sig};f159Fresh(d,[...f104LinkGroups(b),...f77Combos(b).groups],b);feedback228=d;return;}
 if(current.sig!==sig){current.sig=sig;const fresh=f159Fresh(current,[...f104LinkGroups(b),...f77Combos(b).groups],b);
  if(fresh.length&&!locked&&['warmup','draft'].includes(phase)){
   const rank=f159Rank(fresh[0]),fx=F159_FX[rank];current.effect={at:performance.now(),color:fx.color,rank,ids:new Set(fresh.flatMap(x=>x.ix.map(i=>b[i]?.id)))};
   if(ac&&ac.state==='running'&&av.sfx&&!document.hidden){const notes=fx.notes.slice(0,rank>=5?5:3),t=ac.currentTime+.01;notes.forEach((n,i)=>tone(n,t+i*.048,.16,.032,'triangle',sfxBus));}
  }
 }
 const e=current.effect;if(!e||locked||performance.now()-e.at>=620)return;
 const age=performance.now()-e.at, reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
 for(const tile of root.querySelectorAll('.s220-board [data-id]')){if(!e.ids.has(+tile.dataset.id))continue;tile.style.setProperty('--fc',e.color);tile.style.setProperty('--s228-age',-age+'ms');tile.classList.add('s228-snap');
  if(!reduced&&e.rank>=3){for(let i=0;i<(e.rank>=5?3:2);i++){const spark=document.createElement('i');spark.className='s228-spark';spark.style.setProperty('--dx',((i-1)*16+(i===0?-5:5))+'px');spark.style.setProperty('--dy',(-12-i*7)+'px');tile.append(spark);}}
 }
}
window.speed220={''')
s=s[:a]+j+s[b:]
s=s.replace('</html>','''<style>
.s224-hud.s228-practice #s220-time{display:none}.s224-hud.s228-practice>b{color:#b6e4d2;letter-spacing:.10em}.s224-hud.s228-practice~.s220-meter{height:8px;min-height:8px}.s224-hud.s228-practice~.s220-meter>i{background:linear-gradient(90deg,#4ca9a0,#a4d9c4)}
.s220-board .s228-snap{position:relative;animation:s228-ring 620ms var(--s228-age) ease-out both}.s220-board .s228-snap svg{animation:s228-unit 620ms var(--s228-age) ease-out both}.s228-spark{pointer-events:none;position:absolute;left:50%;top:48%;width:3px;height:3px;border-radius:50%;background:var(--fc);box-shadow:0 0 4px var(--fc);animation:s228-spark 620ms var(--s228-age) ease-out both}
@keyframes s228-unit{0%,100%{filter:none;transform:scale(1)}25%{filter:brightness(1.22) drop-shadow(0 0 3px var(--fc));transform:scale(1.045)}}
@keyframes s228-ring{0%,100%{box-shadow:none}24%{box-shadow:inset 0 0 5px var(--fc),0 0 3px var(--fc)}}
@keyframes s228-spark{0%{opacity:0;transform:translate(-50%,-50%)}22%{opacity:.65}100%{opacity:0;transform:translate(var(--dx),var(--dy)) scale(.4)}}
@media(orientation:landscape) and (max-height:520px){.s220 #s220-content:has(.s228-practice){grid-template-rows:auto 8px auto minmax(65px,1fr) auto auto auto}}
@media(prefers-reduced-motion:reduce){.s220-board .s228-snap svg{animation:none}.s228-spark{display:none}}
</style>\n</html>''')
actual=hashlib.sha256(s.encode()).hexdigest();expected='844707b46b77a11a76d9bddf3eab86ce71364a0bd2c6e7574cf5f2455ff2b1de'
if actual!=expected: raise RuntimeError('v2.28 hash mismatch')
p.write_text(s,encoding='utf-8');print('ROOTED v2.28',actual)
