from pathlib import Path
import base64, zlib, hashlib, subprocess, sys, zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build320.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='2c01d2179bd70e34b5897a00295463670e114d019aad52b959e7a68d8e8666b6'
s=old.decode('utf-8')
a="let arenaTheme='grove';try{if(localStorage.getItem(arenaThemeKey)==='original')arenaTheme='original';}catch(e){}"
b="let arenaTheme='original';try{if(localStorage.getItem(arenaThemeKey)==='grove')arenaTheme='grove';}catch(e){}"
assert s.count(a)==1
s=s.replace(a,b)
a="arenaTheme=value==='original'?'original':'grove'"
b="arenaTheme=value==='grove'?'grove':'original'"
assert s.count(a)==1
s=s.replace(a,b)
a='<option value="grove">Grove</option><option value="original">Original</option>'
b='<option value="original">Original</option><option value="grove">Grove</option>'
assert s.count(a)==1
s=s.replace(a,b)
s=s.replace('v3.20','v3.21').replace("F171_VERSION='3.20", "F171_VERSION='3.21")
css=zlib.decompress(base64.b64decode((root/'grove321-css.b64').read_bytes()))
assert hashlib.sha256(css).hexdigest()=='be58c33584298abb245a0565cd7c129d225b08eb57e3009a4a2fb4627aa95b90'
new=(s+'\n<style id="r321-grove-refinement">\n'+css.decode('utf-8')+'</style>\n').encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='a86d2f92c2c550601283ce89c11f0662ab09092b32a187be30281bac9e9e2bc1'
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in ['index.html','pure.html','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3','binary-grove.mp3','hub-world.mp3','chromatic-woods.mp3','ironroot-mountains.mp3','confluence-valley.mp3','astral-marsh.mp3','gilded-citadel.mp3','shattered-expanse.mp3','eternal-root.mp3']:
        z.write(out/name,name)
print('ROOTED v3.21',hashlib.sha256(new).hexdigest())
