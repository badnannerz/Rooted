from pathlib import Path
import hashlib,sys,subprocess
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build261.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text();assert hashlib.sha256(s.encode()).hexdigest()=='03896569e5eb56fc5dd11266e46e3f42652cd7cb0eb47efa50bebf182602cdc5'
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b)
rep('function p253CounterAura(b,u){return p256Benefit(b,u,P256_COUNTER,p256Black);}', '''// Casal copies native support powers, never borrowed powers. Existing offensive Echo is unchanged.
function p262Copy(u,b,fn){if(u.co!==21)return 0;return Math.max(0,...(b||[]).map(x=>x!==u&&p260Live(x)?fn(x)*.8*p214Weight(b,u,x):0));}
function p262Support(u,b){const white=x=>p256White(x),black=x=>p256Black(x);return {vamp:p262Copy(u,b,x=>p256Personal(x,P256_VAMP,white)*(x.co===19?1.15:1)),guard:p262Copy(u,b,x=>p256Personal(x,P256_GUARD,white)),counter:p262Copy(u,b,x=>p256Personal(x,P256_COUNTER,black)),wound:p262Copy(u,b,x=>Math.max(p256Personal(x,P256_WOUND,black),x.co===20?[0,.25,.35,.45][x.lv]:0)),reprisal:p262Copy(u,b,x=>x.co===12?P258_REPRISAL[x.lv]:0),mercy:p262Copy(u,b,x=>x.co===12?f153Mercy(x):0),link:p262Copy(u,b,x=>f133Brown(x)?f110Role(x).link:0)};}
function p253CounterAura(b,u){return Math.max(p256Benefit(b,u,P256_COUNTER,p256Black),p262Support(u,b).counter);}''')
rep('return p256Benefit(b,u,P258_REPRISAL,x=>x.co===12?1:0);','return Math.max(p256Benefit(b,u,P258_REPRISAL,x=>x.co===12?1:0),p262Support(u,b).reprisal);')
rep('return p256Benefit(b,u,P256_WOUND,p256Black);','return Math.max(p256Benefit(b,u,P256_WOUND,p256Black),p262Support(u,b).wound);')
rep('return Math.max(p256Benefit(b,u,P256_GUARD,p256White),p241Retaliation(b,u));','return Math.max(p256Benefit(b,u,P256_GUARD,p256White),p241Retaliation(b,u),p262Support(u,b).guard);')
rep('const native=p256Benefit(b,u,P256_VAMP,x=>p256White(x)*(x.co===19?1.15:1));','const native=Math.max(p256Benefit(b,u,P256_VAMP,x=>p256White(x)*(x.co===19?1.15:1)),p262Support(u,b).vamp);')
rep('r.amount*=m.mult;if(p245Flip(v)', 'if(u.co===21&&kind===\'splash\'){if(m.res>0)r.labels.push("CONDUIT RESISTANCE BYPASS");}else r.amount*=m.mult;if(p245Flip(v)')
rep('if(m.res>0&&r.amount>0)r.labels.push(m.type', 'if(m.res>0&&r.amount>0&&!(u.co===21&&kind===\'splash\'))r.labels.push(m.type')
rep('const x=p260Casal(u,b);return {...base,splash:base.splash+x.splash,heal:base.heal+x.heal,counter:base.counter+x.counter,','const x=p260Casal(u,b),p=p262Support(u,b);return {...base,splash:base.splash+x.splash+.80*(p.vamp+p.wound+p.counter*.5+p.guard*.5+p.link),heal:base.heal+x.heal,counter:base.counter+x.counter,')
rep('p261Citadel(u,lost,reactive);if(u.co===12&&lost>0)', '''p261Citadel(u,lost,reactive);if(lost>0){const team=boards[u.battleSide],enemies=boards[1-u.battleSide].filter(x=>x.h>0);for(const x of team){if(x===u||x.co!==21||x.h<=0)continue;const rate=p262Support(x,team).mercy*p214Weight(team,x,u);if(rate>0)p261Heal(x,lost*rate,enemies,reactive);}}if(u.co===12&&lost>0)''')
rep('roles+=a*(echo.splash*1.2+echo.heal*.6+echo.counter*.5)*p209DPS(u);','const p=p262Support(u,b);roles+=a*(echo.splash*1.35+echo.heal*.6+echo.counter*.5+.96*(p.vamp+p.wound+p.counter*.5+p.guard*.5+p.link)+p.mercy*.4)*p209DPS(u);')
rep('Offensive Brown hybrid: converts a portion of living neighbors’ native attack powers into splash; borrows a little healing and counterattack power. No innate taunt.','Conduit: retains ordinary offensive color Echo; copies 80% of living support neighbors’ personal vampirism, retaliation protection, counter, wounds and Reprisal before positional weighting. Borrows Astral reactive healing and Menagerie power; converts 80% of a weighted support-power budget into extra splash. Splash ignores armor and magic resistance, not shields or damage guards. No innate taunt.')
rep('["Echo splash cap",f171Pct(1.20*l)]','["Offensive Echo splash cap",f171Pct(1.38*l)],["Support inheritance before position weighting","80% of donor personal ability; strongest per ability"],["Splash resistance bypass","Physical and magic; shields and guards remain"]')
s=s.replace('v2.61','v2.62').replace("F171_VERSION='2.61","F171_VERSION='2.62")
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='cf125f8d759eac8c5baa4e005eccd7c9f4d4d67fc07bf28f272ca025b9ffff77',actual
p.write_text(s);print(actual)
