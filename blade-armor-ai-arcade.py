from pathlib import Path
import argparse,hashlib,json,zipfile
BASE='8d7e38336c141a57b5169bf52ecfc6f5d92642d9dc81d574ffc3adc91cb01aff'
def patch(s):
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b)
    rep('heavyStart:.24,heavyDash:36','heavyStart:.24,heavyArmorEnd:.46,heavyDash:36')
    rep("confirm:0,weakStun69:false","confirm:0,chargeArmor:false,armorFlash:0,weakStun69:false")
    rep("function duelThrust50(g,i){","function duelArmor46(a){return !!a.chargeArmor&&(a.state==='charge'||a.state==='strike'&&a.heavy&&a.age<=DUEL46.heavyArmorEnd+1e-9)}\nfunction duelThrust50(g,i){")
    rep("const full=a.age>=DUEL46.chargeTime;a.state='idle';a.age=0;if(kind==='chargeRelease'&&full)return duelAct46(g,i,'heavy');","const full=a.age>=DUEL46.chargeTime,armor=a.chargeArmor;a.state='idle';a.age=0;a.chargeArmor=false;if(kind==='chargeRelease'&&full){const ok=duelAct46(g,i,'heavy');a.chargeArmor=!!ok&&armor;return ok}")
    rep("a.state='charge';a.age=0;a.chargeReady=false;","a.state='charge';a.age=0;a.chargeReady=false;a.chargeArmor=true;a.armorFlash=0;")
    rep("if(a.state!=='idle'||!['strike','parry','heavy'].includes(kind))return false;","if(a.state!=='idle'||!['strike','parry','heavy'].includes(kind))return false;a.chargeArmor=false;")
    rep("a.flash=Math.max(0,(a.flash||0)-dt);a.visual=","a.flash=Math.max(0,(a.flash||0)-dt);a.armorFlash=Math.max(0,(a.armorFlash||0)-dt);a.visual=")
    # First valid hit per armored defender is absorbed before normal clash resolution, so simultaneous
    # armor counterattacks work for either side. Range/evade checks still apply; no extra hit confirmations.
    rep("for(let i=0;i<p.length;i++){if(!hit[i]||g.phase!=='fight')continue;", """const absorbed=new Set();for(let i=0;i<p.length;i++){if(!hit[i])continue;const a=p[i],j=target(i),b=p[j];if(!b||!duelArmor46(b)||absorbed.has(j)||Math.abs(b.x-a.x)>(a.heavy?DUEL46.heavyReach:DUEL46.reach))continue;absorbed.add(j);b.chargeArmor=false;b.armorFlash=.24;hit[i]=false;a.spent=true;a.whiff=true;a.confirm=0;a.visual=.16;a.visualKind=a.follow?'thrust':'slash';if(!a.heavy){if(a.follow){a.reckless=true;a.age=0}else if(a.queuedDouble)duelThrust50(g,i)}g.fx=.16;g.fxX=b.x;duelEvent46(g,'clang','ARMOR BROKEN!',b.x)}
for(let i=0;i<p.length;i++){if(!hit[i]||g.phase!=='fight')continue;""")
    # Drop armor when leaving animation or being interrupted (also clears stale armor on round transitions).
    rep("for(const a of p){if(a.state==='strike'&&a.age>=","for(const a of p){if(!duelArmor46(a))a.chargeArmor=false;if(a.state==='strike'&&a.age>=")
    rep("a.flash=.22;a.stun=.23;a.weakStun69=false;","a.flash=.22;a.stun=.23;a.chargeArmor=false;a.weakStun69=false;")
    rep("if(a.confirm>0){r(-15,-66,30,3,","if(duelArmor46(a)){r(-13,-67,26,2,'#ffe4a0');r(-15,-65,2,6,'#eebc63');r(13,-65,2,6,'#eebc63')}if(a.armorFlash>0){const spark=5+Math.round((.24-a.armorFlash)*55);r(-spark-16,-43,5,2,'#fff3b0');r(spark+11,-32,5,2,'#fff3b0');r(-2,-69-spark,4,3,'#fff3b0')}if(a.confirm>0){r(-15,-66,30,3,")
    rep("hold to charge.<br><b>Parry:","hold to charge.<br><b>Charge:</b> Hold Strike until charging; release when ready. Absorbs 1 hit while charging or swinging, not recovery.<br><b>Parry:")
    rep("v>=1?'RELEASE · FULL POWER':v>0?'CHARGING · release early to feint'","v>=1?'RELEASE · '+(duelArmor46(a)?'ARMOR READY':'ARMOR SPENT'):v>0?'CHARGING · '+(duelArmor46(a)?'ARMOR READY':'ARMOR SPENT')")
    rep("const KT_BLADE_RULES=\"blade-dash-lunge-4\";","const KT_BLADE_RULES=\"blade-charge-armor-ai-5\";")
    # CPU: visible dash direction is part of observation, reaction clock is never based on queued attacks.
    rep("a.follow?'thrust':'slash'):a.state;","a.follow?'thrust':'slash'):a.state==='hop'?(a.hopDir>0?'dashIn':'dashOut'):a.state;")
    rep("m.phase=phase;m.react=t+P.reaction+roll()*.045;m.respond=roll()<P.tactics;","m.phase=phase;m.react=t+P.reaction+roll()*.045;m.respond=roll()<P.tactics;m.dashAnswered=false;m.chargeAnswered=false;")
    # Archetype preference/cooldown; low levels still use occasional specials and react more slowly.
    rep("const phase=a.state==='strike'","const special=.12+.30*P.skill,chargeStyle=[1,6,10,11].includes(i),dashStyle=[2,3,7,8,12,13].includes(i),evadeStyle=[4,5,9,10,13].includes(i),guardStyle=[4,6,10,11,14].includes(i);\n const phase=a.state==='strike'")
    rep("if(b.state!=='idle'||b.stun>0){b.move=0;","""if(b.state!=='idle'||b.stun>0){b.move=0;
   if(b.state==='hop'&&b.hopDir===-1&&!b.dashStrikeQueued&&b.hopFrames>=DUEL46.dashLungeMin&&b.hopFrames>= (m.lungeAt||DUEL46.dashLungeMin)&&gap<=L-3&&b.hopFrames<DUEL46.dashFrames&&m.lungePlan){duelAct46(g,j,'strike');m.lungePlan=false;m.next=t+P.think;return}
   if(b.state==='charge'){const ready=b.age>=DUEL46.chargeTime,range=DUEL46.heavyReach+DUEL46.heavyDash;if(ready&&(b.age>= (m.chargeAt||.47))&&(gap<=range-5||b.age>=.95)){duelAct46(g,j,gap<=range+3?'chargeRelease':'chargeCancel');m.next=t+P.think;return}if(b.age>=1.05){duelAct46(g,j,'chargeCancel');m.next=t+P.think}return}
""")
    rep("const act=k=>{b.move=0;m.next=t+P.think;return duelAct46(g,j,k)};","""const act=k=>{b.move=0;m.next=t+P.think;if(k==='hopForward'){m.lungePlan=roll()<(.70+.23*P.skill);m.lungeAt=Math.round(DUEL46.dashLungeMin+roll()*(dashStyle?7:13));m.specialAt=t+.65+roll()*.55}else if(k==='hopBack'){m.lungePlan=false;m.specialAt=t+.7+roll()*.6}else if(k==='chargeBegin'){m.chargeAt=DUEL46.chargeTime+.03+roll()*(.17-.08*P.skill);m.specialAt=t+1.15+roll()*.7}return duelAct46(g,j,k)};
 const specialReady=t>=(m.specialAt||0);""")
    rep("if(phase==='charge'&&i>=3&&t>=m.react){if(gap<=R-5&&a.age<DUEL46.chargeTime-.08&&roll()<P.punish){act('strike');return}b.move=room>1?1:0;return}","""// Respond to visible approach patterns with varied, fallible anticipations rather than reading input.
 if(phase==='dashIn'&&t>=m.react&&!m.dashAnswered&&gap<=L+18){m.dashAnswered=true;const r=roll();if(gap<=L+4&&r<(.11+.13*P.skill+(guardStyle?.24:0))){act('parry');return}if(specialReady&&r<(.15+.30*P.skill+(chargeStyle?.20:0))){act('chargeBegin');return}if(specialReady&&room>8&&r<(.40+.35*P.skill+(evadeStyle?.12:0))){act('hopBack');return}if(gap<=L+5&&r<.88&&roll()<(.20+.65*P.skill)){act('parry');return}if(gap<=R-8&&roll()<P.attack){act('strike');return}b.move=room>2?1:0;return}
 if(phase==='dashOut'&&t>=m.react&&m.respond&&specialReady&&gap>R-8&&gap<L+38&&roll()<special){act('hopForward');return}
 if(phase==='thrust'&&!a.spent&&t>=m.react&&!m.dashAnswered&&m.respond){m.dashAnswered=true;if(specialReady&&gap<=L+6&&roll()<(.22+.38*P.skill+(chargeStyle?.18:0))){act('chargeBegin');return}if(specialReady&&room>8&&roll()<(.25+.34*P.skill+(evadeStyle?.15:0))){act('hopBack');return}}
 if(phase==='charge'&&t>=m.react){if(!m.chargeAnswered&&gap<=DUEL46.heavyReach+DUEL46.heavyDash-8&&a.age>=.29){m.chargeAnswered=true;const r=roll();if(r<(.26+.34*P.skill+(guardStyle?.16:0))){act('parry');return}if(specialReady&&r<(.47+.35*P.skill+(chargeStyle?.16:0))){act('chargeBegin');return}}if(gap<=R-5&&a.age<DUEL46.chargeTime-.08&&roll()<P.punish*(duelArmor46(a)?.55:1)){act('strike');return}if(specialReady&&gap>DUEL46.heavyReach+12&&gap<DUEL46.heavyReach+DUEL46.heavyDash&&roll()<special){act('chargeBegin');return}b.move=room>1?1:0;return}""")
    # Lunge pursuit when opponent is disarmed or stuck in recovery; otherwise don't lunge into active shield.
    rep("if(gap<=R-1){act('strike');return}if(gap<=R+V*(remain-DUEL46.startup)){b.move=-1;return}","if(gap<=R-1){act('strike');return}if(specialReady&&gap<=L+35&&remain>.38&&roll()<(.28+.42*P.skill)){act('hopForward');return}if(gap<=R+V*(remain-DUEL46.startup)){b.move=-1;return}")
    rep("if(t<m.resetUntil&&room>1){b.move=1;return}","""if(t<m.resetUntil&&room>1){b.move=1;return}
 // Proactive footwork, distinct archetypes and finite cooldown prevent repetitive spam.
 if(specialReady&&phase==='idle'&&a.disarm<=0){const r=roll();if(gap>R+4&&gap<L+39&&r<special+(dashStyle?.16:0)){act('hopForward');return}if(gap>=R-18&&gap<=L+14&&r<special*.65+(chargeStyle?.20:0)){act('chargeBegin');return}if(room>14&&gap<R-5&&r<special*.48+(evadeStyle?.13:0)){act('hopBack');return}}
""")
    # Respect armor instead of blindly striking into a prepared heavy windup.
    rep("if(gap<=R-5&&left>DUEL46.startup+.05&&roll()<P.punish)","if(gap<=R-5&&left>DUEL46.startup+.05&&!duelArmor46(a)&&roll()<P.punish)")
    return s
def main():
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);p.add_argument('--archive',type=Path);a=p.parse_args()
    f=a.out/'index.html';old=f.read_bytes();assert hashlib.sha256(old).hexdigest()==BASE
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    new=patch(old.decode()).encode();f.write_bytes(new);sha=hashlib.sha256(new).hexdigest()
    for filename in ['arcade-blade-dash-status.json','arcade-pickle-local-status.json']:
        marker=a.out/filename
        if marker.exists():
            m=json.loads(marker.read_text());m['sha256']=sha;marker.write_text(json.dumps(m))
    (a.out/'arcade-blade-armor-status.json').write_text(json.dumps({'feature':'blade-charge-armor-ai-5','sha256':sha,'charge_armor_hits':1}))
    if a.archive:
        with zipfile.ZipFile(a.archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            for p in sorted(a.out.iterdir()):
                if p.is_file() and p.suffix in ('.html','.mp3'):z.write(p,p.name)
    assert hashes=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    print('Blade armor AI SHA',sha,'unchanged audio assets',len(hashes))
if __name__=='__main__':main()
