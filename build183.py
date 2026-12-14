from pathlib import Path
import sys, subprocess, hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v182' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build182.py'),str(out),str(archive)],check=True)
p=out/'index.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='7388d03d72e44897d7574b3cc87c4286a0f6871cf220b2b35b178786299afde2'
s=p.read_text(encoding='utf-8')
def change(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
def line(prefix,fn):
    global s
    lines=s.splitlines(keepends=True)
    found=[i for i,x in enumerate(lines) if x.startswith(prefix)]
    assert len(found)==1,(prefix,found)
    i=found[0]; lines[i]=fn(lines[i]);s=''.join(lines)
change('v1.82','v1.83')
change("F171_VERSION='1.82'","F171_VERSION='1.83'")
change('speed:0,arena:4};','speed:0,arena:4,shapes:7};')
change('function f77Fight(g){const opening=', 'function f77Fight(g){const originals=g.p.map(p=>p.board),limit=f183Limit(g.settings?.shapes);if(limit!==7)g.p.forEach((p,i)=>p.board=originals[i].slice(0,limit));try{const opening=')
change('return g.result}\nfunction f77CPU', 'return g.result}finally{g.p.forEach((p,i)=>p.board=originals[i])}}\nfunction f77CPU')
change('settings:{...settings,hp:f89HP(settings.hp),arena,difficulty}', 'settings:{...settings,hp:f89HP(settings.hp),arena,difficulty,shapes:f183Limit(settings.shapes)}')
change('tierCap:settings.campaign?settings.campaign:6}', 'tierCap:settings.campaign?settings.campaign:6,combatSlots:f183Limit(settings.shapes)}')
change('<small>Includes you and any friend · last army standing · 125 HP recommended</small>', '<small>Includes you and any friend · last army standing · 125 HP recommended</small><label>Shape mode <select id="f183shapes"><option value="3">3 shapes · 4 reserves</option><option value="5">5 shapes · 2 reserves</option><option value="7">7 shapes · original</option></select></label><small>All seven slots remain available to build and fuse. Only the leftmost selected slots fight. Host chooses for everyone.</small>')
change("$('f124arena').value=f124Arena(f77Settings.arena);", "$('f124arena').value=f124Arena(f77Settings.arena);$('f183shapes').value=f183Limit(f77Settings.shapes);")
change("f77Settings={hp,arena:f124Arena(+$('f124arena').value),", "f77Settings={hp,shapes:f183Limit(+$('f183shapes').value),arena:f124Arena(+$('f124arena').value),")
# The battle engine snapshots only deployed recruits; the original construction arrays survive intact.
line('f77Render=function(){if(!f77)return;const d=f77,v=f86View();',lambda x:x.replace('const groups=f77Combos(p.board).groups;','const active=f183Active(p.board,v.settings.shapes),groups=f77Combos(active).groups;').replace('f126Title(p.board)','f126Title(active)').replace('<small>YOUR BUILD</small>','<small>YOUR BUILD · ${f183Limit(v.settings.shapes)} SHAPE MODE</small>').replace('class="f86slot" data-drop="party" data-i="${i}" data-label="${i+1}"','class="f86slot ${i>=f183Limit(v.settings.shapes)?\'f183reserve\':\'\'} ${i===f183Limit(v.settings.shapes)?\'f183boundary\':\'\'}" data-drop="party" data-i="${i}" data-label="${i+1}"').replace('<div class="f86bottom"><span class="f86summary"','${f183Limit(v.settings.shapes)<7?`<small class="f183legend">⚔ Slots 1–${f183Limit(v.settings.shapes)} fight · ${f183Limit(v.settings.shapes)+1}–7 reserve / fusion</small>`:\'\'}<div class="f86bottom"><span class="f86summary"'))
line('const f99RenderBefore=f77Render;f77Render=function()',lambda x:x.replace('const p=v.me,groups=', 'const p=v.me,b=f183Active(p.board,v.settings.shapes),groups=').replace('f104LinkGroups(p.board)','f104LinkGroups(b)').replace('f77Combos(p.board)','f77Combos(b)').replace('f159Fresh(d,groups,p.board)','f159Fresh(d,groups,b)').replace('f99ArmyPower(p.board)','f99ArmyPower(b)').replace('f99PowerHTML(p.board)','f99PowerHTML(b)').replace('f159Celebrate(root,fresh,p.board)','f159Celebrate(root,fresh,b)'))
line('function f86Tile(u,zone,i,combat=false)',lambda x:x.replace('f86View()?.me?.board||[]','f183Active(f86View()?.me?.board||[],f86View()?.settings?.shapes)').replace("if(!combat&&zone==='party'&&u.co===10)","if(!combat&&zone==='party'&&u.co===10&&i<f183Limit(f86View()?.settings?.shapes))").replace("zone==='party'?f130Protection(board,board[i]||u):0","zone==='party'&&i<board.length?f130Protection(board,board[i]):0"))
line('function f91Paint()',lambda x:x.replace('const order=f92TargetOrder(p.board),pending=f77Combos(p.board,true).pending;', 'const active=f183Active(p.board,f86View().settings.shapes),order=f92TargetOrder(active),pending=f77Combos(active,true).pending;').replace('const safe=f133Protected(u,p.board)', "if(+b.dataset.i>=active.length){label.textContent='RES';label.title='Reserve: building and fusion only';b.classList.remove('f92first');b.querySelector('.f94pending')?.remove();return;}const safe=f133Protected(u,active)").replace('f113AggroText(u,p.board)','f113AggroText(u,active)').replace('f113TargetChance(u,p.board)','f113TargetChance(u,active)'))
# Active inspection calculates against deployed units only. Reserve inspection is separate.
line('function f86Inspect(zone,i)',lambda x:x.replace('if(!u)return;const rawPreview=', 'if(!u)return;const active=f183Active(p.board,v.settings.shapes);if(zone===\'party\'&&i>=active.length)return f183ReserveInspect(u,i,p);const rawPreview=').replace('f117Counts(p.board)','f117Counts(active)').replace('f130Protection(p.board,u)','f130Protection(active,u)').replace('f133Protected(u,p.board)','f133Protected(u,active)').replace('f113TargetChance(u,p.board)','f113TargetChance(u,active)').replace('f77Combos(p.board)','f77Combos(active)').replace("zone==='party'?p.board:v.other.prev","zone==='party'?active:v.other.prev").replace('f104Borrow(u,p.board)','f104Borrow(u,active)').replace('f122ReviveRates(p.board)','f122ReviveRates(active)').replace('f104LinkText(p.board)','f104LinkText(active)'))
# The AI still values all seven for fusion, but only the deployed prefix for combat.
change('function score(b){const key=b.map(u=>[u.sh,u.co,u.n,u.lv,u.a,u.h].join(\',\')).join(\';\');if(cache.has(key))return cache.get(key);const combo=', 'function score(b){const key=b.map(u=>[u.sh,u.co,u.n,u.lv,u.a,u.h].join(\',\')).join(\';\');if(cache.has(key))return cache.get(key);const full=b;b=f183Active(b,g.settings.shapes);const combo=')
change('value+=fusionPotential(b);if(pursuing){for(const u of b)', 'value+=fusionPotential(full);value+=full.slice(b.length).reduce((s,u)=>s+4+.08*(u.a+u.h)+2*(u.lv-1),0);if(pursuing){for(const u of full)')
change('const result=f127Optimize(p.board);','const result=f127Optimize(p.board,p.combatSlots);')
change('function f127Optimize(b){\n const initial=f99ArmyPower(b).total', 'function f127Optimize(b,limit=7){\n const active=x=>f183Active(x,limit);const initial=f99ArmyPower(active(b)).total')
change('const value=f99ArmyPower(order,wild?f99RawCombos(order):f77Combos(order)).total;', 'const a=active(order),value=f99ArmyPower(a,wild?f99RawCombos(a):f77Combos(a)).total;')
change('fast:f99ArmyPower(x.b,f77Combos(x.b,false,true)).total','fast:f99ArmyPower(active(x.b),f77Combos(active(x.b),false,true)).total')
change('consider(x.b,f99ArmyPower(x.b).total)','consider(x.b,f99ArmyPower(active(x.b)).total)')
change('formations:changed?f140FormationChanges(b,p.board):[]','formations:changed?f140FormationChanges(f183Active(b,g.settings.shapes),f183Active(p.board,g.settings.shapes)):[]')
change('const evalBoard=board=>{const c=f77Combos(board,false,true);return {c,power:f99ArmyPower(board,c).total}};', 'const evalBoard=board=>{board=f183Active(board,p.combatSlots);const c=f77Combos(board,false,true);return {c,power:f99ArmyPower(board,c).total}};')
change('if(b.length>=2&&b.length<7){\n  const goal=f148Coach', 'if(b.length>=2&&b.length<7&&f183Limit(p.combatSlots)===7){\n  const goal=f148Coach')
change('JSON.stringify([p.gold,p.tier,p.tierCap,p.tierSince,p.roundNow,p.board,p.shop,p.held])','JSON.stringify([p.combatSlots,p.gold,p.tier,p.tierCap,p.tierSince,p.roundNow,p.board,p.shop,p.held])')
# Easy CPU can promote reserves into combat without changing its normal buying behavior.
change("if(act({act:'hold',i:best.i}))yield;}act({act:'ready'});\n}","if(act({act:'hold',i:best.i}))yield;}if(f183Limit(g.settings.shapes)<7){for(let pass=0;pass<2;pass++){const b=p.board,cap=f183Limit(g.settings.shapes),power=x=>f99ArmyPower(f183Active(x,cap),f77Combos(f183Active(x,cap),false,true)).total;let best=null,v=power(b);for(let i=cap;i<b.length;i++)for(let j=0;j<cap;j++){const x=b.slice();x.splice(j,0,x.splice(i,1)[0]);const w=power(f120Preview(x));if(w>v){best={act:'move',i,j};v=w}}if(!best||!act(best))break;yield;}}act({act:'ready'});\n}")
# Add mode helper declarations before the engine and CSS for the reserve boundary.
marker='const F77_SH='
assert s.count(marker)==1
s=s.replace(marker,(root/'modes183.js').read_text(encoding='utf-8')+'\n'+marker,1)
css='''<style>.f86party>.f183reserve{border-style:dashed!important;background:rgba(115,127,156,.16)!important}.f86party>.f183boundary{box-shadow:-4px 0 0 -1px #a5b8d1}.f183reserve .f86tile{filter:saturate(.74)}.f183reserve .f92target{color:#b7c9e4}.f183legend{font-size:10px;color:#becde0;text-align:center;line-height:1.1}</style>'''
s=s.replace('</style>',css[7:-8]+'</style>',1)
p.write_text(s,encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='555fab9e98ff97df44dadab400032bd15c9811365b3f22bfdcdb215cbcc260bf','Unexpected release HTML hash'
print('ROOTED v1.83',hashlib.sha256(p.read_bytes()).hexdigest())
