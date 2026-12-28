from pathlib import Path
import argparse,hashlib,json,zipfile
BASE='336e781e9ea367e80d2b6ac0c06613a0c26492171a0207e22c035ba7e60941d4'
def patch(s):
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b)
    rep("function bvStart58(mode,seed,turbo=bananaChoice62(),series=null){","""// Banana gesture recognition is presentation-only: emit the same single deterministic throwDir or tap.
function bvSwipeTrack58(g,x,y,t){const dx=x-g.x,dy=y-g.y;g.travel+=Math.abs(x-g.lastX);g.lastX=x;g.maxY=Math.max(g.maxY,Math.abs(dy));if(Math.abs(dx)>Math.abs(g.peakX)){g.peakX=dx;g.peakAt=t}}
function bvSwipeDir58(g,x,y,t,width){bvSwipeTrack58(g,x,y,t);const dx=x-g.x,dist=Math.abs(g.peakX),elapsed=Math.max(1,t-g.t),peakElapsed=Math.max(1,g.peakAt-g.t),fastMin=Math.max(12,Math.min(16,width*.036)),deliberateMin=Math.max(16,Math.min(22,width*.048));if(elapsed>650||dist<fastMin||dist<g.maxY*.50||Math.sign(dx)!==Math.sign(g.peakX)||Math.abs(dx)<Math.max(5,dist*.28)||g.travel>dist*1.95+8)return 0;const quick=peakElapsed<=240&&dist/peakElapsed>=.09,deliberate=dist>=deliberateMin;return quick||deliberate?Math.sign(g.peakX):0}
function bvStart58(mode,seed,turbo=bananaChoice62(),series=null){""")
    old="""const c=$('bvCanvas58');let start=null;c.onpointerdown=e=>{if(start)return;e.preventDefault();start={id:e.pointerId,x:e.clientX,y:e.clientY};c.setPointerCapture(e.pointerId)};c.onpointerup=e=>{if(!start||e.pointerId!==start.id)return;const a=start;start=null;const rect=c.getBoundingClientRect(),tree=Math.max(0,Math.min(2,Math.floor((e.clientX-rect.left)/rect.width*3))),dx=e.clientX-a.x,dy=e.clientY-a.y;let kind=Math.abs(dx)>Math.max(22,rect.width*.07)&&Math.abs(dx)>Math.abs(dy)*.65?'throw':'tap';if(kind==='throw')bvInput58('throwDir',Math.sign(dx)+1);else bvInput58('tap',tree)};c.onpointercancel=c.onlostpointercapture=()=>{start=null};"""
    new="""const c=$('bvCanvas58');let start=null;c.onpointerdown=e=>{if(start||e.button!==0)return;e.preventDefault();const now=performance.now();start={id:e.pointerId,x:e.clientX,y:e.clientY,t:now,lastX:e.clientX,peakX:0,peakAt:now,maxY:0,travel:0};try{c.setPointerCapture(e.pointerId)}catch(_){}};c.onpointermove=e=>{if(!start||e.pointerId!==start.id)return;e.preventDefault();const events=e.getCoalescedEvents?.()||[];for(const q of events)bvSwipeTrack58(start,q.clientX,q.clientY,performance.now());bvSwipeTrack58(start,e.clientX,e.clientY,performance.now())};c.onpointerup=e=>{if(!start||e.pointerId!==start.id)return;e.preventDefault();const a=start;start=null;const rect=c.getBoundingClientRect(),tree=Math.max(0,Math.min(2,Math.floor((e.clientX-rect.left)/Math.max(1,rect.width)*3))),dir=bvSwipeDir58(a,e.clientX,e.clientY,performance.now(),rect.width);if(dir)bvInput58('throwDir',dir+1);else bvInput58('tap',tree)};c.onpointercancel=c.onlostpointercapture=e=>{if(start&&e.pointerId===start.id)start=null};"""
    rep(old,new)
    rep("<b>Swipe toward another tree</b> to throw a banana through the next two consecutive lanes in that direction.","<b>Swipe left or right</b> to throw a banana through the next two consecutive lanes. A short flick is enough; no need to reach another tree.")
    rep('Tap trees · Swipe to throw · Same-tree tap attacks rival','Tap trees · Flick left/right to throw · Same-tree tap attacks rival')
    # Native KO cabinet scoring remains per-KO; the Kintroop leaderboard gets a completed run only.
    rep("r.cpuRuns++;r.lastStreak=d.streak;r.bestStreak=Math.max(r.bestStreak,d.streak)}else{if(draw)","r.cpuRuns++;r.lastStreak=d.streak;r.bestStreak=Math.max(r.bestStreak,d.streak);if(result.winner!==0)window.kintroopSoloScore?.('banana','bananaKO'+result.turbo,d.streak)}else{if(draw)")
    rep("window.kintroopSoloScore=(source,key,value)=>{if(ending||source!==game||key!==ranked[game]||!Number.isSafeInteger(value)||value<0||value>1e9)return;send({type:'score',score:value,run_id:crypto.randomUUID()})};","window.kintroopSoloScore=(source,key,value)=>{const endless=game==='banana'&&key==='bananaKO2';if(ending||source!==game||(!endless&&key!==ranked[game])||!Number.isSafeInteger(value)||value<0||value>1e9)return;const msg={type:'score',score:value,run_id:crypto.randomUUID()};if(endless)msg.score_id='banana-blitz-endless-cpu';send(msg)};")
    return s
def main():
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);p.add_argument('--archive',type=Path);a=p.parse_args()
    f=a.out/'index.html';old=f.read_bytes();assert hashlib.sha256(old).hexdigest()==BASE
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    new=patch(old.decode()).encode();f.write_bytes(new);sha=hashlib.sha256(new).hexdigest()
    for filename in ['arcade-blade-dash-status.json','arcade-pickle-local-status.json','arcade-blade-armor-status.json','arcade-blade-instant-parry-status.json']:
        marker=a.out/filename
        if marker.exists():
            m=json.loads(marker.read_text());m['sha256']=sha;marker.write_text(json.dumps(m))
    (a.out/'arcade-banana-swipe-status.json').write_text(json.dumps({'feature':'banana-flick-1','sha256':sha,'endless_score_id':'banana-blitz-endless-cpu'}))
    if a.archive:
        with zipfile.ZipFile(a.archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            for p in sorted(a.out.iterdir()):
                if p.is_file() and p.suffix in ('.html','.mp3'):z.write(p,p.name)
    assert hashes=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    print('Banana flick SHA',sha,'unchanged audio assets',len(hashes))
if __name__=='__main__':main()
