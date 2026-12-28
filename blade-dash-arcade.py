from pathlib import Path
import argparse,hashlib,json,zipfile
BASE='14a89c37d3ebf73d0c27d27d0bdc448d042613a4b166124055d2ad29b302cb92'
def patch(s):
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b)
    rep('speed:43.5,reach:86','speed:43.5,dashFrames:30,dashStep:1.5,reach:86')
    rep("a.state='hop';a.age=0;a.hopFrames=0;","a.state='hop';a.age=0;a.hopFrames=0;")
    # Existing wire input names stay stable; incompatible rules rejected at the handshake.
    rep('const KT_BLADE_RULES="blade-hop-iframe-2";','const KT_BLADE_RULES="blade-dash-lunge-3";')
    rep("if(kind==='chargeCancel'||kind==='chargeRelease')","if(a.state==='hop'&&kind==='strike'&&a.hopDir===(i===0?1:-1)){a.hopFrames=DUEL46.dashFrames;return duelThrust50(g,i)}if(kind==='chargeCancel'||kind==='chargeRelease')")
    rep("if(a.state==='hop'){a.hopFrames++;if(a.hopFrames<=6){const move=a.hopDir*6", "if(a.state==='hop'&&a.hopFrames<DUEL46.dashFrames){a.hopFrames++;{const move=a.hopDir*DUEL46.dashStep")
    rep("if(a.hopFrames>=10){a.state='idle';a.age=0}}else if(a.state==='idle'&&a.stun<=0)", "if(a.state==='hop'&&a.hopFrames>=DUEL46.dashFrames){a.state='idle';a.age=0}}else if(a.state==='idle'&&a.stun<=0)")
    # Clear momentum after interruptions, so a later ordinary parry never resumes a cancelled dash.
    # Dash is never an evasion window.
    rep("if(gap>(a.heavy?DUEL46.heavyReach:DUEL46.reach)||(b.state==='hop'&&b.hopFrames>=1&&b.hopFrames<=6)){","if(gap>(a.heavy?DUEL46.heavyReach:DUEL46.reach)){")
    # Movement stops on contact/parry success as any normal interruption; do not resurrect on next command.
    rep("x.save();x.translate(Math.round(a.x),base-(a.state==='hop'&&a.hopFrames<=6?Math.round(Math.sin(Math.PI*a.hopFrames/6)*9):0));", """if(a.state==='hop'&&a.hopFrames<DUEL46.dashFrames){const d=a.hopDir,remain=(DUEL46.dashFrames-a.hopFrames)*DUEL46.dashStep;for(let k=5;k<remain;k+=8)r(a.x+d*k-1,base+5,3,2,'#f4ce86');for(let k=1;k<=3;k++)r(a.x-d*(12+k*8)-3,base-8-k*7,6,2,'#93b2b0');r(a.x+d*remain-2,base+3,4,6,'#ffe4a0')}
x.save();x.translate(Math.round(a.x),base);""")
    rep("x.save();x.translate(Math.round(a.x),base);","""// Thrust-only afterimages: same pixel silhouette, three world-space trails; visual state only.
const thrustTrail=(a.state==='strike'&&a.follow&&!a.spent)?Math.min(1,a.age/DUEL46.startup):(a.visualKind==='thrust'&&a.visual>.36)?Math.min(1,(a.visual-.36)/.12):0;
if(thrustTrail>0){const ghost=i===0?'#81d9bd':'#f2a29c';x.save();for(let k=3;k>=1;k--){x.globalAlpha=(.30-k*.06)*thrustTrail;const gx=a.x-dir*(5+k*7)*thrustTrail;r(gx-11,-57+base,22,18,ghost);r(gx-9,-40+base,18,22,ghost);r(gx-dir*12-5,base-15,10,13,ghost);r(gx+dir*10-5,base-11,10,10,ghost);r(Math.min(gx+dir*10,gx+dir*53),base-34,43,3,ghost)}x.restore()}
x.save();x.translate(Math.round(a.x),base);""")
    rep("let walk=a.state==='idle'&&a.move&&a.stun<=0?Math.floor(a.step)%2:0;","let walk=a.state==='hop'?Math.floor(a.hopFrames/4)%2:a.state==='idle'&&a.move&&a.stun<=0?Math.floor(a.step)%2:0;")
    rep("quick horizontal swipe to hop","quick horizontal swipe to dash")
    rep("<b>Hop:</b> Quick left/right swipe (6 invincible frames).<br><b>Strike:</b> Tap to slash, double tap to thrust, hold and release to charge.<br><b>Parry:</b> Tap the shield to deflect.","<b>Dash:</b> Quick left/right swipe (½ second, vulnerable).<br><b>Strike:</b> Tap to slash, double tap or forward dash + tap to lunge; hold to charge.<br><b>Parry:</b> Tap shield to deflect.")
    rep("v>0?'CHARGING · release early to feint':'hold to charge'","v>0?'CHARGING · release early to feint':a?.state==='hop'&&a.hopDir===(+el.dataset.dstrike===0?1:-1)?'tap to LUNGE':'hold to charge'")
    return s
def main():
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);p.add_argument('--archive',type=Path);a=p.parse_args()
    f=a.out/'index.html';old=f.read_bytes();assert hashlib.sha256(old).hexdigest()==BASE
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    new=patch(old.decode()).encode();f.write_bytes(new);sha=hashlib.sha256(new).hexdigest()
    (a.out/'arcade-blade-dash-status.json').write_text(json.dumps({'feature':'blade-dash-lunge-3','sha256':sha}))
    # Earlier build marker must describe final HTML, not the interim stage.
    marker=a.out/'arcade-pickle-local-status.json'
    if marker.exists():
        m=json.loads(marker.read_text());m['sha256']=sha;marker.write_text(json.dumps(m))
    if a.archive:
        with zipfile.ZipFile(a.archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            for p in sorted(a.out.iterdir()):
                if p.is_file() and p.suffix in ('.html','.mp3'):z.write(p,p.name)
    assert hashes=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    print('Blade dash SHA',sha,'unchanged audio assets',len(hashes))
if __name__=='__main__':main()
