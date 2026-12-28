from pathlib import Path
import argparse,hashlib,json,zipfile
BASE='edc210d9b7984309e20c84ea3abba684a8b3d3b76931a9c9c58f389d1b0754a2'
def patch(s):
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b)
    # Existing end/recovery, input restrictions and same-tick resolution stay unchanged.
    rep('parryBuffer:.05,parryStart:.085,parryEnd:.3483333333333333,parryRecovery:.6533333333333333','parryBuffer:.05,parryStart:0,parryEnd:.3483333333333333,parryRecovery:.6533333333333333')
    # Full analog walk speed at 70% of center-to-edge travel; preserve the 20% dead zone,
    # minimum/maximum speed and 5% quantization. Gesture thresholds remain unchanged.
    rep("function ktBladeMagnitude(f){const offset=Math.abs(f-.5);return offset<=.1?0:Math.sign(f-.5)*Math.round((.5+.75*(offset-.1)/.4)*20)/20}","function ktBladeMagnitude(f){const offset=Math.abs(f-.5),dir=Math.sign(f-.5);return offset<=.1?0:offset>=.35-1e-9?dir*1.25:dir*Math.min(1.20,Math.round((.5+.75*(offset-.1)/.25)*20)/20)}")
    rep("<b>Move:</b> Slide or hold.","<b>Move:</b> Slide or hold; full walk speed before the edge.")
    # Existing armorFlash is synchronized and lasts .24s: make the absorbed contact unmistakable.
    rep("x.save();x.translate(Math.round(a.x),base);x.scale(dir,1);","""if(a.armorFlash>0){const age=.24-a.armorFlash,fade=Math.max(0,a.armorFlash/.24),cx=a.x+dir*7,cy=base-36; x.save();x.globalAlpha=fade*.90;x.beginPath();x.arc(cx,cy,21+age*76,0,Math.PI*2);x.strokeStyle='#ffd26b';x.lineWidth=3;x.stroke();x.globalAlpha=fade*.8;x.beginPath();x.arc(cx,cy,17+age*72,0,Math.PI*2);x.strokeStyle='#fff4cf';x.lineWidth=2;x.stroke();for(let k=0;k<8;k++){const ang=k*Math.PI/4+.18,dist=22+age*92;const sx=cx+Math.cos(ang)*dist,sy=cy+Math.sin(ang)*dist;x.globalAlpha=fade*(k%2?.8:1);r(sx-2,sy-2,5,4,k%2?'#ffcf65':'#fff8df');r(sx-Math.cos(ang)*5-1,sy-Math.sin(ang)*5-1,3,2,'#e9a946')}x.restore()}
x.save();x.translate(Math.round(a.x),base);x.scale(dir,1);""")
    rep("if(a.flash>0){main=a.disarm>0?'#ffdb62':'#fff0ae';dark=a.disarm>0?'#ae6338':'#d74c48';light='#ffffff'}let walk=","if(a.flash>0){main=a.disarm>0?'#ffdb62':'#fff0ae';dark=a.disarm>0?'#ae6338':'#d74c48';light='#ffffff'}if(a.armorFlash>.16){main='#fff6cb';dark='#d29843';light='#ffffff'}let walk=")
    rep('<b>Parry:</b> Tap shield to deflect.','<b>Parry:</b> Tap shield to deflect instantly (20 active frames).')
    rep('const KT_BLADE_RULES="blade-charge-armor-ai-5";','const KT_BLADE_RULES="blade-instant-parry-6";')
    return s
def main():
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);p.add_argument('--archive',type=Path);a=p.parse_args()
    f=a.out/'index.html';old=f.read_bytes();assert hashlib.sha256(old).hexdigest()==BASE
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    new=patch(old.decode()).encode();f.write_bytes(new);sha=hashlib.sha256(new).hexdigest()
    for filename in ['arcade-blade-dash-status.json','arcade-pickle-local-status.json','arcade-blade-armor-status.json']:
        marker=a.out/filename
        if marker.exists():
            m=json.loads(marker.read_text());m['sha256']=sha;marker.write_text(json.dumps(m))
    (a.out/'arcade-blade-instant-parry-status.json').write_text(json.dumps({'feature':'blade-instant-parry-6','sha256':sha,'active_frames':20,'startup_frames':0,'idle_frame':40,'armor_impact_effect':True,'full_walk_displacement':.70}))
    if a.archive:
        with zipfile.ZipFile(a.archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            for p in sorted(a.out.iterdir()):
                if p.is_file() and p.suffix in ('.html','.mp3'):z.write(p,p.name)
    assert hashes=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    print('Blade instant parry SHA',sha,'unchanged audio assets',len(hashes))
if __name__=='__main__':main()
