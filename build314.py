from pathlib import Path
import hashlib, subprocess, sys, zipfile
root = Path(__file__).resolve().parent
out = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive = Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build313.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='389524f8dbbb3f5189d54777f091d41482fe978ae4905ed07629758d4dfff0e7'
s=old.decode()
for a,b,n in [["function cabinetTheme137(){if(screen==='Formations'){const j=document.querySelector('#panel .j294');if(j&&!$('overlay').hidden&&!j.classList.contains('j294-match'))return journeyMusic311.worlds[Number(j.dataset.musicWorld)]||journeyMusic311.default;return (typeof f77!=='undefined'&&f77)|| (typeof f77Wait!=='undefined'&&f77Wait)?music313Prefs.arena:music313Prefs.menu;}return screen==='Blade & Step'?'blade':screen==='Banana Blitz'?'banana':'';}","function cabinetTheme137(){if(screen==='Formations'){const j=document.querySelector('#panel .j294');if(j&&!$('overlay').hidden&&!j.classList.contains('j294-match'))return journeyMusic311.worlds[Number(j.dataset.musicWorld)]||journeyMusic311.default;const session=typeof f77!=='undefined'?f77:null,id=(session?.g?.settings||session?.view?.settings)?.journey;if(id){const journey=window.p294Journey,e=journey?.encounters?.find(x=>x.id===id)||journey?.endSpecs?.find(x=>x.id===id);if(e)return journeyMusic311.worlds[e.area]||journeyMusic311.default;}return session||(typeof f77Wait!=='undefined'&&f77Wait)?music313Prefs.arena:music313Prefs.menu;}return screen==='Blade & Step'?'blade':screen==='Banana Blitz'?'banana':'';}",1],["Each overworld always has its own theme.","Journey keeps its world theme playing through recruitment, battles and results.",1],["v3.13","v3.14",7],["F171_VERSION='3.13","F171_VERSION='3.14",1]]:
    assert s.count(a)==n,(a,s.count(a))
    s=s.replace(a,b)
new=s.encode()
assert hashlib.sha256(new).hexdigest()=='44709ee74d4e3e8d14f8c5a06a979e3681cb981d1ebd76b41b08af5ed552144d'
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in ['index.html','pure.html','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3','binary-grove.mp3','hub-world.mp3','chromatic-woods.mp3','ironroot-mountains.mp3','confluence-valley.mp3','astral-marsh.mp3','gilded-citadel.mp3','shattered-expanse.mp3','eternal-root.mp3']:
        z.write(out/name,name)
print('ROOTED v3.14',hashlib.sha256(new).hexdigest())
