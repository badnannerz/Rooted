from pathlib import Path
import sys, subprocess, hashlib, re
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v187' not in sys.argv: subprocess.run([sys.executable,str(root/'build187.py'),str(out),str(archive)],check=True)
p=out/'pure.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='9593d87c0824bdbfc5935ea2480fcdbe530e7e9f3afa7a012c99c91815e25e38'
s=p.read_text(encoding='utf-8')
def change(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
change('v1.87 Pure','v1.88 Pure')
change("F171_VERSION='1.87 Pure'","F171_VERSION='1.88 Pure'")
change('ROOTED PURE · v1.87 prototype','ROOTED PURE · v1.88 prototype')
change('f110FusionCompatible=us=>us.length>0&&us.every(u=>u&&u.sh===us[0].sh&&u.co===us[0].co&&u.lv===us[0].lv);','f110FusionCompatible=us=>us.length>0&&us.every(u=>u&&u.sh===us[0].sh&&u.lv===us[0].lv)&&new Set(us.filter(u=>u.co!==10).map(u=>u.co)).size<=1;')
change("f100FusionRule=()=> 'IDENTICAL';","f100FusionRule=us=>us.some(u=>u.co===10)&&us.some(u=>u.co!==10)?'WILDCARD':'IDENTICAL';")
change('function p187Matches(b,u){return b.filter(x=>p187Key(x)===p187Key(u)).length;}','function p187Matches(b,u){const counts=new Map();let wild=0;for(const x of b){if(x.sh!==u.sh||x.lv!==u.lv)continue;if(x.co===10)wild++;else counts.set(x.co,(counts.get(x.co)||0)+1);}return wild+(u.co===10?Math.max(0,...counts.values()):counts.get(u.co)||0);}')
change('const owned=p187Matches(p.board,u),stock=p187Matches(p.shop,u)+(p.held&&p187Key(p.held)===p187Key(u)?1:0);','const owned=p187Matches(p.board,u),stock=p187Matches([...p.shop,...(p.held?[p.held]:[])],u);')
change('for(const u of candidates){const owned=p187Matches','for(const u of candidates){if(u.co===10&&candidates.some(x=>x.sh===u.sh&&x.lv===u.lv&&x.co!==10))continue;const owned=p187Matches')
change('u.sh===f.sh&&u.co===f.co&&(u.lv===f.lv||u.lv===1&&f.lv===2)','u.sh===f.sh&&(u.co===f.co||u.co===10||f.co===10)&&(u.lv===f.lv||u.lv===1&&f.lv===2)')
change('b.filter(x=>x.sh===u.sh&&x.co===u.co&&x.lv===u.lv).length>=3','p187Matches(b,u)>=3')
change('const fusionPotential=b=>{let s=0;for(let sh=0;sh<7;sh++)for(let co=0;co<13;co++)for(let lv=1;lv<=2;lv++){const n=b.filter(u=>u.sh===sh&&u.co===co&&u.lv===lv).length;if(n>=2)s+=(lv===1?17:49)+(n>=3?(lv===1?27:59):0)}return s*goal*(pressure?.65:1)};','const fusionPotential=b=>p188Potential(b)*goal*(pressure?.65:1);')
# Allocate each Rainbow at most once in the planner, even when several colors are possible.
marker="click('arcadeTravel36',fastArcade36);"
helper="""function p188Potential(b){let score=0;const buckets=new Map();for(const u of b){if(u.lv>=3)continue;const k=u.sh+','+u.lv;if(!buckets.has(k))buckets.set(k,{lv:u.lv,counts:new Map(),wild:0});const g=buckets.get(k);if(u.co===10)g.wild++;else g.counts.set(u.co,(g.counts.get(u.co)||0)+1);}for(const {lv,counts,wild} of buckets.values()){const reward=n=>n<2?0:(lv===1?17:49)+(n>=3?(lv===1?27:59):0),ns=[...counts.values(),0];let dp=Array(wild+1).fill(-Infinity);dp[0]=0;for(const n of ns){const next=Array(wild+1).fill(-Infinity);for(let used=0;used<=wild;used++)for(let w=0;w+used<=wild;w++)next[used+w]=Math.max(next[used+w],dp[used]+reward(n+w));dp=next;}score+=dp[wild];}return score;}
"""
assert s.count(marker)==1
s=s.replace(marker,helper+marker,1)
change('Three adjacent recruits of exactly the same shape, color and tier fuse automatically. Three Normal → Gold; three Gold → Platinum. Rainbow does not substitute.','Three adjacent recruits of the same shape and tier fuse if all non-Rainbow colors match. Three Normal → Gold; three Gold → Platinum. Rainbow substitutes for any color, including hybrids. One or two Rainbows adopt the matching non-Rainbow color; three Rainbows evolve into Rainbow.')
change('Three adjacent identical recruits of the same tier evolve.','Three adjacent matching shapes and tiers evolve when their non-Rainbow colors agree. Rainbow is the fusion wildcard.')
change('Three adjacent identical colors, shapes and evolution tiers fuse automatically.','Three adjacent matching shapes and evolution tiers fuse when their non-Rainbow colors match. Rainbow substitutes for any color.')
change('Match three identical shapes and colors to evolve.','Match three shapes, tiers and colors to evolve; Rainbow substitutes for color.')
change('save identical recruits for evolution.','save matching recruits and Rainbow wildcards for evolution.')
change('exact-match fusion.','matching-color fusion with Rainbow wildcards.')
change('Three adjacent identical shapes below Platinum fuse,','Three adjacent identical shapes and tiers with matching non-Rainbow colors below Platinum fuse,')
change('Three adjacent identical shapes of the same evolution instead fuse automatically.','Three adjacent identical shapes of the same tier with matching non-Rainbow colors instead fuse automatically.')
change('Match shape and fusion tier, including Rainbow','Match shape, tier and color; Rainbow substitutes for color')
change('Fusion is automatic when three adjacent party recruits share the same shape and tier;','Fusion is automatic when three adjacent party recruits share the same shape and tier and all non-Rainbow colors match;')
s,n=re.subn(r"const F80_FUSION_GUIDE='[^'\n]*';", "const F80_FUSION_GUIDE='Three adjacent recruits of the same shape and evolution tier fuse automatically when all non-Rainbow colors match. Rainbow substitutes for any color, including hybrids. One or two Rainbows adopt the non-Rainbow color; three Rainbows evolve into Rainbow. Three Normal make Gold; three Gold make Platinum. Platinum is final. No population calculation.';",s,count=1)
assert n==1
p.write_text(s,encoding='utf-8')
print('Pure v1.88',hashlib.sha256(p.read_bytes()).hexdigest())
# Both rulesets: equipment is the only source of taunt. Keep all other Black abilities.
for filename in ('index.html','pure.html'):
 p=out/filename
 s=p.read_text(encoding='utf-8')
 if filename=='index.html':
  change('v1.85','v1.88')
  change("F171_VERSION='1.85'","F171_VERSION='1.88'")
  s=s.replace('>1.85<','>1.88<')
 for a,b in [
 ('const f113Taunt=u=>f133Black(u)||!!u.tauntShield','const f113Taunt=u=>!!u.tauntShield'),
 ("return f133Black(u)?'Innate taunt':u.tauntShield?'Taunt on':'Taunt off'","return u.tauntShield?'Taunt on':'Taunt off'"),
 ('if(!f133Black(u))u.tauntShield=!u.tauntShield','u.tauntShield=!u.tauntShield'),
 ("${f133Black(u)?' · inherent to this color.':'.'}",'.'),
 (' · Black tanks have innate taunt',' · All colors require a shield to taunt'),
 ('Native Black, Umbral and Astral taunt cannot be removed by equipment.','Any color can gain or lose taunt through this shield.'),
 ("${f133Black(u)?' (native taunt remains)':''}",''),
 ('Native taunt remains.','No color has innate taunt.'),
 ('Native taunt remains;','No color has innate taunt;'),
 ('Direct attacks target Black, Umbral, Astral and Gray Shield wearers first','Direct attacks target Gray Shield wearers first'),
 ('Black, Umbral, Astral and any Gray Shield wearer taunt first','Gray Shield wearers taunt first'),
 ('Taunting Black, Umbral, Astral and equipped recruits take direct targeting priority','Gray Shield wearers take direct targeting priority'),
 ('Black tanks draw direct attacks;','Gray Shield wearers draw direct attacks;'),
 ('Astral taunts but retains White retaliation immunity','Astral retains White retaliation immunity'),
 ('Tank · taunts direct attacks; retaliates','Tank · retaliates'),
 ('combines Black and Brown: taunts direct attacks, retaliates','combines Black and Brown: retaliates'),
 ('Black taunt, counterattack','Black counterattack'),
 ('follow-up direct-hit reduction; taunt.','follow-up direct-hit reduction.'),
 ('Bulwark link: taunts, retaliates','Bulwark link: retaliates'),
 ('Black taunts and protects','Black protects'),
 ('Astral taunts and heals','Astral heals'),
 ('Taunts, retaliates, reduces','Retaliates, reduces'),
 ('Black + Brown: taunt, retaliation','Black + Brown: retaliation'),
 ('White + Black: taunt overrides direct-target protection; heals','White + Black: heals')]:
  change(a,b)
 s=s.replace('No native taunt.','No innate taunt; Gray Shield optional.')
 p.write_text(s,encoding='utf-8')
 if filename=='index.html': assert hashlib.sha256(p.read_bytes()).hexdigest()=='98a65b01e3c0a6859b5cd71e85f1b49d44cdfa0abdac8a9fe1e19450771c97e3'
 print(filename,hashlib.sha256(p.read_bytes()).hexdigest())
# Pure only: use the recruit silhouette as a vertical HP gauge in combat.
for filename in ('pure.html',):
 p=out/filename
 s=p.read_text(encoding='utf-8')
 change('const {id,sh,co,n,a,h,armor,lv,stack,startStack,tauntShield}=u;return {id,sh,co,n,a,h,armor,lv,stack,startStack,tauntShield,','const {id,sh,co,n,a,h,max,armor,lv,stack,startStack,tauntShield}=u;return {id,sh,co,n,a,h,max,armor,lv,stack,startStack,tauntShield,')
 change('function f77Shape(u){const shape=', 'function f77Shape(u,combat=false){const shape=')
 change('${shape}</g><text x="24"', '${shape}</g><text x="24"') if False else None
 change('<g fill="${fill}" stroke="${u.lv===3?\'#c7f6ff\':u.lv===2?\'#ffe17a\':\'#ffffff55\'}" stroke-width="${u.lv>1?3:1}">${shape}</g>', '${combat&&Number.isFinite(u.max)&&u.max>0?f188HealthShape(u,shape,fill):`<g fill="${fill}" stroke="${u.lv===3?\'#c7f6ff\':u.lv===2?\'#ffe17a\':\'#ffffff55\'}" stroke-width="${u.lv>1?3:1}">${shape}</g>`}')
 change('${f77Shape(u)}${u.tauntShield?', '${f77Shape(u,combat)}${u.tauntShield?')
 change('${f77Shape(u)}${u.lv>1?`<span class="f80rank">','${f77Shape(u,combat)}${u.lv>1?`<span class="f80rank">')
 marker="click('arcadeTravel36',fastArcade36);"
 helper='''// Combat health is shown inside each shape, independent of armor or population.
let f188HealthId=0;
function f188HealthShape(u,shape,fill){
 const pct=Math.max(0,Math.min(1,u.h/u.max)),bounds=[[4,44],[2,43],[5,43],[6,42],[2,45],[2,46],[2,45.42]][u.sh]||[2,46],y=bounds[1]-(bounds[1]-bounds[0])*pct,id='f188hp'+(++f188HealthId),stroke=u.lv===3?'#c7f6ff':u.lv===2?'#ffe17a':'#ffffff55';
 return `<defs><clipPath id="${id}"><rect x="0" y="${y}" width="48" height="${48-y}"/></clipPath></defs>${u.tauntShield?`<g fill="none" stroke="#9ca3af" stroke-width="${u.lv>1?6:4}" stroke-linejoin="round">${shape}</g>`:''}<g fill="#171c28">${shape}</g><g fill="${fill}" clip-path="url(#${id})">${shape}</g><g fill="none" stroke="${stroke}" stroke-width="${u.lv>1?3:1}" stroke-linejoin="round">${shape}</g>`;
}
'''
 assert s.count(marker)==1
 s=s.replace(marker,helper+marker,1)
 # Preserve legibility of any combat label against the health fill.
 change('font-weight="bold">${f117Label(u)}</text>', 'font-weight="bold" ${combat?\'stroke="#101622" stroke-width="1.4" paint-order="stroke" fill="white"\':\'\'}>${f117Label(u)}</text>')
 # Avoid duplicate SVG fill attributes on the numeric label.
 change('fill="${u.co===6?\'#172334\':\'white\'}" font-size=', 'fill="${combat?\'white\':u.co===6?\'#172334\':\'white\'}" font-size=')
 change('paint-order="stroke" fill="white"','paint-order="stroke"')
 p.write_text(s,encoding='utf-8')
 expected={'pure.html':'1e92e0947ba26988c985393e2aef1d8b46f987ce45a29336fe11e3292fc46a03'}
 assert hashlib.sha256(p.read_bytes()).hexdigest()==expected[filename], 'Unexpected release HTML hash: '+filename
 print('Final',filename,hashlib.sha256(p.read_bytes()).hexdigest())
