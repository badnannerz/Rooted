from pathlib import Path
import argparse,hashlib,json,zipfile
ROOT=Path(__file__).resolve().parent
BASE='1a258de0d7d03b826ee5e033857f239ce31a306b3f7e6002f518d207b132ebe1'
CSS="""<style>
.duel46-controls .duel-hop-cluster,.duel46-controls .duel-action-cluster{display:flex;align-items:stretch;min-width:0;gap:4px;pointer-events:auto}
.duel46-controls .duel-hop-cluster{flex:1.3}.duel46-controls .duel48-slide{flex:1;min-width:0}
.duel46-controls .duel-hop-cluster button[data-dhop]{flex:0 0 28px;min-width:28px;padding:1px;min-height:44px;font-size:16px;background:#233e4eaa;border:1px solid #91b4cb80;border-radius:10px;color:#ebf6ff;touch-action:none}
.duel46-controls .duel-action-cluster{flex:1}.duel46-controls .duel-action-cluster button[data-dstrike]{flex:1;min-width:0;width:auto;padding:3px;font-size:14px}
.duel46-controls button[data-dparry]{flex:0 0 49px;min-width:44px;padding:2px;min-height:44px;background:#284d70b3;border:1px solid #8dc6f5;color:#fff;font-size:20px;border-radius:11px;touch-action:none}
.duel46-controls button[data-dparry] small,.duel46-controls button[data-dhop] small{font-size:8px;font-weight:600;letter-spacing:0}
#panel.duel48-full .duel46-controls{grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:6px}
#panel.duel48-full .duel-hop-cluster button,#panel.duel48-full .duel-action-cluster button{height:68px}
@media(orientation:landscape){#panel.duel48-full .duel46-controls{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12vw}#panel.duel48-full .duel-hop-cluster button,#panel.duel48-full .duel-action-cluster button{height:56px}}
@media(max-width:360px){.duel46-controls .duel-hop-cluster button[data-dhop]{flex-basis:25px;min-width:25px}.duel46-controls button[data-dparry]{flex-basis:44px}.duel46-controls .duel-hop-cluster,.duel46-controls .duel-action-cluster{gap:3px}}
#panel.duel48-full .duel46-hud{max-width:calc(100% - 132px)}#panel.duel48-full .duel46-hud b,#panel.duel48-full .duel46-hud small{white-space:normal;overflow-wrap:anywhere;line-height:1.2}.kt-arcade-record-note{font-size:.84em}.climb40-hud [data-kt-local-name]{overflow-wrap:anywhere}
</style>"""
def patch(s,js):
    def rep(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(a[:120],s.count(a),n)
        s=s.replace(a,b)
    rep('<main><header>','<script>\n'+js+'\n</script>'+CSS+'<main><header>')
    # Embedded-only name rendering. Game state, rollback hashes and stored local profile stay unchanged.
    rep('function cabinetHTML65(game){const b=',"function cabinetHTML65(game){if(ktArcadeIdentity.active)return '<div class=\"card kt-arcade-record-note\"><b data-kt-local-name>'+esc(ktArcadeLocalName())+'</b><p>Friends’ high scores are in Kintroop Games → Scores.</p></div>';const b=")
    rep('id="duelScore46">JADE 0 — 0 ${duelName49(duel46.g,1)}','id="duelScore46">${esc(ktDuelDisplayName(duel46.g,0))} 0 — 0 ${esc(ktDuelDisplayName(duel46.g,1))}')
    rep('`JADE ${d.g.wins[0]} — ${d.g.wins[1]} ${d.g.plus49?duelName49(d.g,1)+" & "+duelName49(d.g,2):duelName49(d.g,1)}`','`${ktDuelDisplayName(d.g,0)} ${d.g.wins[0]} — ${d.g.wins[1]} ${d.g.plus49?ktDuelDisplayName(d.g,1)+" & "+ktDuelDisplayName(d.g,2):ktDuelDisplayName(d.g,1)}`')
    rep('${duelName49(result,result.wins[0]>=target?0:1)} WINS!','${esc(ktDuelDisplayName(result,result.wins[0]>=target?0:1))} WINS!')
    rep('fillText(g.note,180,','fillText(ktDuelNote(g),180,',2)
    rep('`KOs ${e.kos} · BEST ${r.best} · ${duelName49(g,1)}`','`${ktArcadeIdentity.active?ktArcadeLocalName()+" · ":""}KOs ${e.kos} · BEST ${r.best} · ${duelName49(g,1)}`')
    rep('<span>SCORE <b id="climbScore40">','<span><span data-kt-local-name>${esc(ktArcadeIdentity.active?ktArcadeLocalName():"SCORE")}</span> <b id="climbScore40">')
    rep('<span>YOU <b id="bvOwn58">','<span>${esc(ktArcadeSideName(d.side,"YOU"))} <b id="bvOwn58">')
    rep("<span>${mode==='cpu'?'CPU':'FRIEND'} <b id=\"bvOther58\">","<span>${esc(ktArcadeSideName(1-d.side,mode==='cpu'?'CPU':'FRIEND'))} <b id=\"bvOther58\">")
    rep("<b>YOU ${ser.wins[d.side]} – ${ser.wins[1-d.side]} FRIEND</b>","<b>${esc(ktArcadeSideName(d.side,'YOU'))} ${ser.wins[d.side]} – ${ser.wins[1-d.side]} ${esc(ktArcadeSideName(1-d.side,'FRIEND'))}</b>")
    rep("id=\"pickleScore55\">YOU 0 : 0 ${mode==='cpu'?'CPU':'FRIEND'}","id=\"pickleScore55\">${esc(ktArcadeSideName(d.side,'YOU'))} 0 : 0 ${esc(ktArcadeSideName(1-d.side,mode==='cpu'?'CPU':'FRIEND'))}")
    rep("`YOU ${g.score[d.side]} : ${g.score[1-d.side]} ${d.mode==='cpu'?'CPU':'FRIEND'}`","`${ktArcadeSideName(d.side,'YOU')} ${g.score[d.side]} : ${g.score[1-d.side]} ${ktArcadeSideName(1-d.side,d.mode==='cpu'?'CPU':'FRIEND')}`")
    rep("score.textContent='Host '+","score.textContent=ktArcadeSideName(0,'Host')+' '+",3)
    rep("+' · Guest '+","+' · '+ktArcadeSideName(1,'Guest')+' '+",3)
    # Blade & Step hop is six fixed movement frames, then four fixed recovery frames.
    rep("if(kind==='chargeCancel'||kind==='chargeRelease')","if(kind==='hopForward'||kind==='hopBack'){if(a.state!=='idle')return false;a.state='hop';a.age=0;a.hopFrames=0;a.hopDir=(i===0?1:-1)*(kind==='hopForward'?1:-1);a.confirm=0;a.visual=0;return true}if(kind==='chargeCancel'||kind==='chargeRelease')")
    rep("if(a.state==='idle'&&a.stun<=0){a.x+=a.move*DUEL46.speed*dt", """if(a.state==='hop'){a.hopFrames++;if(a.hopFrames<=6){const move=a.hopDir*6,space=g.plus49?27:19;let next=Math.max(17,Math.min(343,a.x+move));for(const b of p){if(b===a||b.state==='down')continue;if(move>0&&b.x>=a.x)next=Math.min(next,b.x-space);if(move<0&&b.x<=a.x)next=Math.max(next,b.x+space)}a.x=Math.max(17,Math.min(343,next))}if(a.hopFrames>=10){a.state='idle';a.age=0}}else if(a.state==='idle'&&a.stun<=0){a.x+=a.move*DUEL46.speed*dt""")
    rep("x.translate(Math.round(a.x),base);x.scale(dir,1)","x.translate(Math.round(a.x),base-(a.state==='hop'&&a.hopFrames<=6?Math.round(Math.sin(Math.PI*a.hopFrames/6)*9):0));x.scale(dir,1)")
    rep("['strike','parry','chargeBegin','chargeRelease','chargeCancel'].includes(kind)","['strike','parry','chargeBegin','chargeRelease','chargeCancel','hopForward','hopBack'].includes(kind)")
    rep("state:e(p.state,['idle','strike','parry','charge','down'],'idle')","hopFrames:integer(p.hopFrames,0,10),state:e(p.state,['idle','strike','parry','charge','hop','down'],'idle')")
    rep("a:[0,'move',-1],d:[0,'move',1]","a:[0,'move',-1],d:[0,'move',1],q:[0,'hopBack'],e:[0,'hopForward']")
    rep("ArrowLeft:[1,'move',-1],ArrowRight:[1,'move',1]","ArrowLeft:[1,'move',-1],ArrowRight:[1,'move',1],u:[1,'hopForward'],o:[1,'hopBack']")
    # Independent buttons remove the ambiguous directional swipe action.
    rep("else if(delta>=20)duelInput46(i,'parry');else if(Math.abs(delta)<20","else if(Math.abs(delta)<20")
    rep("if(mode==='online')rb57Init(d,'blade');duelFrame46=", """document.querySelectorAll('[data-dhop],[data-dparry]').forEach(b=>{const i=+b.dataset.dside,kind=b.dataset.dhop||'parry',act=()=>{if(duel46===d)duelInput46(i,kind)};b.onpointerdown=e=>{if(e.button!==0)return;e.preventDefault();act()};b.onclick=e=>{if(e.detail===0&&!e.pointerType)act()};b.onkeydown=e=>{if(['Enter',' '].includes(e.key)){e.preventDefault();if(!e.repeat)act()}}});if(mode==='online')rb57Init(d,'blade');duelFrame46=""")
    rep('<b>Swipe toward your rival on STRIKE</b> to parry and disarm their sword.','<b>Tap PARRY (shield)</b> to parry and disarm. <b>Tap the small hop arrows beside movement</b> for a quick forward or backward hop; four recovery frames follow each hop.')
    rep('swipe = parry · hold to charge','hold to charge',2)
    rep('function duelControls46(i){return `<div class="duel46-controls" data-side="${i}"><div class="duel48-slide"', '''function duelControls46(i){const name=ktArcadeSideName(i,i===0?'Jade':'Crimson'),left=i===0?'hopBack':'hopForward',right=i===0?'hopForward':'hopBack',hop=(kind,arrow)=>`<button type="button" data-dhop="${kind}" data-dside="${i}" aria-label="${kind==='hopForward'?'Forward hop':'Back hop'}">${arrow}<small>HOP</small></button>`;return `<div class="duel46-controls" data-side="${i}"><div class="duel-hop-cluster">${hop(left,'«')}<div class="duel48-slide"''')
    rep('aria-label="${i===0?\'Jade\':\'Crimson\'} movement"', 'aria-label="${esc(name)} movement"')
    rep('<span class="duel48-knob">↔</span></div><button data-dstrike="${i}">${i===1?\'CRIMSON · \':\'\'}STRIKE <small>hold to charge</small></button></div>`}', '<span class="duel48-knob">↔</span></div>${hop(right,"»")}</div><div class="duel-action-cluster"><button data-dstrike="${i}">STRIKE <small>hold to charge</small></button><button type="button" data-dparry data-dside="${i}" aria-label="Parry">🛡<small>PARRY</small></button></div></div>`}')
    return s

def main():
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);p.add_argument('--archive',type=Path);a=p.parse_args()
    f=a.out/'index.html';old=f.read_bytes();assert hashlib.sha256(old).hexdigest()==BASE,'Unexpected exact parry baseline'
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    new=patch(old.decode(),(ROOT/'arcade-identity-controls.js').read_text()).encode()
    f.write_bytes(new);sha=hashlib.sha256(new).hexdigest()
    (a.out/'arcade-identity-controls-status.json').write_text(json.dumps({'feature':'arcade-display-names-blade-hop-parry','sha256':sha}))
    if a.archive:
        with zipfile.ZipFile(a.archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            for p in sorted(a.out.iterdir()):
                if p.is_file() and p.suffix in ('.html','.mp3'):z.write(p,p.name)
    assert hashes=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    print('Rooted arcade identity and controls SHA',sha,'unchanged original audio assets',len(hashes))
if __name__=='__main__':main()
