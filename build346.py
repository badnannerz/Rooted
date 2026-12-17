from pathlib import Path
import hashlib, subprocess, sys, zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build345.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='2d4a564d0132c0b58c00f757ed500b9fccade92977d317264e81b7e504424800'
s=old.decode('utf-8').replace('v3.45','v3.46').replace("F171_VERSION='3.45","F171_VERSION='3.46")
def replace(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a))
    s=s.replace(a,b)
replace('function f102Slots(p){return F102_SLOTS[p.tier]}', '''function f102Slots(p){return F102_SLOTS[p.tier]}
// Scripted Journey drafts may contain more offers than the ordinary tier shop.
// Render all initial stock, keeping capacity stable as offers are consumed.
function r346Draft(v){const j=window.p294Journey,id=v?.settings?.journey;if(!id||!j)return null;const e=j.encounters.find(x=>x.id===id)||j.endSpecs.find(x=>x.id===id);return e?.single?e:null;}
function r346ShopSlots(v,p){const e=r346Draft(v);return e?Math.max(f102Slots(p),e.shop?.length||0,p.shop.length):f102Slots(p);}''')
replace('<b>SHOP</b>${p.tier>=3?f156ShieldOffer(p):\'\'}</div><div class="f86row f86shoprow ${p.frozen?\'f90frozen\':\'\'}" style="--count:${Math.max(3,f102Slots(p))}">${Array.from({length:f102Slots(p)},(_,i)=>p.shop[i]?f86Tile(p.shop[i],\'shop\',i):\'<div class="f86slot" data-label="—"></div>\').join(\'\')}', '''<b>SHOP</b>${r346Draft(v)?`<small class="r346-stock">${p.shop.length} left</small>`:''}${p.tier>=3?f156ShieldOffer(p):''}</div><div class="f86row f86shoprow ${p.frozen?'f90frozen':''} ${r346Draft(v)?'r346-draft':''}" style="--count:${Math.max(3,Math.min(7,r346ShopSlots(v,p)))}">${Array.from({length:r346ShopSlots(v,p)},(_,i)=>p.shop[i]?f86Tile(p.shop[i],'shop',i):'<div class="f86slot" data-label="—"></div>').join('')}''')
s+='\n<style>.r346-stock{font-size:9px;white-space:nowrap}.f86shoprow.r346-draft{grid-auto-rows:minmax(0,1fr);overflow:hidden}@media(max-width:500px) and (orientation:portrait){.f86shoprow.r346-draft{grid-template-columns:repeat(min(4,var(--count)),minmax(0,1fr));}}</style>\n'
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='3314e6a5c31a51cc169dc7033b5dcad324f957956480392440cb469c3cf3ce46'
print('ROOTED v3.46',hashlib.sha256(new).hexdigest())
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for item in sorted(out.iterdir()):
        if item.is_file() and item.suffix in ('.html','.mp3'):z.write(item,item.name)
