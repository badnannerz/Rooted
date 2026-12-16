"""ROOTED v2.56: Black wounds/counters and White guard/vampirism."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build255.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='ac82c13e1804111a973062fb1b9ac7a3e9ed2072a58cd61940912c81f0381796'
a=s.index('<script type="text/plain" id="f190-pure-engine">'); b=s.index('</script>',a);j=s[a:b]
def rep(o,n,count=1):
    global j
    assert j.count(o)==count,(o[:160],j.count(o),count)
    j=j.replace(o,n)
def replacefunc(name,body):
    global j
    a=j.index('function '+name+'('); b=j.index('\n',a)
    j=j[:a]+body+j[b:]
rep('const P253_BLACK_COUNTER=[0,.25,.40,.60];\nfunction p253CounterAura(b,u){return Math.max(0,...b.map(x=>x!==u&&x.co===7&&(x.h===undefined||x.h>0)?(P253_BLACK_COUNTER[x.lv]||0)*p214Weight(b,x,u):0));}', '''const P256_COUNTER=[0,.50,.80,1.20],P256_WOUND=[0,.30,.45,.60],P256_GUARD=[0,.50,.75,1],P256_VAMP=[0,.20,.30,.40];
function p256Black(u){return u.co===7?1:[9,12].includes(u.co)?.5:0;}
function p256White(u){return u.co===6?1:u.co===11?.7:u.co===12?.5:0;}
function p256Personal(u,values,family){return (values[u.lv||1]||0)*family(u);}
function p256Neighbor(b,u,values,family){return Math.max(0,...(b||[]).map(x=>x!==u&&(x.h===undefined||x.h>0)?p256Personal(x,values,family)*.5*p214Weight(b,x,u):0));}
function p256Benefit(b,u,values,family){return Math.max(p256Personal(u,values,family),p256Neighbor(b,u,values,family));}
function p253CounterAura(b,u){return p256Benefit(b,u,P256_COUNTER,p256Black);}
function p256WoundRate(u,b=u.f148Team||[]){return p256Benefit(b,u,P256_WOUND,p256Black);}
function p256ApplyWound(source,target,lost){if(!source||!(lost>0))return false;const w=p256WoundRate(source);if(!w)return false;target.wound=Math.max(target.wound||0,w);return true;}
''')
replacefunc('f129Guard','function f129Guard(b,u){return p256Neighbor(b,u,P256_GUARD,p256White);}')
replacefunc('f130Protection','function f130Protection(b,u){return Math.max(p256Benefit(b,u,P256_GUARD,p256White),p241Retaliation(b,u));}')
replacefunc('p203White','function p203White(u){return p256Personal(u,P256_VAMP,p256White);}')
replacefunc('p203Aura','function p203Aura(u,b){const native=p256Benefit(b,u,P256_VAMP,p256White);return native+Math.min(p241Vamp(u,b),Math.max(0,.65-native));}')
rep('const hit=(u,d,pierce=0,kind="other",noCover=false)=>','const hit=(u,d,pierce=0,kind="other",noCover=false,source=null)=>')
rep('const lost=Math.max(0,old-Math.max(0,u.h));','const lost=Math.max(0,old-Math.max(0,u.h));p256ApplyWound(source,u,lost);')
rep('stillBorrow.pierce:0),"direct")','stillBorrow.pierce:0),"direct",false,u)')
rep('damage=hit(x,r.amount);','damage=hit(x,r.amount,0,"splash",false,u);')
rep('damage:hit(x,amount.amount),','damage:hit(x,amount.amount,0,"splash",false,u),')
rep('hit(u,rawCounter-vOffset):0','hit(u,rawCounter-vOffset,0,"retaliation",false,v):0')
rep('if(rawCounter>0&&p253CounterBonus>0)labels.push("BLACK COUNTER AURA");','if(rawCounter>0&&p253CounterBonus>0)labels.push("BLACK COUNTER");if(p256WoundRate(u)&&(damage>0||extra.some(x=>x.damage>0)))labels.push("BLACK WOUND");')
rep('retaliationProtection:f130Protection(b,u),','wound:u.wound||0,retaliationProtection:f130Protection(b,u),')
rep('if(b.length>1)roles+=damage*p203Aura(u,b)*.35;','roles+=damage*p203Aura(u,b)*.35;roles+=a*.4*p256Benefit(b,u,P256_GUARD,p256White)+damage*.18*p256WoundRate(u,b);')
rep('+a*.4*(P201_SELF[u.lv]||0)','')
rep('perks+=u.a*((p.wound||0)*.13','perks+=u.a*(Math.max(p.wound||0,p256WoundRate(u,team))*.13')
rep("if(f133Black(u))add('counter',2/n);","if(f133Black(u)){add('counter',2/n);add('wound',p256Personal(u,P256_WOUND,p256Black)*2/n);}if(f133White(u))add('counterResist',p256Personal(u,P256_GUARD,p256White)*2/n);")
rep('Grants neighbors ${pct(f153Guard(u))} retaliation damage reduction while alive, and ${pct(P253_BLACK_COUNTER[u.lv]||0)} extra outgoing retaliation at full coverage (strongest living aura).','Black: stronger counters and wounds; half-strength neighbor benefits.')
rep('Grants adjacent allies ${pct(f153Guard(u))} retaliation damage reduction while alive.','Grants half-strength Black-family counter and wound bonuses to neighbors.')
rep('adjacent retaliation guard ${pct(f153Guard(u))}','reduced hybrid support bonuses')
rep("if(c===7)items.push(['Neighbor outgoing retaliation bonus (full coverage)',f171Pct(P253_BLACK_COUNTER[l])]);if(f133White(u))items.push(['Adjacent lifesteal (Circle → Lightning Bolt)',f171Pct(p203White({...u,sh:F83_CORNERS.indexOf(1)}))+' → '+f171Pct(p203White({...u,sh:F83_CORNERS.indexOf(7)}))]);", "if(f133Black(u))items.push(['Personal extra retaliation',f171Pct(p256Personal(u,P256_COUNTER,p256Black))],['Personal healing reduction on HP damage',f171Pct(p256Personal(u,P256_WOUND,p256Black))],['Neighbor counter / wound (full coverage)',f171Pct(p256Personal(u,P256_COUNTER,p256Black)*.5)+' / '+f171Pct(p256Personal(u,P256_WOUND,p256Black)*.5)]);if(f133White(u))items.push(['Personal retaliation protection',f171Pct(p256Personal(u,P256_GUARD,p256White))],['Personal vampirism',f171Pct(p203White(u))],['Neighbor protection / vampirism (full coverage)',f171Pct(p256Personal(u,P256_GUARD,p256White)*.5)+' / '+f171Pct(p203White(u)*.5)]);")
rep(",['Adjacent retaliation reduction',f171Pct(f153Guard(u))],['Innate taunt','Always on'],['Own retaliation reduction',f171Pct(P201_SELF[l])]", ",['Innate taunt','Default on']")
rep("const p201EvolvedBefore=f110Evolved;f110Evolved=function(u){return (f133White(u)?p203WhiteText(u):p201EvolvedBefore(u))+(f133Black(u)?' Innate taunt · '+f171Pct(P201_SELF[u.lv])+' self retaliation reduction (minimum) · '+f171Pct(p203Splash(u))+' splash guard.':'');};", "const p201EvolvedBefore=f110Evolved;f110Evolved=function(u){return (f133White(u)?p203WhiteText(u):p201EvolvedBefore(u))+(f133Black(u)?' Innate taunt · extra retaliation '+f171Pct(p256Personal(u,P256_COUNTER,p256Black))+' · wound '+f171Pct(p256Personal(u,P256_WOUND,p256Black))+' healing reduction on HP damage · neighbors receive half at full coverage.':'');};")
replacefunc('p203WhiteText',"function p203WhiteText(u){return 'Personal retaliation protection '+f171Pct(p256Personal(u,P256_GUARD,p256White))+' and vampirism '+f171Pct(p203White(u))+' of actual HP damage; neighbors receive half at full coverage. Vampirism offsets retaliation first, then heals. Default taunt; direct guard '+f171Pct(p204Direct(u))+'; splash guard '+f171Pct(p204Splash(u))+'. Resurrection '+f171Pct(f122NativeRevive(u))+' once per battle.';}")
replacefunc('p203Guide',"function p203Guide(){return f171Card('Pure support identities','<p>Black: personal extra retaliation +50/80/120% and 30/45/60% healing reduction on enemies dealt HP damage. Wounds persist until cleansed or revival; strongest wound wins. White: personal retaliation protection 50/75/100% and vampirism 20/30/40%. Each grants half its personal bonuses to neighbors at full positional coverage. Strongest identical benefit wins, not the sum. Umbral inherits 50% of Black; Spectral 70% of White; Astral 50% of both. Existing direct/splash guards, resurrection, Brown sharing, reactive healing and default taunt remain. Vampirism first offsets retaliation, then repairs surviving HP; wounds reduce this budget. Corner-based opening armor exclusions remain.</p>');}")
rep('White and Black draw direct fire; Black protects the neighboring attackers. Guardian protection uses the strongest adjacent rate, not the sum. It ends on death, does not bridge gaps. Black-family tanks have their own retaliation protection, direct guard and splash guard.','White protects its own and neighboring attackers from retaliation; Black empowers outgoing counters and wounds. Strongest benefit wins; neighbor effects require a living source and fixed positions. Black-family tanks retain direct and splash guard.')
rep('Healing and buffs are normalized by shape speed. Adjacent retaliation protection ends when the guardian dies. Black, Umbral and Astral also have innate self-protection against retaliation; their separate direct and splash guards reduce incoming damage.','Neighbor auras end when their source dies. White-family retaliation protection and vampirism and Black-family counter damage and wounds follow the personal/half-neighbor rule. Direct and splash guards remain separate.')
rep('White-family vampirism, Black-family ally retaliation protection,','White-family vampirism and retaliation protection, Black-family counter damage and wounds,')
rep('Self-protection, taunt, resurrection, Menagerie, Prismatic Link and formation-specific effects retain their original rules.','Personal Black/White benefits are full strength; their neighbor benefits are half before position weighting. Taunt, resurrection, Menagerie, Prismatic Link and formation-specific effects retain their rules.')
rep('White vampirism has a shallow shape gradient: 55–50%, 125–120%, 200–190%; Spectral retains its 70% multiplier.','White personal vampirism is 20/30/40%, independent of corners; half to neighbors at full coverage.')
rep("F77_COLOR[6]='Vampirism · adjacent allies heal from damage; innate taunt and small-shape resistance';F77_COLOR[11]='Spectral · vampirism, innate taunt, Menagerie and buffs';F77_COLOR[12]='Astral · vampirism, innate taunt, retaliation protection and reactive healing';", "F77_COLOR[6]='White · retaliation protection and vampirism; half to neighbors';F77_COLOR[7]='Black · stronger counters and healing-reduction wounds; half to neighbors';F77_COLOR[9]='Umbral · reduced Black powers plus Menagerie';F77_COLOR[11]='Spectral · reduced White powers plus Menagerie';F77_COLOR[12]='Astral · reduced Black and White powers plus reactive healing';")
j+='\nF171_COLOR_TEXT[6]=F77_COLOR[6];F171_COLOR_TEXT[7]=F77_COLOR[7];F171_COLOR_TEXT[9]=F77_COLOR[9];F171_COLOR_TEXT[11]=F77_COLOR[11];F171_COLOR_TEXT[12]=F77_COLOR[12];\n'
s=s[:a]+j+s[b:]
s=s.replace('v2.55','v2.56').replace("F171_VERSION='2.55","F171_VERSION='2.56")
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='92aba52313c01d524316229196940b4cf13bf5a5aee2552238cb9e83d0e3b84f',actual
print('ROOTED v2.56',actual)
p.write_text(s,encoding='utf-8')
