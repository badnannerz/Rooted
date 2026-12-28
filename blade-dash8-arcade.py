from pathlib import Path
import argparse,hashlib,json,zipfile
BASE='4c3f65f217b6290b08a6489e0a18713e6d1345c41ce10e7b8e8883bc94578352'
def patch(s):
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b)
    rep('dashFrames:30,dashStep:1.5','dashFrames:30,dashBackFrames:15,dashBackIFrames:6,dashLungeMin:8,dashStep:1.5')
    rep("a.state='hop';a.age=0;a.hopFrames=0;","a.state='hop';a.age=0;a.hopFrames=0;a.dashStrikeQueued=false;")
    rep("if(a.state==='hop'&&kind==='strike'&&a.hopDir===(i===0?1:-1)){a.hopFrames=DUEL46.dashFrames;return duelThrust50(g,i)}","if(a.state==='hop'&&kind==='strike'&&a.hopDir===(i===0?1:-1)){if(a.hopFrames<DUEL46.dashLungeMin){a.dashStrikeQueued=true;return true}a.dashStrikeQueued=false;a.hopFrames=DUEL46.dashFrames;return duelThrust50(g,i)}")
    rep("if(a.state==='hop'&&a.hopFrames<DUEL46.dashFrames){a.hopFrames++;","const dashLimit=a.hopDir===(i===0?1:-1)?DUEL46.dashFrames:DUEL46.dashBackFrames;if(a.state==='hop'&&a.hopFrames<dashLimit){a.hopFrames++;")
    rep("if(a.state==='hop'&&a.hopFrames>=DUEL46.dashFrames)","if(a.state==='hop'&&a.hopFrames>=dashLimit)")
    rep("remain=(DUEL46.dashFrames-a.hopFrames)*DUEL46.dashStep","remain=((d===dir?DUEL46.dashFrames:DUEL46.dashBackFrames)-a.hopFrames)*DUEL46.dashStep")
    rep("Quick left/right swipe (½ second, vulnerable).","Quick swipe (forward ½ s, back ¼ s with brief evade).")
    # Only the backward lean receives the initial six invincible frames, independent of wall contact.
    rep("if(gap>(a.heavy?DUEL46.heavyReach:DUEL46.reach)){","if(gap>(a.heavy?DUEL46.heavyReach:DUEL46.reach)||(b.state==='hop'&&b.hopDir===(j===0?-1:1)&&b.hopFrames>=1&&b.hopFrames<=DUEL46.dashBackIFrames)){")
    # Rotate the torso/head/arms around the hips, mirrored with the fighter; feet continue the retreat.
    rep("x.translate(Math.round(lunge),0);r(-10,-42,22,27,dark);","x.translate(Math.round(lunge),0);if(a.state==='hop'){const back=a.hopDir===-dir,span=back?DUEL46.dashBackFrames:DUEL46.dashFrames,weight=Math.min(1,(a.hopFrames+1)/3)*Math.min(1,(span-a.hopFrames)/6);x.translate(0,-20);x.rotate((back?-.34:.30)*weight);if(!back)x.scale(1,1-.13*weight);x.translate(0,20)}r(-10,-42,22,27,dark);")
    # Consume buffer only after the eighth movement frame, never at/after dash end.
    rep("if(a.state!=='idle')a.age+=dt;if(a.state==='charge'", "if(a.state!=='idle')a.age+=dt;if(a.state==='hop'&&a.dashStrikeQueued&&a.hopFrames>=DUEL46.dashLungeMin&&a.hopFrames<DUEL46.dashFrames){a.dashStrikeQueued=false;a.hopFrames=DUEL46.dashFrames;duelThrust50(g,i)}if(a.state==='charge'")
    rep("const KT_BLADE_RULES=\"blade-dash-lunge-3\";","const KT_BLADE_RULES=\"blade-dash-lunge-4\";")
    rep("double tap or forward dash + tap to lunge;", "double tap or forward dash + tap to lunge (8-frame delay);")
    rep("?'tap to LUNGE':'hold to charge'","?(a.dashStrikeQueued?'LUNGE QUEUED':a.hopFrames<DUEL46.dashLungeMin?'tap to queue LUNGE':'tap to LUNGE'):'hold to charge'")
    return s
def main():
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);p.add_argument('--archive',type=Path);a=p.parse_args()
    f=a.out/'index.html';old=f.read_bytes();assert hashlib.sha256(old).hexdigest()==BASE
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    new=patch(old.decode()).encode();f.write_bytes(new);sha=hashlib.sha256(new).hexdigest()
    (a.out/'arcade-blade-dash-status.json').write_text(json.dumps({'feature':'blade-dash-lunge-4','sha256':sha,'min_elapsed_frames':8,'forward_frames':30,'back_frames':15,'back_invincible_frames':6}))
    marker=a.out/'arcade-pickle-local-status.json'
    if marker.exists():
        m=json.loads(marker.read_text());m['sha256']=sha;marker.write_text(json.dumps(m))
    if a.archive:
        with zipfile.ZipFile(a.archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            for p in sorted(a.out.iterdir()):
                if p.is_file() and p.suffix in ('.html','.mp3'):z.write(p,p.name)
    assert hashes=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    print('Blade dash8 SHA',sha,'unchanged audio assets',len(hashes))
if __name__=='__main__':main()
