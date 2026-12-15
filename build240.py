"""v2.40: Pure and Speed odd/offensive, even/defensive shape tradeoff."""
from pathlib import Path
import hashlib,sys,subprocess
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
proto='--prototype' in sys.argv
if '--local' not in sys.argv:
 subprocess.run([sys.executable,str(root/'build239.py'),str(out),str(archive)]+(['--prototype'] if proto else []),check=True)
p=out/'index.html';s=p.read_text()
assert hashlib.sha256(s.encode()).hexdigest()==('bf4b6d83b0e87db7fa63534d14562e4aa533606e36e4c7a23b9f23891ed33494' if proto else '28e4c403f215d16bb0f915e0b89af74b98a660d65f4bd0332601677ca891cdf8')
s=s.replace('v2.39','v2.40').replace("F171_VERSION='2.39","F171_VERSION='2.40")
a=s.index('<script type="text/plain" id="f190-pure-engine">');b=s.index('</script>',a);j=s[a:b]
def rep(o,n):
 global j
 assert j.count(o)==1,(o,j.count(o));j=j.replace(o,n)
# Apply after native shape scaling (including Speed's recursive extended shape calculation), exactly once.
rep("function p209DPS(u){return p213Shape(u,P209_ATK,F104_DPS,'atk');}","function p240Parity(u,kind){const odd=F83_CORNERS[u.sh]%2===1;return odd===(kind==='atk')?1.10:.90;}\nfunction p209DPS(u){return p213Shape(u,P209_ATK,F104_DPS,'atk')*p240Parity(u,'atk');}")
rep("f104HP=u=>p213Shape(u,P209_HP,F104_HP,'hp')","f104HP=u=>p213Shape(u,P209_HP,F104_HP,'hp')*p240Parity(u,'hp')")
rep('<h3>Shape formations · progression and recipes</h3>','<h3>Shape formations · progression and recipes</h3><p><b>Odd shapes · offense:</b> +10% damage, −10% HP. <b>Even shapes · defense:</b> −10% damage, +10% HP. Applied to the existing shape curve; attack cadence and aggro are unchanged.</p>')
rep('${F77_ABILITY[u.sh]} · ${f104Num(f104Rate(u)*100)}% damage per strike','${F77_ABILITY[u.sh]} · ${F83_CORNERS[u.sh]%2?\'Offense (+10% damage, −10% HP)\':\'Defense (−10% damage, +10% HP)\'} · ${f104Num(f104Rate(u)*100)}% damage per strike')
s=s[:a]+j+s[b:]
expected='74375940e32ec45672c9a463def4abfde2ab8bb50a74a5cf3241381d546ff44a' if proto else '830bcbbfdbd8c00dca7caa0c026d1658c87ad471ae1733c301fc58cba4c439be'
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual==expected,actual
p.write_text(s);print('ROOTED v2.40 verified',actual)
