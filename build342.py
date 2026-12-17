from pathlib import Path
import hashlib, subprocess, sys, zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build341.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='caf5caaa39f4be39875c3f295c99e5a29deed603ad615654bad882a728ff1a8b'
s=old.decode('utf-8').replace('v3.41','v3.42').replace("F171_VERSION='3.41","F171_VERSION='3.42")
def replace(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a))
    s=s.replace(a,b)
# Shared color pool for Arena and Speed. All rates are conditional on a support roll.
replace('F185_SUPPORT=[0,0,15,15,15,15];','F185_SUPPORT=[0,0,18,20,22,24];\nconst R342_HYBRID=[0,0,0,0,3.8/20,5.1/22,6.6/24];\n// Greater support conversion conditional on a standard support remaining after the hybrid roll. Order: Umbral, Spectral, Astral.\nconst R342_GREATER={5:[1.2/16.9,.5/16.9,.8/16.9],6:[1.7/17.4,.7/17.4,1.2/17.4]};')
replace('[0,0,0,0,.09,.12,.15][t]','R342_HYBRID[t]',2)
replace('const r=f77Rand(g),umbral=p.tier===5?.12:.20,spectral=p.tier===5?.02:.04,astral=p.tier===5?.06:.10;','const r=f77Rand(g),[umbral,spectral,astral]=R342_GREATER[p.tier];')
replace('const x=f77Rand(r);if(x<(t===5?.12:.20))co=9;else if(x<(t===5?.14:.24))co=11;else if(x<(t===5?.20:.34))co=12;','const x=f77Rand(r),[umbral,spectral,astral]=R342_GREATER[t];if(x<umbral)co=9;else if(x<umbral+spectral)co=11;else if(x<umbral+spectral+astral)co=12;')
replace('const rates=t===5?[.12,.02,.06]:[.20,.04,.10];','const rates=R342_GREATER[t];')
replace('support retains a separate 15% share at Tier 3+. Actual base secondary odds per fresh recruit: 0/5/8.5/17/25.5/34%, before Rainbow replacement.','support shares by tier: 0/0/18/20/22/24%. Actual base secondary odds per fresh recruit: 0/5/8.2/16/23.4/30.4%, before Rainbow replacement. White, Black and Brown each: 6/5.4/4.8/4.6% at Tier 3–6. Pink, Olive and Casal each: 1.27/1.7/2.2% at Tier 4–6. Umbral: 1.2/1.7%; Astral: 0.8/1.2%; Spectral: 0.5/0.7% at Tier 5–6.')
new=s.encode('utf-8')
assert hashlib.sha256(new).hexdigest()=='fc097ab20359a5e034172d7de9fcccfd06853ea2abae029bf3a7cf7741d266e3'
print('ROOTED v3.42',hashlib.sha256(new).hexdigest())
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for item in sorted(out.iterdir()):
        if item.is_file() and item.suffix in ('.html','.mp3'):z.write(item,item.name)
