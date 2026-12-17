from pathlib import Path
import hashlib, subprocess, sys, zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build346.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='3314e6a5c31a51cc169dc7033b5dcad324f957956480392440cb469c3cf3ce46'
s=old.decode('utf-8').replace('v3.46','v3.47').replace("F171_VERSION='3.46","F171_VERSION='3.47")
def replace(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a))
    s=s.replace(a,b)
replace('function f89HP(n){','function r347DefaultHP(n){return ({3:100,5:125,7:150})[Number(n)]??125}\nfunction f89HP(n){')
replace('settings={...settings,flipEnabled:settings.flipEnabled??p250Enabled()};const arena=', 'settings={...settings,hp:settings.hp??r347DefaultHP(settings.shapes),flipEnabled:settings.flipEnabled??p250Enabled()};const arena=')
replace('last army standing · 125 HP recommended','last army standing · default HP: 3s 100 / 5s 125 / 7s 150')
replace("$('f183shapes').value=f183Limit(f77Settings.shapes);$('f77difficulty')", "$('f183shapes').value=f183Limit(f77Settings.shapes);$('f183shapes').addEventListener('change',()=>{$('f89hp').value=r347DefaultHP($('f183shapes').value)});$('f77difficulty')")
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='5f9c543f15122161402a4f49d2e6c4e16f1668a528009da5837c3acad66ecab9'
print('ROOTED v3.47',hashlib.sha256(new).hexdigest())
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for item in sorted(out.iterdir()):
        if item.is_file() and item.suffix in ('.html','.mp3'):z.write(item,item.name)
