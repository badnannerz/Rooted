from pathlib import Path
import argparse,hashlib,json,zipfile
BASE='26f9049bbcd1510cb8b4f2403ebe2cf2fc3f0c3aab8bbb0a3ca5c580076d36eb'
def patch(s):
    def rep(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(a,s.count(a),n)
        s=s.replace(a,b)
    # 5% velocity increments, neutral dead zone, minimum .50x and maximum 1.25x.
    rep('function rb57Input(r,kind,m){','function ktBladeMagnitude(f){const offset=Math.abs(f-.5);return offset<=.1?0:Math.sign(f-.5)*Math.round((.5+.75*(offset-.1)/.4)*20)/20}\nfunction ktBladeMoveValid(m){return Number.isFinite(m)&&(m===0||Math.abs(m)>=.5&&Math.abs(m)<=1.25&&Math.abs(m*20-Math.round(m*20))<1e-8)}\nconst KT_BLADE_RULES="blade-hop-analog-1";\nfunction rb57Input(r,kind,m){')
    rep("if([-1,0,1].includes(m))r.move=m;","if(ktBladeMoveValid(m))r.move=m;")
    rep("v.a.length>32||![-1,0,1].includes(v.m)","v.a.length>32||!(r.game==='blade'?ktBladeMoveValid(v.m):[-1,0,1].includes(v.m))")
    rep("el.dataset.dir=m;el.setAttribute('aria-valuenow',String(m));","el.dataset.dir=Math.sign(m);el.dataset.magnitude=String(m);el.setAttribute('aria-valuenow',String(m));el.setAttribute('aria-valuetext',m===0?'Still':(m<0?'Left ':'Right ')+Math.round(Math.abs(m)*100)+'% speed');")
    rep("set(f<.4?-1:f>.6?1:0,f)","set(ktBladeMagnitude(f),f)")
    rep('aria-valuemin="-1" aria-valuemax="1" aria-valuenow="0" data-dir="0"','aria-valuemin="-1.25" aria-valuemax="1.25" aria-valuenow="0" data-dir="0" data-magnitude="0"')
    rep("if(a.move)a.step+=dt*7","if(a.move)a.step+=dt*7*Math.abs(a.move)")
    # Old clients cannot enter a new Blade deterministic session.
    rep("const r=rb57Init(d,game);if(m.op==='hello'","const r=rb57Init(d,game);if(game==='blade'&&['hello','ack'].includes(m.op)&&m.rules!==KT_BLADE_RULES){r.error='Blade & Step versions differ. Both players must reopen the game.';return}if(m.op==='hello'")
    rep("rb57Send(r,'ack');r.ready=true;","rb57Send(r,'ack',game==='blade'?{rules:KT_BLADE_RULES}:{});r.ready=true;")
    rep("rb57Send(r,'hello')}return","rb57Send(r,'hello',r.game==='blade'?{rules:KT_BLADE_RULES}:{})}return")
    rep("<b>Slide your thumb left or right on the movement pad</b> to walk.","<b>Slide your thumb left or right on the movement pad</b> to walk; farther from center moves faster (half speed to 125%).")
    return s
def main():
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);p.add_argument('--archive',type=Path);a=p.parse_args()
    f=a.out/'index.html';old=f.read_bytes();assert hashlib.sha256(old).hexdigest()==BASE,'Unexpected identity and controls baseline'
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    new=patch(old.decode()).encode();f.write_bytes(new);sha=hashlib.sha256(new).hexdigest()
    (a.out/'arcade-blade-analog-status.json').write_text(json.dumps({'feature':'blade-quantized-analog-hop-parry','sha256':sha}))
    if a.archive:
        with zipfile.ZipFile(a.archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            for p in sorted(a.out.iterdir()):
                if p.is_file() and p.suffix in ('.html','.mp3'):z.write(p,p.name)
    assert hashes=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    print('Rooted analog SHA',sha,'unchanged audio assets',len(hashes))
if __name__=='__main__':main()
