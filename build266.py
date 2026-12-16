from pathlib import Path
import hashlib,sys,subprocess
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build265.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='7a024b2760bce1dd1ab969b3c9f3d347e643fec591fb66ee39105ba1c7c37282'
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b)
rep('x.u.co===co&&p241Corner(x.u)===c).sort','x.u.co===co&&p241Corner(x.u)===c&&p245Flip(x.u)===!!d[7]).sort')
rep('Match underlying corners even when flipped.','Standard and flipped recipes require the matching anchor orientation. Companion shapes match underlying corners regardless of orientation.')
rep("P261_ARC.map(([k,n,c,s,a,z,d])=>[n,F77_CO[c]+' '+F77_SH[F83_CORNERS.indexOf(s)]", "P261_ARC.map(([k,n,c,s,a,z,d,flip])=>[n,F77_CO[c]+' '+P245_NAMES[s][+!!flip]")
# All recipe previews, atlas entries and Lab loading use an orientation-aware board.
s=s.replace('f171Board(e.ss,e.ns,e.cs,e.lv)','p266RecipeBoard(e)')
s=s.replace('f171Board(e.ss,e.ss.map(()=>1),e.cs,e.lv)','p266RecipeBoard({...e,ns:e.ss.map(()=>1)})')
rep('f171Load=function(e){if(!e)return;f172Invalidate();','f171Load=function(e){if(!e)return;if(p266FlippedRecipe(e)&&!p250Enabled())p250Set(true);f172Invalidate();')
s=s.replace('>Open in Formation Lab</button>', '>${p266FlippedRecipe(e)&&!p250Enabled()?"Enable Flip & open in Formation Lab":"Open in Formation Lab"}</button>')
# Recipe board helper is called only after the engine has initialized.
a=s.index('<script type="text/plain" id="f190-pure-engine">');b=s.index('</script>',a)
s=s[:b]+'\n'+(root/'arcane266.js').read_text(encoding='utf-8')+'\n'+s[b:]
s=s.replace('v2.65','v2.66').replace("F171_VERSION='2.65","F171_VERSION='2.66")
actual=hashlib.sha256(s.encode()).hexdigest();assert actual=='bb17d39cb0da3e346239073cf6c5d4494aaef242b10b2794d793e451340b939d',actual;print(actual)
p.write_text(s,encoding='utf-8')
