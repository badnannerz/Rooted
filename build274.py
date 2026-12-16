from pathlib import Path
import hashlib,sys,subprocess
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build273.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='e775e1ca49837e857b466344de0fbf6faab43993be191f744fbb6c9b6882d977'
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
rep('return (!f.only||p273Fav.has(k))','return p274Matches(k)&&(!f.only||p273Fav.has(k))')
rep('${f171Art(b)}<p><b>Anchor:</b>','${p274Entry(k)}${f171Art(b)}<p><b>Anchor:</b>')
marker='</script><script>\n(()=>{const pure=new URL(location.href)'
rep(marker,(root/'collection274.js').read_text()+'\n'+marker)
rep('function p245Art(u,shape)', 'function p274Sun(){const pt=(a,r)=>`${(24+r*Math.cos(a)).toFixed(2)} ${(24+r*Math.sin(a)).toFixed(2)}`;const a=-Math.PI/2;let d="M"+pt(a,22);for(let i=0;i<10;i++){const t=a+i*Math.PI/5;d+=" Q"+pt(t+Math.PI/10,8.5)+" "+pt(t+Math.PI/5,22);}return \'<path d="\'+d+\'Z"/>\';}\nfunction p245Art(u,shape)')
rep('p245Poly(9),p245Poly(10)][c]','p245Poly(9),p274Sun()][c]')
rep('</html>','<style>'+(root/'collection274.css').read_text()+'</style>\n</html>')
s=s.replace('v2.73','v2.74').replace("F171_VERSION='2.73","F171_VERSION='2.74")
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='346863854c3fc47a285cf2a3da6cbce42be31e24e5889e00b0569be2b6fc78ea',actual
print(actual);p.write_text(s,encoding='utf-8')
