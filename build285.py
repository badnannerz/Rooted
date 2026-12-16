"""ROOTED v2.85: Pure-only Formations, human arenas, stable Banana Blitz HUD."""
from pathlib import Path
import hashlib,sys,subprocess,json,zlib,base64
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build284.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='942f042382c9b69c6c787de75ab39b87c94d8717a1d069a19818c56a2f442798'
raw=(root/'assets285.b64').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='829d7b35526f711521b961354cdcfa0b187e1f7836db3e2e57665b1c5447f2b2'
assets=json.loads(zlib.decompress(base64.b64decode(raw)))
start=s.index('id="f190-pure-engine"');end=s.index('</script><script>\n(()=>{const pure=new URL(location.href)',start);a,s,z=s[:start],s[start:end],s[end:]
def rep(old,new):
 global s
 assert s.count(old)==1,(old[:150],s.count(old));s=s.replace(old,new)
rep("document.querySelector('#f77friend')?.remove();",'')
rep("click('f77friend',()=>{if(!read())return;if(!friendOpen52())return friendMenu52();if(f77Busy(friend52))return toast('Finish the other cabinet first.');f77Wait=true;friend52.f77Ready=true;friendSend52({type:'f77ready'});f77Lobby();f77Maybe()});click('f86rules'", "click('f77friend',()=>{if(read())p285Ready()});click('f86rules'")
s=a+s+'\n'+assets['online285.js']+'\n'+z
s=s.replace('v2.84','v2.85').replace("F171_VERSION='2.84","F171_VERSION='2.85")
s=s.replace('</html>','<style>'+assets['hud285.css']+'</style>\n</html>')
assert hashlib.sha256(s.encode()).hexdigest()=='7446f97ec660395dbbd288c536241efee23c746f7cb2cbb800f926d90fac0b7a'
ns={'__name__':'rooted_build'};exec(assets['single285.py'],ns);s=ns['consolidate'](s)
actual=hashlib.sha256(s.encode()).hexdigest();assert actual=='10203332219925dfb373a89c16e518ff19e41cc6e776151ce1cc48d9c4fdf6c2',actual
p.write_text(s,encoding='utf-8');(out/'pure.html').write_text(assets['pure.html'],encoding='utf-8');print(actual)
