from pathlib import Path
import sys,subprocess,hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v197' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build197.py'),str(out),str(archive)],check=True)
p=out/'index.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='8aabb978c420b8570cf288e0817eb533d32a7be38a16eac129a0325e79892acc'
s=p.read_text(encoding='utf-8')
marker='<script type="text/plain" id="f190-pure-engine">'
a,b=s.split(marker,1)
b,tail=b.split('</script>',1)
def change(old,new):
    global b
    assert b.count(old)==1,(old,b.count(old))
    b=b.replace(old,new,1)
change("['All different colors',3,(a,u)=>f148DistinctColors(u),1,0,0]","['All different colors',3,(a,u)=>b.length!==3&&f148DistinctColors(u),1,0,0]")
change('f87Split=(p,z,i)=>p186Split(p,z,i).filter(pair=>[1,4,5].includes(f121Mask(pair.scope))).map(pair=>{pair.forEach(p186Normalize);return pair;});','f87Split=(p,z,i)=>{const u=f87List(p,z)?.[i];if(u?.lv!==1)return [];return p186Split(p,z,i).filter(pair=>[1,4,5].includes(f121Mask(pair.scope))).map(pair=>{pair.forEach(p186Normalize);return pair;});};')
change('Merge or split shape and color for 1g each.','Merge shape and color for 1g each. Only Normal recruits can split eligible shapes or colors. Gold and Platinum can merge with their own tier but can never split, including hybrids. Evolution cannot be reversed.')
change('All tiers retain their color abilities.</p>','All tiers retain their color abilities. Gold and Platinum can merge with their own tier but can never split, including hybrid and Rainbow recruits.</p>')
change('<p>Choose attributes to divide. Unselected attributes and evolution stay the same. Each selected attribute costs 1g.</p>','<p>Normal recruits may split compatible shapes or colors. Gold and Platinum can never split. Each selected attribute costs 1g.</p>')
change('Gold and Platinum retain their tier when split; evolved non-hybrid colors may split into two same-color shapes.','Gold and Platinum may merge with their own tier, but cannot split by any method.')
change('Gold and Platinum preserve tier while splitting and merging.','Gold and Platinum preserve tier while merging and can never split.')
change('Chromatic Alliance (3–7 distinct colors): +3/4/6/9/12 ATK and +2/3/4/6/8 HP each.','Chromatic Alliance (disabled in Pure threes; 4–7 distinct colors in larger armies): +4/6/9/12 ATK and +3/4/6/8 HP each before Pure scaling.')
change('Alternatively, three or more adjacent distinct colors form a Chromatic Alliance (All different colors), adding attack and health with a capped bonus.','In larger Pure armies (4+ deployed), adjacent distinct colors may form a Chromatic Alliance (All different colors), adding attack and health with a capped bonus. Disabled for three deployed recruits.')
change("'3–7 distinct compatible colors; capped early-game reward.'","'4+ deployed recruits only; distinct compatible colors; capped early-game reward.'")
change("if(!opts.length)return f86Note('Need an even shape or composite color; gold and a free slot');","if(!opts.length)return f86Note(f87List(p,z)?.[i]?.lv>1?'Evolved recruits cannot split in Pure.':'Need an even shape or composite color; gold and a free slot');")
change('))*2.2;if(c===10)roles','))*2.2*p199BoostScale(u,b.length);if(c===10)roles')
change('))*1.4;if(k===12)support','))*1.4*p199BoostScale(u,n);if(k===12)support')
change('function f103Income(round,p){return Math.min(14+(p.tier===6?2:0),Math.min(10,3+round-1)+p.bonus+(p.tier===6?2:0))}','const P200_INCOME_CAP=[0,6,7,8,9,10,12];\nfunction f103Income(round,p){return Math.min(P200_INCOME_CAP[p.tier]??12,Math.min(10,round+2)+(p.bonus||0)+(p.tier===6?2:0))}')
change('rate:f110Role(m).link*f150Ability(donor.lv)','rate:f110Role(m).link*(b.length===3?p200Prism(donor.lv):f150Ability(donor.lv))')
change('Existing prices, income, and rare-color rules remain.','Recruitment prices and rare-color rules remain. Round income is capped by shop tier.')
change('It has fixed attack and health, and evolves only with two other Rainbow recruits of the same shape and tier.','It has fixed attack and health. Rainbow substitutes for a missing fusion color when shape and tier match; all other non-Rainbow colors must agree.')
change("click('arcadeTravel36',fastArcade36);",(root/'pure200.js').read_text(encoding='utf-8')+"click('arcadeTravel36',fastArcade36);")
s=(a+marker+b+'</script>'+tail).replace('v1.97','v2.00').replace("F171_VERSION='1.97","F171_VERSION='2.00")
p.write_text(s,encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='2511428296d91ad959d816a4579a4b6c259f0c7de485a5303c0847b6614652f6'
print('ROOTED v2.00',hashlib.sha256(p.read_bytes()).hexdigest())
