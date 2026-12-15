"""v2.42: typed damage, resistance and penetration for Pure and Speed."""
from pathlib import Path
import hashlib,sys,subprocess
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve(); archive=Path(sys.argv[2]).resolve()
proto='--prototype' in sys.argv
if '--local' not in sys.argv: subprocess.run([sys.executable,str(root/'build241.py'),str(out),str(archive)]+(['--prototype'] if proto else []),check=True)
p=out/'index.html';s=p.read_text()
assert hashlib.sha256(s.encode()).hexdigest()==('e3adc8b4bb0ddf58f461aa8bae5b07a4995a78eed627f2cc7846e89ee42e70df' if proto else '7c4de7ad4aa395231858010113d9372ac5721355d31397d0b2c4753e27f89a1e')
s=s.replace('v2.41','v2.42').replace("F171_VERSION='2.41","F171_VERSION='2.42")
a=s.index('<script type="text/plain" id="f190-pure-engine">');b=s.index('</script>',a);j=s[a:b]
def rep(o,n):
 global j
 assert j.count(o)==1,(o,j.count(o));j=j.replace(o,n)
rep('function p241Corner(u){', '''// Shape typing is independent of color and permanent resistance is separate from shields.
const P242_RULES={res:[16,28,40],pen:[.12,.22,.32],colorRes:[6,10,14],colorPen:[.05,.08,.10]};
function p242Native(u){return [1,4,5,8,9].includes(p241Corner(u))?'physical':'magic';}
function p242Special(u){return [6,11].includes(u.co)?'magic':[7,9].includes(u.co)?'physical':null;}
function p242Mix(u,team=u.f148Team||[]){const special=p242Special(u);if(special)return special==='physical'?1:0;if(u.co===12)return .5;if(u.co!==8)return p242Native(u)==='physical'?1:0;let p=0,w=0;for(const x of team){if(x===u||x.co===8||x.h!==undefined&&x.h<=0)continue;const rate=p214Weight(team,u,x);if(!rate)continue;p+=rate*p242Mix(x,[]);w+=rate;}return w?p/w:.5;}
function p242Type(u,team){const p=p242Mix(u,team);return p===1?'physical':p===0?'magic':'mixed';}
function p242Resistance(u,type){return (p241Corner(u)%2===0&&p242Native(u)===type?p241Tier(u,P242_RULES.res):0)+(p242Special(u)===type?p241Tier(u,P242_RULES.colorRes):u.co===12?p241Tier(u,P242_RULES.colorRes)*.5:0);}
function p242Pen(u,type=p242Native(u)){return Math.min(.50,(p241Corner(u)%2===1&&p242Native(u)===type?p241Tier(u,P242_RULES.pen):0)+(p242Special(u)===type?p241Tier(u,P242_RULES.colorPen):u.co===12?p241Tier(u,P242_RULES.colorPen)*.5:0));}
function p242Mitigation(u,v){const p=p242Mix(u),physical=p242Resistance(v,'physical'),magic=p242Resistance(v,'magic'),pp=p242Pen(u,'physical'),mp=p242Pen(u,'magic');return {type:p242Type(u),res:p*physical+(1-p)*magic,pen:p*pp+(1-p)*mp,mult:p*100/(100+physical*(1-pp))+(1-p)*100/(100+magic*(1-mp)),physicalShare:p};}
function p242Label(u){const type=p242Type(u),a=p242Resistance(u,'physical'),m=p242Resistance(u,'magic'),p=p242Pen(u,'physical'),q=p242Pen(u,'magic');return (type==='physical'?'Physical':type==='magic'?'Magic':'Mixed')+' damage'+(a?' · '+a+' armor':'')+(m?' · '+m+' MR':'')+(p&&type!=='magic'?' · '+Math.round(p*100)+'% physical pen':'')+(q&&type!=='physical'?' · '+Math.round(q*100)+'% magic pen':'');}
function p242Guide(){return '<p><b>Physical / magic:</b> Circle, Pentagon, Ninja Star deal physical damage; Triangle and Bolt deal magic damage. Odd shapes penetrate their native resistance; Moon, Hexagon and Star gain magic resistance, Square and Octagon gain physical armor. Even shapes normally attack with their defense type. White/Spectral specialize in magic; Black/Umbral in physical; Astral splits evenly. Brown borrows its damage mix from living nearby non-Brown allies (50/50 without links). Color specialization adds 6/10/14 resistance and 5/8/10% penetration; Astral receives half in each. Shape Normal / Gold / Platinum: '+P242_RULES.res.join(' / ')+' resistance, '+P242_RULES.pen.map(x=>Math.round(x*100)+'%').join(' / ')+' penetration. Each damage type uses 100 / (100 + effective resistance). Shield absorbs either after resistance; existing shield bypass is separate. Retaliation and collateral use the source type. Power estimates assume a mixed enemy.</p>';}
function p241Corner(u){''')
# Apply typed mitigation after offensive/defensive modifiers but BEFORE the opening shield wrapper.
rep('return f148Damage(u,v,f97DamageBase148(u,v,raw*(1+boost),kind,q),kind,q)}','const r=f148Damage(u,v,f97DamageBase148(u,v,raw*(1+boost),kind,q),kind,q),m=p242Mitigation(u,v);r.amount*=m.mult;if(m.res>0&&r.amount>0)r.labels.push(m.type===\'physical\'?\'ARMOR RESIST\':m.type===\'magic\'?\'MAGIC RESIST\':\'MIXED RESIST\');return r}')
# Counter damage uses the defender as the damage source, before lifesteal offset.
rep('retaliation=(v.a*','retaliation=p242Mitigation(v,u).mult*(v.a*')
# Snapshot metadata keeps both permanent resistance types distinct from shield.
rep('return {id,sh,co,n,a,h,max,armor,lv,stack,startStack,tauntShield,...','return {id,sh,co,n,a,h,max,armor,lv,stack,startStack,tauntShield,damageType:p242Type(u),physicalArmor:p242Resistance(u,\'physical\'),magicResistance:p242Resistance(u,\'magic\'),penetration:p242Pen(u),physicalShare:p242Mix(u),physicalPen:p242Pen(u,\'physical\'),magicPen:p242Pen(u,\'magic\'),...')
rep("const event={kind:'attack',shapeFX,side:turn,", "const event={kind:'attack',shapeFX,damageType:p242Type(u),counterType:p242Type(v),resistance:p242Mitigation(u,v),side:turn,")
# Neutral estimate: probability of matching enemy type 1/2, resistance specialist prevalence 1/2.
rep('roles+=damage-a*p209DPS(u);const sa=', 'roles+=damage-a*p209DPS(u);const resist=p242Resistance(u,\'physical\')+p242Resistance(u,\'magic\'),mix=p242Mix(u,b),pen=mix*p242Pen(u,\'physical\')+(1-mix)*p242Pen(u,\'magic\'),typical=P242_RULES.res[1];roles+=hp*resist*.004+damage*.25*(100/(100+typical*(1-pen))-100/(100+typical));const sa=')
rep("${P241_DESC[p241Corner(u)].join(' — ')} ·", "${P241_DESC[p241Corner(u)].join(' — ')} · <b>${p242Label(u)}</b> ·")
rep('<h3>Shape identities · Normal / Gold / Platinum</h3>', '<h3>Damage types &amp; resistance</h3>${p242Guide()}<h3>Shape identities · Normal / Gold / Platinum</h3>')
# Rename old shield labels in Formations UI; do not alter underlying armor field or RPG inventory.
for o,n in [('Armor absorbs damage before HP except armor bypass.','Shield absorbs damage before HP except shield bypass.'),('Armor absorbs damage before health.','Shield absorbs damage before health.'),('Opening armor:','Opening shield:'),('Pure · opening attack armor','Pure · opening attack shield'),('independently of permanent armor.','independently of other shields.'),('Nearby opening armor','Nearby opening shield'),('opening HP and armor persist','opening HP and shield persist'),('Armor ${fmt(v.armor)}','Shield ${fmt(v.armor)}'),("'Formation ATK','HP','Armor'","'Formation ATK','HP','Shield'"),("'Recruit','HP','Armor'","'Recruit','HP','Shield'"),("'Recruit','ATK','HP','Armor'","'Recruit','ATK','HP','Shield'"),("['Armor bypass'","['Shield bypass'"),("[b.armor,'armor']","[b.armor,'shield']"),('ARMOR FRACTURE','SHIELD FRACTURE'),('OPENING ARMOR','OPENING SHIELD'),("'Armor Fracture'","'Shield Fracture'"),('armor bypass on direct hits','shield bypass on direct hits')]:j=j.replace(o,n)
s=s[:a]+j+s[b:]
old='<details><summary>Shape abilities · Normal / Gold / Platinum</summary>'
assert s.count(old)==1
s=s.replace(old,'<details><summary>Physical / magic &amp; resistance</summary>${p242Guide()}</details>'+old)
# Speed has no lengthy visible tooltip in draft: concise native title, guide in menu.
old='title="${esc(name(u))}"';assert s.count(old)==1,s.count(old)
s=s.replace(old,'title="${esc(name(u)+\' · \'+p242Label(u))}"')
s=s.replace('Nearby opening armor','Nearby opening shield').replace('5% opening armor','5% opening shield')
actual=hashlib.sha256(s.encode()).hexdigest(); expected='923ec423c39dd5c329525880bfe14851e4a91ae232d04966a8fe1f46cbb7ecb3' if proto else '1342b8836eb44fab203c9a4102445c23853fb28c6ce255f25f268779f21bb42e'
if '--record' not in sys.argv:assert actual==expected,actual
p.write_text(s);print('ROOTED v2.42 verified',actual)
