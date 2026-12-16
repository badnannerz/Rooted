"""ROOTED v2.58: Astral Reprisal, tapered personal and neighbor bonuses."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build257.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='06f8f31fad0ed01f38284391120339c21edc37c4870b1f8f60577e78fd5430f7'
a=s.index('<script type="text/plain" id="f190-pure-engine">');b=s.index('</script>',a);prefix,suffix=s[:a],s[b:];s=s[a:b]
def rep(o,n):
    global s
    assert s.count(o)==1,(o,s.count(o))
    s=s.replace(o,n)
rep('function p253CounterAura(b,u){return p256Benefit(b,u,P256_COUNTER,p256Black);}', '''function p253CounterAura(b,u){return p256Benefit(b,u,P256_COUNTER,p256Black);}
const P258_REPRISAL=[0,.25,.20,.10];
function p258Reprisal(b,u){return p256Benefit(b,u,P258_REPRISAL,x=>x.co===12?1:0);}
function p258Heal(v,team,enemies,damage){const h=Math.min(Math.max(0,v.stack*v.unitHP-v.h),damage*p258Reprisal(team,v)*(1-f148Pressure(v,enemies)));if(v.h<=0||!(h>1e-8))return null;v.h+=h;f117Refresh(v);return {id:v.id,heal:h,vampirism:true,reprisal:true};}''')
rep('const retaliation=baseRetaliation*(1+p253CounterBonus);','const retaliation=baseRetaliation*(1+p253CounterBonus+p258Reprisal(boards[1-turn],v));')
rep('if(rawCounter>0&&p253CounterBonus>0)','const reprisalHeal=p258Heal(v,boards[1-turn],live(turn),counter);if(reprisalHeal){support.push(reprisalHeal);labels.push("ASTRAL REPRISAL");}if(rawCounter>0&&p253CounterBonus>0)')
rep('wound:u.wound||0,retaliationProtection:', 'wound:u.wound||0,reprisal:p258Reprisal(b,u),retaliationProtection:')
rep('roles+=a*(f133Black(u)?r.counter:1)*p253CounterAura(b,u)*.5*f113TargetChance(u,b);','roles+=a*(f133Black(u)?r.counter:1)*(p253CounterAura(b,u)+p258Reprisal(b,u)*(1+.35*(1+p253CounterAura(b,u)+p258Reprisal(b,u))))*.5*f113TargetChance(u,b);')
rep('retaliation+=u.a*(f133Black(u)?r.counter:1)*(1+p253CounterAura(team,u))*(.22+.55*chance)*(1+(t.counter||0)/Math.max(1,u.a));','const reprisal=p258Reprisal(team,u),counterEstimate=u.a*(f133Black(u)?r.counter:1)*(1+p253CounterAura(team,u)+reprisal)*(.22+.55*chance)*(1+(t.counter||0)/Math.max(1,u.a));retaliation+=counterEstimate;support+=.35*counterEstimate*reprisal;')
rep("if(c===12)items.push(['Reactive healing per neighbor',f171Pct(f153Mercy(u))+' HP lost']);", "if(c===12)items.push(['Reactive healing per neighbor',f171Pct(f153Mercy(u))+' HP lost'],['Astral Reprisal extra retaliation / vampirism',f171Pct(P258_REPRISAL[l])+' / '+f171Pct(P258_REPRISAL[l])],['Neighbor Reprisal (full coverage)',f171Pct(P258_REPRISAL[l]*.5)+' / '+f171Pct(P258_REPRISAL[l]*.5)]);")
rep("F77_COLOR[12]='Astral · reduced Black and White powers plus reactive healing'", "F77_COLOR[12]='Astral · reduced Black and White powers, reactive healing and Reprisal'")
rep("+' once per battle.';}\nfunction p203Guide()", "+' once per battle.'+(u.co===12?' Astral Reprisal: '+f171Pct(P258_REPRISAL[u.lv])+' extra retaliation damage and vampirism on actual counter HP damage; half to neighbors at full coverage.':'');}\nfunction p203Guide()")
rep('Astral 50% of both. Existing direct/splash guards', 'Astral 50% of both, plus Reprisal: 25/20/10% extra retaliation and vampirism on actual counter HP damage (Normal/Gold/Platinum), half to neighbors at full coverage. Strongest Reprisal applies; additive with Black counter bonus. Wounds reduce Reprisal healing; it does not resurrect or restore lost population. Existing direct/splash guards')
s=prefix+s+suffix
s=s.replace('v2.57','v2.58').replace("F171_VERSION='2.57","F171_VERSION='2.58")
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='6a76ddfb90f87fd224c7348772b81da71d0d9bbb76dafdada0c5ced6ba0ddea3',actual
print('ROOTED v2.58',actual)
p.write_text(s,encoding='utf-8')
