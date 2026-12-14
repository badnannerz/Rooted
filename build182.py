from pathlib import Path
import sys, subprocess, hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v181' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build181.py'),str(out),str(archive)],check=True)
p=out/'index.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='1dc0dc67469984b286e4292b35205145aebab23958a77feb8e2d6d71a6a22f92'
s=p.read_text(encoding='utf-8')
def change(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
change('v1.81','v1.82')
change("F171_VERSION='1.81'","F171_VERSION='1.82'")
change('2.5/1.15/3-.18,.75,(2.5/1.15-1)*lv',' .60,.75,1.10*lv')
change(',.09,0,.50*lv,0,0,0,0,0,.08,0,0]',',.11,0,.42*lv,0,0,0,0,0,.08,0,0]')
change('54.46%','60%')
change('9% splash','11% splash')
change('117.39% / 234.78% / 352.17%','110% / 220% / 330%')
change('117.39% attack; 50% splash per neighbor (100% Gold / 150% Platinum)','110% attack; 42% splash per neighbor (84% Gold / 126% Platinum)')
change('Purple splash is 50 / 100 / 150%','Purple splash is 42 / 84 / 126%')
change('Standardized maximum native attack budget before defenses: primary 150% / 300% / 450% of pre-color ATK, secondary 250% / 500% / 750% including the secondary +15% ATK multiplier.','Maximum native attack budget before defenses: primary 150% / 300% / 450% of pre-color ATK; Orange 250% / 500% / 750%, Green 282.9% / 565.8% / 848.7%, Purple 223.1% / 446.2% / 669.3%, including the secondary +15% ATK multiplier.')
p.write_text(s,encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='7388d03d72e44897d7574b3cc87c4286a0f6871cf220b2b35b178786299afde2','Unexpected release HTML hash'
print('ROOTED v1.82',hashlib.sha256(p.read_bytes()).hexdigest())
