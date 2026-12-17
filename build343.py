from pathlib import Path
import hashlib, subprocess, sys, zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build342.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='fc097ab20359a5e034172d7de9fcccfd06853ea2abae029bf3a7cf7741d266e3'
s=old.decode('utf-8').replace('v3.42','v3.43').replace("F171_VERSION='3.42","F171_VERSION='3.43")
def replace(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a))
    s=s.replace(a,b)
replace('function rank(x){let lv=1,need=100,remaining=x;while(remaining>=need){remaining-=need;lv++;need=100+25*(lv-1);}return {lv,remaining,need,title:', 'function rank(x){let lv=1,need=500,remaining=x;while(lv<50&&remaining>=need){remaining-=need;lv++;need=500+100*(lv-1);}const capped=lv===50;if(capped){remaining=1;need=1;}return {lv,remaining,need,capped,title:')
replace('${r.remaining} / ${r.need} XP to level ${r.lv+1}', "${r.capped?'Maximum level reached · Formation Legend':`${r.remaining.toLocaleString()} / ${r.need.toLocaleString()} XP to level ${r.lv+1}`}" )
replace('${num(n.remaining)} / ${num(n.need)} XP to Lv ${n.lv+1} · ${num(n.x)} total XP', "${n.capped?'Maximum level reached':`${num(n.remaining)} / ${num(n.need)} XP to Lv ${n.lv+1}`} · ${num(n.x)} total XP")
replace('window.run309Career=()=>{const {x,r}=summary();return {x,...r}};', 'window.run309Career=()=>{const {x,r}=summary();return {x,...r}};window.run343CareerRank=rank;')
replace('if(v.round!==c.round){c.round=v.round;c.roundStart=before||now;}', 'for(const k of [\'start\',\'roundStart\'])if(c[k]&&Number.isFinite(c[k].x)&&window.run343CareerRank)c[k]={...c[k],...window.run343CareerRank(c[k].x)};if(v.round!==c.round){c.round=v.round;c.roundStart=before||now;}')
replace('XP is cosmetic only. Earn it from real Arena and Speed battles,', 'Career levels are cosmetic, capped at 50, and require progressively more XP. Your total XP is retained. Earn XP from real Arena and Speed battles,')
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='874d97189727edb75349cbfe6a169553c945a7d761d7944d0c28d2d5145c029e'
print('ROOTED v3.43',hashlib.sha256(new).hexdigest())
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for item in sorted(out.iterdir()):
        if item.is_file() and item.suffix in ('.html','.mp3'):z.write(item,item.name)
