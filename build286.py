from pathlib import Path
import hashlib,sys,subprocess
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build285.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='10203332219925dfb373a89c16e518ff19e41cc6e776151ce1cc48d9c4fdf6c2'
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
rep("return p261TitleBefore(b,c)+(a.length?' · '+a.map(g=>g.name).join(' + '):'');","return a.length?a.map(g=>g.name).join(' + '):p261TitleBefore(b,c);")
rep('return grand?f95Label(grand):f126Title(b,c);','return c.groups.some(g=>g.arcane)?f126Title(b,c):grand?f95Label(grand):f126Title(b,c);')
rep("<div class=\"fg-tabs\">"+chr(36)+"{p192Btn('atlas','Browse Pure Formation Atlas')}"+chr(36)+"{p192Btn('reset','Reset selected team')}</div>","<div id=\"p286-arcane\"></div><div class=\"fg-tabs\">"+chr(36)+"{p192Btn('reset','Reset selected team')}</div>",2)
marker='const p274ClickBefore=f171Click;'
rep(marker,(root/'arc286.js').read_text(encoding='utf-8')+'\n'+marker)
css='#fg171 .p286-picker{display:grid;gap:6px;min-width:0}#fg171 .p286-filters{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,105px),1fr));gap:5px}#fg171 .p286-picker label{display:grid;gap:3px;font-size:11px;min-width:0}#fg171 .p286-picker select{width:100%;min-width:0;max-width:100%;min-height:40px;font-size:12px}#fg171 .p286-picker small{opacity:.8}'
rep('</html>','<style>'+css+'</style>\n</html>')
s=s.replace('v2.85','v2.86').replace("F171_VERSION='2.85","F171_VERSION='2.86")
actual=hashlib.sha256(s.encode()).hexdigest();assert actual=='628499cc114578c9fdb4882064959b549c80c58c16d6768c46fa36c071fcf1d1',actual
print(actual);p.write_text(s,encoding='utf-8')
