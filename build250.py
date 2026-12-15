"""ROOTED v2.50: integrate optional Flip into Formations."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build249.py'),str(out),str(archive),'--duality'],check=True)
p=out/'index.html'; s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='8534b7b5fe2e1766c0eb5fbe4a1ba1467cba33c6c5b65af4be9ca5d464216e8b'
def rep(old,new,n=1):
    global s
    assert s.count(old)==n,(old[:120],s.count(old),n)
    s=s.replace(old,new)
rep("(screen==='Formations'||screen==='Formations: Duality')?'formations'","screen==='Formations'?'formations'",2)
s=s.replace('Formations: Duality','Formations').replace('ROOTED PURE · DUALITY EXPERIMENT','ROOTED PURE').replace('Duality forms','Flip forms').replace('Duality · Flip:','Flip:').replace('Pure and Duality Formation Lab','Pure Formation Lab').replace('v2.49 Duality','v2.50').replace('2.49 Duality Pure','2.50 Pure').replace('v2.49','v2.50').replace("F171_VERSION='2.49","F171_VERSION='2.50")
rep('<script type="text/plain" id="f190-classic-engine">', '''<script>
let p250Fallback=false;
function p250Enabled(){try{return localStorage.getItem('rooted-formations-flip')==='1'}catch(e){return p250Fallback}}
function p250Set(value){p250Fallback=!!value;try{localStorage.setItem('rooted-formations-flip',value?'1':'0')}catch(e){} }
function p250Control(){const b=document.createElement('button');b.type='button';b.dataset.flip250='';b.setAttribute('role','switch');const update=()=>{const enabled=p250Enabled();b.textContent='Formations Flip: '+(enabled?'On':'Off');b.setAttribute('aria-checked',String(enabled));};b.onclick=()=>{p250Set(!p250Enabled());document.querySelectorAll('[data-flip250]').forEach(el=>{el.textContent='Formations Flip: '+(p250Enabled()?'On':'Off');el.setAttribute('aria-checked',String(p250Enabled()));});};update();return b;}
</script><script type="text/plain" id="f190-classic-engine">''')
old="click('titleProfile21',()=>{chosenPalette21=p.palette;titleScreen21(true)});if($('titleSettings21'))"
rep(old,"click('titleProfile21',()=>{chosenPalette21=p.palette;titleScreen21(true)});$('panel').querySelector('.title21-options')?.append(p250Control());if($('titleSettings21'))",2)
old="function f89New(settings,humans=1,seed){const arena="
assert s.count(old)==2
a=s.index('<script type="text/plain" id="f190-pure-engine">');pre,s=s[:a],s[a:]
rep(old,"function f89New(settings,humans=1,seed){settings={...settings,flipEnabled:settings.flipEnabled??p250Enabled()};const arena=")
rep("if(m.act==='flipteam'){const n=", "if(m.act==='flipteam'){if(!g.settings.flipEnabled)return false;const n=")
rep("if(!flipped246){const gain=", "if(g.settings.flipEnabled&&!flipped246){const gain=")
rep('''<button data-command="flipteam" title="Flip army, bench and shop · 1 gold" ${p.ready||p.gold<1?'disabled':''}>↻ Flip · 1g</button><span class="p245-stance">${p.flip245?'Inverted':'Original'}</span>''', '''${f86View().settings.flipEnabled?`<button data-command="flipteam" title="Flip army, bench and shop · 1 gold" ${p.ready||p.gold<1?'disabled':''}>↻ Flip · 1g</button><span class="p245-stance">${p.flip245?'Flipped':'Standard'}</span>`:''}''')
rep('''<div class="fg-tabs p245-labflip"><button data-p245-lab="${side},all">${b.every(u=>p245Flip(u))?'Flipped · Restore standard':'Standard · Flip team'}</button></div>''', '''${p250Enabled()?`<div class="fg-tabs p245-labflip"><button data-p245-lab="${side},all">${b.every(u=>p245Flip(u))?'Flipped · Restore standard':'Standard · Flip team'}</button></div>`:''}''')
rep("if(!el)return;const [side,i]=el.dataset.p245Lab", "if(!el||!p250Enabled())return;const [side,i]=el.dataset.p245Lab")
rep('if(cache.has(n))return cache.get(n);const out=[]','const key250=n+":"+p250Enabled();if(cache.has(key250))return cache.get(key250);const out=[]')
rep('if(dual)add(s,k,cs,lv,true);','if(dual&&p250Enabled())add(s,k,cs,lv,true);',2)
rep('if(dual)add(s,k,cs,levels,true);','if(dual&&p250Enabled())add(s,k,cs,levels,true);')
rep('cache.set(n,out);return out;','cache.set(key250,out);return out;')
rep("b.onclick=()=>{p192Note='';f171Open('lab');};menu.querySelector('.f190ruleset')?.after(b);", "b.onclick=()=>{p192Note='';if(!p250Enabled()){f172Teams=f172Teams.map(b=>b.map(u=>({...u,flip245:false})));f171LabBoard=f172Teams[f172Side];f172Invalidate();}f171Open('lab');};menu.querySelector('.f190ruleset')?.after(b);menu.querySelector('.f190ruleset')?.after(p250Control());")
rep("if(b.length>=f183Limit(p.combatSlots)){const q=copy(p);q.gold--;p245Apply(q);", "if(f77&&f86View()?.settings?.flipEnabled&&b.length>=f183Limit(p.combatSlots)){const q=copy(p);q.gold--;p245Apply(q);")
rep("if(el&&v?.phase==='recruit'){el.dataset.p245Stance=v.me.flip245?'inverted':'original';}","if(el&&v?.phase==='recruit'&&v.settings.flipEnabled){el.dataset.p245Stance=v.me.flip245?'inverted':'original';}")
rep("f172Save();f172Teams.forEach(b=>b.forEach(p186Normalize));root.innerHTML=", "f172Save();if(!p250Enabled()&&f172Teams.some(b=>b.some(u=>u.flip245))){f172Teams.forEach(b=>b.forEach(u=>u.flip245=false));f172Invalidate();}f172Teams.forEach(b=>b.forEach(p186Normalize));root.innerHTML=")
rep("<p><b>Flip:</b> For 1g,", "<p><b>Flip:</b> Enable Formations Flip on the home screen before starting an arena or using the Lab. For 1g,")
s=pre+s
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='78a3c359005923a368d78ad522074f9b0382807847c7d78cc3b100f3070d6521',actual
p.write_text(s,encoding='utf-8');print('ROOTED v2.50',actual)
