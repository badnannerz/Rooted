from pathlib import Path
import sys, subprocess, hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v183' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build183.py'),str(out),str(archive)],check=True)
p=out/'index.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='555fab9e98ff97df44dadab400032bd15c9811365b3f22bfdcdb215cbcc260bf'
s=p.read_text(encoding='utf-8')
def change(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
change('v1.83','v1.84')
change("F171_VERSION='1.83'","F171_VERSION='1.84'")
change('Tap to cycle evolution" title="${F171_TIERS[u.lv]} → ${F171_TIERS[u.lv%3+1]}"','Tap to cycle evolution. Hold to toggle taunt. ${f184TauntLabel(u)}" title="${F171_TIERS[u.lv]} · ${f184TauntLabel(u)} · Hold to toggle shield"')
change("${preview?'disabled':''}>${f77Shape({...u,id:++f171ID})}</button>","${preview?'disabled':''}>${f184Shape({...u,id:++f171ID})}</button>")
change('${f77Shape({...u,id:++f171ID})}<small>${esc(F77_CO[u.co])}</small>','${f184Shape({...u,id:++f171ID})}<small>${esc(F77_CO[u.co])}</small>')
change('Tap a recruit: Normal → Gold → Platinum → Normal','Tap: cycle evolution · Hold ½ second: toggle taunt shield (grey outline) · Black tanks have innate taunt')
change('background:none;touch-action:manipulation}#fg175-live .fg177-recruit svg','background:none;touch-action:manipulation;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none}#fg175-live .fg177-recruit svg')
marker="click('arcadeTravel36',fastArcade36);"
assert s.count(marker)==1
s=s.replace(marker,(root/'taunt184.js').read_text(encoding='utf-8')+'\n'+marker,1)
p.write_text(s,encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='745612633638a9f9ca1aefd57a6c58125e973265f207d5e8b14883e3a80f0e52','Unexpected release HTML hash'
print('ROOTED v1.84',hashlib.sha256(p.read_bytes()).hexdigest())
