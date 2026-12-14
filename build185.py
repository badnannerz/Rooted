from pathlib import Path
import sys, subprocess, hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v184' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build184.py'),str(out),str(archive)],check=True)
p=out/'index.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='745612633638a9f9ca1aefd57a6c58125e973265f207d5e8b14883e3a80f0e52'
s=p.read_text(encoding='utf-8')
def change(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
change('v1.84','v1.85')
change("F171_VERSION='1.84'","F171_VERSION='1.85'")
change('// Base color targets include one guaranteed secondary on a full Tier 2+ refresh.','// v1.85: secondary chance conditional on primary/secondary pool; support odds unchanged.')
change('const F98_SHOP_WEIGHTS=[[100,0,0],[70,30,0],[55,30,15],[50,35,15],[45,40,15],[45,40,15]];','const F185_SECONDARY=[0,5,10,20,30,40],F185_SUPPORT=[0,0,15,15,15,15];\nconst F98_SHOP_WEIGHTS=F185_SECONDARY.map((v,i)=>{const support=F185_SUPPORT[i],secondary=(100-support)*v/100;return [100-support-secondary,secondary,support]});')
change('function f98ShopColor(g,t,guaranteed){const [a,b]=F98_SHOP_WEIGHTS[t-1],slots=F102_SLOTS[t],adjust=guaranteed?slots/(slots-1):1,primary=a*adjust,secondary=guaranteed?(b*slots-100)/(slots-1):b,r=f77Rand(g)*100;const pool=r<primary?F98_COLOR_GROUPS[0]:r<primary+secondary?F98_COLOR_GROUPS[1]:F98_COLOR_GROUPS[2];return pool[Math.floor(f77Rand(g)*pool.length)]}','function f98ShopColor(g,t){const [primary,secondary]=F98_SHOP_WEIGHTS[t-1],r=f77Rand(g)*100;const pool=r<primary?F98_COLOR_GROUPS[0]:r<primary+secondary?F98_COLOR_GROUPS[1]:F98_COLOR_GROUPS[2];return pool[Math.floor(f77Rand(g)*pool.length)]}')
change(',guaranteed=p.tier>=2,needsSecondary=guaranteed&&!kept.some(u=>F98_COLOR_GROUPS[1].includes(u.co)),fresh=',',fresh=')
change('f98ShopColor(g,p.tier,guaranteed)','f98ShopColor(g,p.tier)')
change('let reserved=-1;if(needsSecondary&&fresh.length){reserved=Math.floor(f77Rand(g)*fresh.length);fresh[reserved].co=F98_COLOR_GROUPS[1][Math.floor(f77Rand(g)*3)]}','')
change('// Independent rarity rolls, applied to ONE shared slot. Protect the guaranteed secondary when possible.','// Independent rarity rolls, applied to ONE uniformly selected fresh slot.')
change('const candidates=fresh.filter((u,i)=>i!==reserved),u=(candidates.length?candidates:fresh)[Math.floor(f77Rand(g)*(candidates.length||fresh.length))];','const u=fresh[Math.floor(f77Rand(g)*fresh.length)];')
change('Base full-shop color targets before rare replacements (primary / secondary / support): T1 100/0/0%, T2 70/30/0%, T3 55/30/15%, T4 50/35/15%, T5–6 45/40/15%,','Secondary chance within the primary/secondary pool: 0/5/10/20/30/40% from Tier 1–6. Base per-recruit odds before rare replacements (primary / secondary / support): T1 100/0/0%, T2 95/5/0%, T3 76.5/8.5/15%, T4 68/17/15%, T5 59.5/25.5/15%, T6 51/34/15%,')
change('Tier 2+ guarantees a secondary on full refresh.','Each fresh recruit rolls independently; no secondary is guaranteed.')
change("['Tier','New numbers','Slots','New shape','Upgrade to next']","['Tier','New numbers','Slots','New shape','Upgrade to next','Secondary odds*']")
change("F102_UP[t]||'—']))+`<p>Earlier numbers and shapes remain available.","F102_UP[t]||'—',F185_SECONDARY[t-1]+'%']))+`<p>*Among primary/secondary rolls; support retains a separate 15% share at Tier 3+. Actual base secondary odds per fresh recruit: 0/5/8.5/17/25.5/34%, before Rainbow replacement. No guaranteed secondary. Earlier numbers and shapes remain available.")
p.write_text(s,encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='a1db53ee648222bdac11e718e85e293898c08ebe5f31907bc8407830b71edf65','Unexpected release HTML hash'
print('ROOTED v1.85',hashlib.sha256(p.read_bytes()).hexdigest())
