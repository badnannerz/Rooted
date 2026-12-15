"""Build Speed Formations cabinet on the exact v2.19 release."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v219' not in sys.argv: subprocess.run([sys.executable,str(root/'build219.py'),str(out),str(archive)],check=True)
p=out/'index.html'; s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='4c0f76d8cdcb2db7c5ae005580ca6d6fd86d0bf3a6f9c1d108b76e3f2baa74b5'
s=s.replace('v2.19','v2.20').replace("F171_VERSION='2.19","F171_VERSION='2.20")
# Pure-only opt-in combat multipliers, regular Formations never sets either field.
a=s.index('<script type="text/plain" id="f190-pure-engine">'); b=s.index('</script>',a); pure=s[a:b]
old='fullA=(stats.a+b.a)*f112ColorAtk(u),max=(stats.h+b.h)*f104HP(u)*f112ColorHP(u)'
assert pure.count(old)==1
pure=pure.replace(old,old.replace('f112ColorAtk(u)','f112ColorAtk(u)*(u.speedBonus||1)').replace('f112ColorHP(u)','f112ColorHP(u)*(u.speedBonus||1)'))
old='armor:b.armor,next:f131Next(u,0)';assert pure.count(old)==1
pure=pure.replace(old,'armor:b.armor+max*(u.speedArmor||0),next:f131Next(u,0)')
# Scale shape-specific attack throughput and maximum HP only for tagged Speed units.
old="function p213Shape(u,table,base,kind){"
assert pure.count(old)==1
pure=pure.replace(old,"function p213Shape(u,table,base,kind){const v=p220NativeShape(u,table,base,kind);return u.speedMode?v*([null,[0,.62,.84,.96,1,1.04,1.08,1.12],[0,.48,.76,.93,1,1.04,1.08,1.12],[0,.38,.68,.90,1,1.04,1.08,1.12]][u.lv]?.[F83_CORNERS[u.sh]]||1):v;}function p220NativeShape(u,table,base,kind){")
s=s[:a]+pure+s[b:]
s=s.replace('</html>','<style>'+(root/'speed220.css').read_text()+'</style><script>'+(root/'speed220.js').read_text()+'</script>\n</html>')
expected='cab229e5b5f537803cd4d03df89d6b2d8c758cc58891d9faa99e649401181b9f'
if hashlib.sha256(s.encode()).hexdigest()!=expected: raise RuntimeError('v2.20 release hash mismatch')
p.write_text(s,encoding='utf-8'); print('ROOTED v2.20 verified',expected)
