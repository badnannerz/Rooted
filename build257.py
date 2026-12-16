from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build256.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='92aba52313c01d524316229196940b4cf13bf5a5aee2552238cb9e83d0e3b84f'
a=s.index('<script type="text/plain" id="f190-pure-engine">');b=s.index('</script>',a);prefix,suffix=s[:a],s[b:];s=s[a:b]
def rep(o,n):
    global s
    assert s.count(o)==1,(o,s.count(o))
    s=s.replace(o,n)
rep('function p256Black(u){return u.co===7?1:[9,12].includes(u.co)?.5:0;}','function p256Black(u){return u.co===7?1:u.co===9?.75:u.co===12?.5:0;}')
rep('umCounter:[0,.75,1.15,1.74]','umCounter:[0,.8625,1.3225,2.001]')
rep('umLink:[0,.40,.60,.75]','umLink:[0,.44,.66,.825]')
rep('Umbral inherits 50% of Black; Spectral 70% of White; Astral 50% of both.','Umbral inherits 75% of Black, with 10% stronger Menagerie sharing and 15% stronger native retaliation than v2.56; Spectral inherits 70% of White; Astral 50% of both.')
rep("F77_COLOR[9]='Umbral · reduced Black powers plus Menagerie'","F77_COLOR[9]='Umbral · 75% Black powers plus enhanced Menagerie and retaliation'")
s=prefix+s+suffix
s=s.replace('v2.56','v2.57').replace("F171_VERSION='2.56","F171_VERSION='2.57")
s=s.replace('native retaliation than v2.57','native retaliation than v2.56')
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='06f8f31fad0ed01f38284391120339c21edc37c4870b1f8f60577e78fd5430f7',actual
print('ROOTED v2.57',actual)
p.write_text(s,encoding='utf-8')
