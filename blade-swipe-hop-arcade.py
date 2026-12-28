from pathlib import Path
import argparse,hashlib,json,zipfile
BASE='fcd22a77ef3fd6b830491fb99967cfab77f68e763fdbdd2b91cb1b9f841e0d9e'
def patch(s):
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b)
    # Retain the same deterministic hop actions, change only touch gesture.
    rep('const name=ktArcadeSideName(i,i===0?\'Jade\':\'Crimson\'),left=i===0?\'hopBack\':\'hopForward\',right=i===0?\'hopForward\':\'hopBack\',hop=(kind,arrow)=>`<button type="button" data-dhop="${kind}" data-dside="${i}" aria-label="${kind===\'hopForward\'?\'Forward hop\':\'Back hop\'}">${arrow}<small>HOP</small></button>`;','const name=ktArcadeSideName(i,i===0?\'Jade\':\'Crimson\');')
    rep('<div class="duel-hop-cluster">${hop(left,\'«\')}<div class="duel48-slide"','<div class="duel-hop-cluster"><div class="duel48-slide"')
    rep('<span class="duel48-knob">↔</span></div>${hop(right,"»")}</div>','<span class="duel48-knob">↔</span></div></div>')
    rep('aria-label="${esc(name)} movement"','aria-label="${esc(name)} movement; quick horizontal swipe to hop"')
    rep('let pid=null,dir=0;const set=(m,f)=>','let pid=null,dir=0,gesture=null;const set=(m,f)=>')
    rep("el.onpointerdown=e=>{if(pid!==null)return;e.preventDefault();pid=e.pointerId;el.setPointerCapture(pid);move(e)};el.onpointermove=e=>{if(e.pointerId===pid){e.preventDefault();move(e)}};const release=e=>{if(e&&e.pointerId!==pid)return;pid=null;set(0,.5)};el.onpointerup=el.onpointercancel=el.onlostpointercapture=release;el.reset48=()=>release();",
    """el.onpointerdown=e=>{if(pid!==null||e.button!==0)return;e.preventDefault();pid=e.pointerId;const r=el.getBoundingClientRect();gesture={x:e.clientX,y:e.clientY,t:performance.now(),maxY:0,travel:0,lastX:e.clientX,min:Math.max(24,Math.min(42,r.width*.22))};el.setPointerCapture(pid);move(e)};const track=e=>{if(!gesture)return;gesture.maxY=Math.max(gesture.maxY,Math.abs(e.clientY-gesture.y));gesture.travel+=Math.abs(e.clientX-gesture.lastX);gesture.lastX=e.clientX};el.onpointermove=e=>{if(e.pointerId===pid){e.preventDefault();track(e);move(e)}};const release=(e,allowHop=false)=>{if(e&&e.pointerId!==pid)return;const g=gesture;let hop=null;if(allowHop&&g&&e){track(e);const dx=e.clientX-g.x,dy=g.maxY,ms=Math.max(1,performance.now()-g.t),dist=Math.abs(dx);if(ms<=230&&dist>=g.min&&dist/ms>=.24&&dy<=Math.min(30,dist*.58)&&g.travel<=dist*1.35+4){hop=dx*(i===0?1:-1)>0?'hopForward':'hopBack'}}pid=null;gesture=null;set(0,.5);if(hop&&duel46===d)duelInput46(i,hop)};el.onpointerup=e=>release(e,true);el.onpointercancel=el.onlostpointercapture=e=>release(e);el.reset48=()=>release();""")
    rep("document.querySelectorAll('[data-dhop],[data-dparry]')","document.querySelectorAll('[data-dparry]')")
    rep("kind=b.dataset.dhop||'parry'","kind='parry'")
    rep('<b>Tap the small hop arrows beside movement</b> for a quick forward or backward hop; four recovery frames follow each hop.','<b>Quickly swipe left or right on the movement pad</b> to hop in that direction; four recovery frames follow each hop. Slide or hold to walk normally.')
    return s
def main():
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);p.add_argument('--archive',type=Path);a=p.parse_args()
    f=a.out/'index.html';old=f.read_bytes();assert hashlib.sha256(old).hexdigest()==BASE
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    new=patch(old.decode()).encode();f.write_bytes(new);sha=hashlib.sha256(new).hexdigest()
    (a.out/'arcade-blade-swipe-status.json').write_text(json.dumps({'feature':'blade-swipe-hop','sha256':sha}))
    if a.archive:
        with zipfile.ZipFile(a.archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            for p in sorted(a.out.iterdir()):
                if p.is_file() and p.suffix in ('.html','.mp3'):z.write(p,p.name)
    assert hashes=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    print('Rooted swipe SHA',sha,'unchanged audio assets',len(hashes))
if __name__=='__main__':main()
