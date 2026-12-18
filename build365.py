from pathlib import Path
import base64,lzma,hashlib,subprocess,sys,zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build364.py'),str(out),str(archive)],check=True)
p=out/'index.html';old=p.read_bytes();assert hashlib.sha256(old).hexdigest()=='4470d8416bf90dba866bf5be3027e2a4535fc16db33d469ea765acec569693b5'
hub=lzma.decompress(base64.b64decode((root/'hub365.b64').read_text()))
assert hashlib.sha256(hub).hexdigest()=='cc02999e8fb9942e424db8f128e0814ac332a2035f317a929dfe600ad5950f57'
s=old.decode().replace('v3.64','v3.65').replace("F171_VERSION='3.64","F171_VERSION='3.65")
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
rep("opponent:'The First Root',ai:-2,hp:60,","opponent:'The First Root',ai:-2,hp:30,")
rep("['hpHalf','Finish with at least 30 HP']","['hpHalf','Finish with at least 15 HP']")
rep('function owHubArt(m){',hub.decode()+'\nfunction owHubArt(m){')
rep('opacity="${j364Restored(a.id)?1:.45}" class="ow310-ambient"','opacity="${owDev||j364Restored(a.id)?1:.45}" class="ow310-ambient"')
rep('${hub?owHubArt(m):owBackdrop(a,m)+owScenery(a,m)}','${hub?j365HubLife(m)+owHubArt(m):owBackdrop(a,m)+owScenery(a,m)}')
rep("${hub?'FORMATION JOURNEY · '+totals().areas+'/8 RESTORED'", "${hub?(owDev?'FULL RESTORATION PREVIEW · '+totals().areas+'/8 SAVED':'FORMATION JOURNEY · '+totals().areas+'/8 RESTORED')")
rep("${hub?'ow313-hub':''} ${owZoom?", "${hub?'ow313-hub':''} ${hub&&j365Worlds().length?'j365-hub-alive':''} ${owZoom?")
s+='\n<style> .j365-hub-alive .ow310-mapwrap{background:radial-gradient(ellipse at center,#18362b,#101e23 75%,#0b1518)!important;} .j365-hub-alive .ow310-road rect{fill:#2d5c50;stroke:#83ac9a;stroke-opacity:.65;} .j365-hub-alive .ow310-pad{fill:#091915;fill-opacity:.92;} .j365-hub-alive .ow310-label{paint-order:stroke;stroke:#081511;stroke-width:2px;stroke-linejoin:round;} @media(orientation:landscape){.j365-hub-alive .ow310-stage{display:grid!important;grid-template-columns:minmax(0,1fr) 210px!important;align-items:stretch}.j365-hub-alive .ow310-mapwrap{height:clamp(260px,65vh,760px)!important;min-height:0!important;max-height:65vh!important}.j365-hub-alive .ow310-map{height:100%!important;width:100%!important}.j365-hub-alive.ow313-wide .ow310-map{height:85%!important;width:85%!important}} </style>\n'
new=s.encode()
assert hashlib.sha256(new).hexdigest()=='fb1f79aba964a75156718596c0f56957e155d9a9266e18fc4929d62937342605'
print('ROOTED v3.65 SHA-256',hashlib.sha256(new).hexdigest());p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for item in sorted(out.iterdir()):
  if item.is_file() and item.suffix in ('.html','.mp3'):z.write(item,item.name)
