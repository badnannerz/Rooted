"""ROOTED v2.78: explicit return to Formations menu during a match."""
from pathlib import Path
import hashlib,sys,subprocess
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build277.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='544757e56cb957b9332edfc33fedf7e3821c54bada66f1399fa7ae04d86228a6'
start=s.index('id="f190-pure-engine"');a,s=s[:start],s[start:]
old="fullscreenLabels24();$('closeModal').onclick=()=>{f77Stop();close()};unlockAudio()}"
new="""fullscreenLabels24();const exit=$('closeModal');if(f77||f77Wait){exit.textContent='← Main Menu';exit.setAttribute('aria-label','Main Menu');exit.classList.add('p278-menu');exit.onclick=p278Menu;}else{exit.onclick=()=>{f77Stop();close()};}unlockAudio()}
function p278Menu(){if(!f77&&!f77Wait)return f77Title();const phase=f77?f86View()?.phase:null;if(phase==='over')return f77Title();if(document.querySelector('#p278-exit'))return;const d=document.createElement('dialog');d.id='p278-exit';d.setAttribute('aria-labelledby','p278-exit-title');d.innerHTML='<h3 id="p278-exit-title">Return to main menu?</h3><p>Your current match will end. Saved collection progress is kept.</p><div class="p278-actions"><button type="button" data-p278-stay autofocus>Keep playing</button><button type="button" data-p278-leave>Leave match</button></div>';document.body.append(d);d.addEventListener('close',()=>d.remove(),{once:true});d.querySelector('[data-p278-stay]').onclick=()=>d.close();d.querySelector('[data-p278-leave]').onclick=()=>{d.close();f77Title();};d.addEventListener('keydown',e=>e.stopPropagation());d.showModal();}
""".rstrip('\n')
assert s.count(old)==1;s=s.replace(old,new)
s=a+s
css='''html[data-ruleset=pure] #panel.f78-full>.top .p278-menu{flex:none;white-space:nowrap;font-weight:700;min-height:38px;padding:6px 9px;border-color:#b9a475;color:#fff1cb;background:#3b3933}html[data-ruleset=pure] #panel.f78-full:has(.p278-menu)>.top{flex-wrap:nowrap;gap:4px;z-index:12}html[data-ruleset=pure] #panel.f78-full:has(.p278-menu)>.top h2{font-size:clamp(10px,3vw,14px);letter-spacing:0}#p278-exit{width:min(90vw,350px);box-sizing:border-box;background:#19313a;color:#f4e8d0;border:1px solid #9a8760;border-radius:12px;padding:18px}#p278-exit::backdrop{background:#0009}#p278-exit h3{margin:0 0 8px;color:#f4d58e}#p278-exit p{margin:0 0 16px;line-height:1.4}.p278-actions{display:flex;gap:8px}.p278-actions button{flex:1;min-height:44px;white-space:normal}.p278-actions [data-p278-leave]{background:#75443c;color:white}@media(orientation:portrait){html[data-ruleset=pure] #panel.f78-full>.top .p278-menu{min-height:44px}}'''
assert s.count('</html>')==1;s=s.replace('</html>','<style>'+css+'</style>\n</html>')
s=s.replace('v2.77','v2.78').replace("F171_VERSION='2.77","F171_VERSION='2.78")
actual=hashlib.sha256(s.encode()).hexdigest();assert actual=='171dc451e0ab598869d4e173f7bd44574823dcf9569ecee889cdd83de54ca50d',actual;print(actual);p.write_text(s,encoding='utf-8')
