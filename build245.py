"""Experimental Duality: one-gold deployed team flip; standard release unchanged."""
from pathlib import Path
import hashlib,sys,subprocess
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve(); archive=Path(sys.argv[2]).resolve()
if '--from-v244' not in sys.argv: subprocess.run([sys.executable,str(root/'build244.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text();assert hashlib.sha256(s.encode()).hexdigest()=='01de70391167192e48d223a95a00b4992e2820a877c9c39b280bbd7d8483fad4'
s=s.replace('v2.44','v2.45 Duality').replace("F171_VERSION='2.44","F171_VERSION='2.45 Duality")
a=s.index('<script type="text/plain" id="f190-pure-engine">');b=s.index('</script>',a);j=s[a:b]
def rep(o,n):
 global j
 assert j.count(o)==1,(o[:180],j.count(o));j=j.replace(o,n,1)
helper=r'''
const P245_NAMES=[null,['Circle','Ring'],['Moon','Lens'],['Triangle','Inverted Triangle'],['Square','Diamond'],['Pentagon','Shield'],['Hexagon','Three-point Star'],['Lightning Bolt','Heptagon'],['Octagon','Four-point Star'],['Ninja Star','Nonagon'],['Star','Decagon']];
const P245_DESC=[null,['Rush: fast heavy attacks','Ring: personal mitigation'],['Moonlight: nearby shields','Lens: focused magic damage'],['Sharpen: personal and adjacent damage','Inverted Triangle: personal and adjacent shields'],['Bulwark: taunt and health aura','Diamond: personal attack amplification'],['Flurry: extra strikes','Shield: personal mitigation, especially follow-ups'],['Blood Link: shared vampirism','Three-point Star: personal vampirism and damage'],['Chain Lightning: jumping strikes','Heptagon: personal magic and general mitigation'],['Bastion: incoming damage reduction','Four-point Star: piercing damage'],['Ricochet: outward hits','Nonagon: collateral damage mitigation'],['Radiance: personal magic damage and retaliation resistance','Decagon: personal and team retaliation protection']];
function p245Flip(u){return !u.speedMode&&!!u.flip245;}
function p245Off(u){const c=p241Corner(u);return u.speedMode?c%2===1:(c===10||c%2===1)!==p245Flip(u);}
function p245Native(u){return u.speedMode||!p245Flip(u)&&p241Corner(u)!==10;}
function p245DefStar(u){return p241Corner(u)===10&&(u.speedMode||p245Flip(u));}
function p245Name(u){return u.speedMode?F77_SH[u.sh]:P245_NAMES[p241Corner(u)][+p245Flip(u)];}
function p245Desc(u){return u.speedMode?P241_DESC[p241Corner(u)].join(' — '):P245_DESC[p241Corner(u)][+p245Flip(u)];}
function p245Key(p,n){return p.board.slice(0,n).map(u=>u.id+':'+(+!!u.flip245)).join(',');}
function p245Board(b,n){return b.map((u,i)=>i<n?{...u,flip245:!u.flip245}:u);}
function p245Poly(n,inner=0){return '<polygon points="'+Array.from({length:n},(_,i)=>{const a=-Math.PI/2+i*2*Math.PI/n,r=inner&&i%2?inner:21;return (24+r*Math.cos(a)).toFixed(2)+','+(24+r*Math.sin(a)).toFixed(2)}).join(' ')+'"/>';}
function p245Art(u,shape){if(u.speedMode)return shape;const c=p241Corner(u);if(c===7&&!p245Flip(u))return '<path d="M32 2 7 27 21 27 15 46 42 18 28 18 29 9Z"/>';if(!p245Flip(u))return shape;return [null,'<path fill-rule="evenodd" d="M24 3A21 21 0 1 0 24 45A21 21 0 1 0 24 3Z M24 13A11 11 0 1 1 24 35A11 11 0 1 1 24 13Z"/>','<path d="M24 2 Q59 24 24 46 Q-11 24 24 2Z"/>','<path d="M2 5 46 5 24 46Z"/>','<path d="M24 2 46 24 24 46 2 24Z"/>','<path d="M3 5 45 5 41 30 24 46 7 30Z"/>',p245Poly(6,9),p245Poly(7),p245Poly(8,10),p245Poly(9),p245Poly(10)][c];}
'''
rep('function p242Native(u){',helper+'\nfunction p242Native(u){')
# Preserve native damage typing; only role-dependent penetration/resistance switches.
rep('p241Corner(u)%2===0&&p242Native(u)===type','!p245Off(u)&&p242Native(u)===type')
rep('p241Corner(u)%2===1&&p242Native(u)===type','p245Off(u)&&p242Native(u)===type')
rep('const odd=F83_CORNERS[u.sh]%2===1;return odd===(kind', 'const odd=p245Off(u);return odd===(kind')
# Do not count the old aura when its source has flipped to the alternate role.
rep('x!==u&&p241Corner(x)===c&&(x.h===undefined','x!==u&&p245Native(x)&&p241Corner(x)===c&&(x.h===undefined')
rep('function p241Damage(u,team){const c=p241Corner(u);return (c===1?p241Tier(u,[.15,.22,.30]):c===3?p241Tier(u,[.20,.30,.40]):0)+p241Aura(team,u,3,[.10,.15,.20],.40);}', '''function p241Damage(u,team){const c=p241Corner(u),alt=p245Flip(u);return (p245Native(u)?(c===1?p241Tier(u,[.15,.22,.30]):c===3?p241Tier(u,[.20,.30,.40]):0):p245Off(u)?p241Tier(u,c===10?[.12,.20,.28]:c===6?[.10,.16,.22]:[.15,.23,.31]):0)+p241Aura(team,u,3,[.10,.15,.20],.40);}''')
rep('p241Corner(u)===4?p241Tier(u,[.15,.22,.30])','p241Corner(u)===4&&p245Native(u)?p241Tier(u,[.15,.22,.30])')
rep('return p241Aura(team,u,2,[.10,.15,.20],.40);','return Math.min(.40,p241Aura(team,u,2,[.10,.15,.20],.40)+(p245Flip(u)&&p241Corner(u)===3?p241Tier(u,[.08,.12,.16]):0)+(team||[]).reduce((n,x)=>n+(x!==u&&p245Flip(x)&&p241Corner(x)===3&&(x.h===undefined||x.h>0)?p214Weight(team,x,u)*p241Tier(x,[.06,.09,.12]):0),0));')
rep('function p241Guard(u){return p241Corner(u)===8?p241Tier(u,[.18,.25,.32]):p241Corner(u)===4?p241Tier(u,[0,.05,.10]):0;}','''function p241Guard(u){const c=p241Corner(u);if(p245Native(u))return c===8?p241Tier(u,[.18,.25,.32]):c===4?p241Tier(u,[0,.05,.10]):0;if(p245Off(u))return 0;return p241Tier(u,c===1?[.10,.15,.20]:c===5?[.10,.16,.22]:c===7?[.08,.13,.18]:c===9?[.06,.10,.14]:[0,0,0]);}''')
rep('p241Corner(u)===6?p241Tier(u,[.05,.075,.10]):0','p241Corner(u)===6?p241Tier(u,p245Flip(u)?[.15,.23,.30]:[.05,.075,.10]):0')
rep('p241Corner(u)===10?p241Tier(u,[.25,.50,1]):0','p245DefStar(u)?p241Tier(u,[.25,.50,1]):p241Corner(u)===10?p241Tier(u,[.10,.20,.35]):0')
rep('x!==u&&p241Corner(x)===10&&(x.h===undefined','x!==u&&p245DefStar(x)&&(x.h===undefined')
rep('const own=p241Corner(u)===5?n:0','const own=p241Corner(u)===5&&p245Native(u)?n:0')
rep('if(c===7){const chosen=[]','if(c===7&&p245Native(u)){const chosen=[]')
rep('if(c===9){const n=u.lv===3?2:1;','if(c===9&&p245Native(u)){const n=u.lv===3?2:1;')
rep('||p241Corner(u)===4,f113Aggro','||p241Corner(u)===4&&p245Native(u),f113Aggro')
rep('if(p241Corner(u)===1)return after===0?8','if(p241Corner(u)===1&&p245Native(u))return after===0?8')
rep('p241Corner(u)===3&&u.lv===3&&u.f148Actions','p241Corner(u)===3&&p245Native(u)&&u.lv===3&&u.f148Actions')
rep('r.amount*=m.mult;if(m.res>0','r.amount*=m.mult;if(p245Flip(v)&&p241Corner(v)===9&&kind===\'splash\')r.amount*=1-p241Tier(v,[.15,.25,.35]);if(p245Flip(v)&&p241Corner(v)===5&&q>0)r.amount*=1-p241Tier(v,[.10,.15,.20]);if(m.res>0')
# Keep estimate and event graphics consistent with actual alternate effects.
rep('sc===1?p241Tier(u,[.20,.30,.40]):0','sc===1&&p245Native(u)?p241Tier(u,[.20,.30,.40]):0')
rep('sc===7?Math.min(2,nOther)','sc===7&&p245Native(u)?Math.min(2,nOther)')
rep('sc===9?Math.min(2,nOther)','sc===9&&p245Native(u)?Math.min(2,nOther)')
rep("if(c241===1)shapeFX.push", "if(c241===1&&p245Native(u))shapeFX.push")
rep("if(c241===3||p241Aura", "if(c241===3&&p245Native(u)||p241Aura")
rep('const {id,sh,co,n,a,h,max,armor,lv,stack,startStack,tauntShield}=u;return {id,sh,co,n,a,h,max,armor,lv,stack,startStack,tauntShield,','const {id,sh,co,n,a,h,max,armor,lv,stack,startStack,tauntShield,flip245,speedMode}=u;return {id,sh,co,n,a,h,max,armor,lv,stack,startStack,tauntShield,flip245,speedMode,')
rep('function f77Shape(u,combat=false){const shape=', 'function f77Shape(u,combat=false){let shape=')
rep('][u.sh];const fill=u.co===10?','][u.sh];shape=p245Art(u,shape);const fill=u.co===10?')
# Labels in individual-unit contexts, preserving formation names based on corner count.
j=j.replace('${F77_SH[u.sh]}','${p245Name(u)}').replace('F77_CO[u.co]+\' \'+F77_SH[u.sh]','F77_CO[u.co]+\' \'+p245Name(u)')
rep("${P241_DESC[p241Corner(u)].join(' — ')}",'${p245Desc(u)}')
# Replace trim/add UI and action with a validated atomic full army flip.
start=j.index("if(m.act==='adjustshape'){");end=j.index("if(m.act==='optimizeorder')",start)
j=j[:start]+"if(m.act==='adjustshape')return false;if(m.act==='flipteam'){const n=f183Limit(g.settings.shapes);if(p.ready||p.gold<1||!p.board.length||m.key!==p245Key(p,n))return false;p.gold--;p.board=p245Board(p.board,n);return true}"+j[end:]
start=j.index('<button data-command="mode-trim"');end=j.index("${mode==='merge'?",start)
j=j[:start]+'''<button data-command="flipteam" title="Flip all deployed shapes · 1 gold" ${p.ready||p.gold<1||!p.board.length?'disabled':''}>↻ Flip team · 1g</button>'''+j[end:]
rep("if(a==='reversearmy'){f77.toolPicks=[];", "if(a==='flipteam'){f77.toolPicks=[];f77.toolMode='';const v=f86View();return f86Send({act:a,key:p245Key(v.me,f183Limit(v.settings.shapes))});}if(a==='reversearmy'){f77.toolPicks=[];")
rep("case 'adjustshape':text=", "case 'flipteam':text='Flipped deployed team for 1g';break;case 'adjustshape':text=")
# Disable adjustment candidates in any remaining planner paths.
rep('function p244Adjusted(p,z,i,delta){','function p244Adjusted(p,z,i,delta){return null;\n')
start=j.index(' function adjustBest(){');end=j.index(' let rolls=0,changed=0;',start)
j=j[:start]+''' function adjustBest(){if(easy||adjustments||p.gold<1||p.board.length<g.settings.shapes)return false;const b=p.board,n=f183Limit(g.settings.shapes),base=score(b),trial=p245Board(b,n);if(score(trial)-base<Math.max(5,base*.02))return false;if(act({act:'flipteam',key:p245Key(p,n)})){adjustments++;return true;}return false;}\n'''+j[end:]
j=j.replace('[u.sh,u.co,u.lv,!!u.tauntShield]','[u.sh,u.co,u.lv,!!u.tauntShield,!!u.flip245]')
# Add individual form controls in Lab; no cost in sandbox.
rep('<div class="fg-tabs p192-size"><span>Size</span>', '''<div class="fg-tabs p245-labflip">${b.map((u,i)=>`<button data-p245-lab="${side},${i}" title="${esc(p245Desc(u))}">${i+1} ↻</button>`).join('')}<button data-p245-lab="${side},all">Flip all</button></div><div class="fg-tabs p192-size"><span>Size</span>''')
j+=r'''
document.addEventListener('click',e=>{const el=e.target.closest?.('[data-p245-lab]');if(!el)return;const [side,i]=el.dataset.p245Lab.split(',');f172Save();const b=f172Teams[+side];if(!b)return;if(i==='all')f172Teams[+side]=p245Board(b,b.length);else if(b[+i])b[+i]={...b[+i],flip245:!b[+i].flip245};f172Invalidate();f173Loaded[+side]=null;f172Side=+side;f171LabBoard=f172Teams[+side];f171LabRender();},true);
'''
rep('<p><b>Trim / Add:</b> For 1g, adjust an army or shop recruit by one corner (1–10). Color, evolution and equipment stay the same. Matching triples may fuse as usual.</p>', '<p><b>Duality · Flip:</b> For 1g, invert every deployed recruit (not reserves). Corner counts, color, evolution and equipment stay the same. Fusion retains the leftmost form. Split outputs use their default form. Damage type remains unchanged; attack/defense role, penetration/resistance and inherent abilities change.</p>')
rep('<h3>Shape identities · Normal / Gold / Platinum</h3>', '<h3>Duality forms</h3>${P245_NAMES.slice(1).map((a,i)=>`<p><b>${a.join(" ↔ ")}</b> — ${P245_DESC[i+1].join(" / ")}</p>`).join(\'\')}<h3>Base shape identities · Normal / Gold / Platinum</h3>')
# Original typed guide's parity description is superseded for the experimental ruleset.
j=j.replace('Odd shapes penetrate their native resistance;', 'Offensive forms penetrate their native resistance;').replace('Even shapes normally attack with their defense type.', 'Defensive forms gain native resistance and attack with their native type; flip preserves that type.')
s=s[:a]+j+s[b:]
# The late beam planner is an extra script, not part of the Pure text engine. It should consider a whole-team flip instead of trim/add.
a=s.index('Pure progression planner, cross-shop');b=s.index('</script>',a);j=s[a:b]
old="for(let i=0;i<b.length;i++)for(const delta of [-1,1]){const u=p244Adjusted(p,'party',i,delta);if(!u)continue;const q=copy(p);q.gold--;q.board[i]=u;emit({act:'adjustshape',z:'party',i,delta,unit:b[i].id},q,`${delta>0?'Add':'Trim'} corner on slot ${i+1}`);}"
assert j.count(old)==1
j=j.replace(old,"if(b.length>=n){const q=copy(p);q.gold--;q.board=p245Board(b,n);emit({act:'flipteam',key:p245Key(p,n)},q,'Flip deployed team');}")
# Determine actual local n binding from planner; n is active count if present.
j=j.replace('[u.sh,u.co,u.lv,!!u.tauntShield]','[u.sh,u.co,u.lv,!!u.tauntShield,!!u.flip245]')
s=s[:a]+j+s[b:]
s=s.replace('</html>','<style>.p245-labflip button{min-width:0;flex:1;padding:4px;font-size:11px}.p245-labflip{gap:3px}</style>\n</html>')
# Global orientation is a player stance; all owned, held and offered units share it.
a=s.index('<script type="text/plain" id="f190-pure-engine">');b=s.index('</script>',a);j=s[a:b]
rep("function p245Key(p,n){return p.board.slice(0,n).map(u=>u.id+':'+(+!!u.flip245)).join(',');}", "function p245Key(p,n){return JSON.stringify([!!p.flip245,p.flipRevision245||0,p.board.map(u=>u.id),p.shop.map(u=>u.id),p.held?.id||0]);}")
rep('function p245Board(b,n){return b.map((u,i)=>i<n?{...u,flip245:!u.flip245}:u);}', r'''function p245Board(b,n=b.length){return b.map((u,i)=>i<n?{...u,flip245:!u.flip245}:u);}
function p245Apply(p){const flag=!p.flip245;p.flip245=flag;p.flipRevision245=(p.flipRevision245||0)+1;const orient=u=>({...u,flip245:flag});p.board=p.board.map(orient);p.shop=p.shop.map(orient);if(p.held)p.held=orient(p.held);return p;}
''')
rep('p.shop=[...kept,...fresh]}','p.shop=[...kept,...fresh].map(u=>({...u,flip245:!!p.flip245}))}')
rep('units.every(u=>u.sh===units[0].sh)}','units.every(u=>u.sh===units[0].sh&&p245Flip(u)===p245Flip(units[0]))}')
rep('if(!a||!b||a.lv!==b.lv||![1,2,3].includes(a.lv))return null;','if(!a||!b||a.lv!==b.lv||p245Flip(a)!==p245Flip(b)||![1,2,3].includes(a.lv))return null;')
rep('return {sh,co,n:1,lv:1,tauntShield:!k&&!!u.tauntShield','return {sh,co,n:1,lv:1,flip245:!!u.flip245,tauntShield:!k&&!!u.tauntShield')
rep("if(p.ready||p.gold<1||!p.board.length||m.key!==p245Key(p,n))return false;p.gold--;p.board=p245Board(p.board,n);return true", "if(g.phase!=='recruit'||p.hp<=0||p.ready||p.gold<1||m.key!==p245Key(p,n))return false;p.gold--;p245Apply(p);return true")
rep('title="Flip all deployed shapes · 1 gold" ${p.ready||p.gold<1||!p.board.length?', 'title="Flip army, bench and shop · 1 gold" ${p.ready||p.gold<1?')
rep('Flipped deployed team for 1g','Flipped army, bench and shop for 1g')
rep('const b=p.board,n=f183Limit(g.settings.shapes),base=score(b),trial=p245Board(b,n);','const b=p.board,n=f183Limit(g.settings.shapes),base=score(b),trial=p245Board(b);')
rep('For 1g, invert every deployed recruit (not reserves). Corner counts, color, evolution and equipment stay the same. Fusion retains the leftmost form. Split outputs use their default form.', 'For 1g, switch the entire army, bench, held recruit and shop to the opposite stance. New offers and split outputs inherit the current stance. Mixed forms cannot merge or fuse. Corner counts, color, evolution and equipment stay the same.')
# Fix the experimental Bolt silhouette: two pointed ends and seven vertices.
rep('M32 2 7 27 21 27 15 46 42 18 28 18 29 9Z','M34 2 7 28 20 28 14 46 42 18 28 18 30 9Z')
# Use a real stance label, not a separate per-unit mode in Arena.
rep('↻ Flip team · 1g</button>', "↻ Flip · 1g</button><span class=\"p245-stance\">${p.flip245?'Inverted':'Original'}</span>")
# Guide text and actual shape name in generic crafting descriptions.
j=j.replace("function f87Name(u){return F77_CO[u.co]+' '+F77_SH[u.sh]", "function f87Name(u){return F77_CO[u.co]+' '+p245Name(u)")
# The lab uses the local team board variable; render buttons from the live selection.
# Each Lab team uses its own board, not the currently selected team.
# UI palette follows the authoritative player state, including remote guest views.
j+=r"""
const p245RenderBefore=f77Render;f77Render=function(){p245RenderBefore();const v=f77&&f86View(),el=document.querySelector('.f91board');if(el&&v?.phase==='recruit'){el.dataset.p245Stance=v.me.flip245?'inverted':'original';}};
"""
s=s[:a]+j+s[b:]
a=s.index('Pure progression planner, cross-shop');b=s.index('</script>',a);j=s[a:b]
rep("[u.sh,u.co,u.lv,!!u.tauntShield,u.n,u.saleCredit??'']","[u.sh,u.co,u.lv,!!u.tauntShield,!!u.flip245,u.n,u.saleCredit??'']")
rep("[p.gold,p.board.map(keyUnit)","[p.gold,!!p.flip245,p.board.map(keyUnit)")
rep("if(b.length>=n){const q=copy(p);q.gold--;q.board=p245Board(b,n);emit({act:'flipteam',key:p245Key(p,n)},q,'Flip deployed team');}","if(b.length>=f183Limit(p.combatSlots)){const q=copy(p);q.gold--;p245Apply(q);emit({act:'flipteam',key:p245Key(p)},q,'Flip entire stance',false);}")
s=s[:a]+j+s[b:]
s=s.replace('</html>','<style>.f91board[data-p245-stance="original"]{background:linear-gradient(155deg,#081b25,#163a38 70%,#0b2929)!important}.f91board[data-p245-stance="inverted"]{background:linear-gradient(155deg,#26100d,#603620 70%,#352018)!important}.p245-stance{font-size:11px;color:#e8cf96;padding:3px 5px}.f91board[data-p245-stance="inverted"] .p245-stance{color:#ffd5a1}</style>\n</html>')
# The late Pure normalization overrides base fusion compatibility.
old="f110FusionCompatible=us=>us.length>0&&us.every(u=>u&&u.sh===us[0].sh&&u.lv===us[0].lv)"
assert s.count(old)==1
s=s.replace(old,old[:-1]+"&&p245Flip(u)===p245Flip(us[0]))")
# Include orientation in fusion confirmation, preventing old confirmations after a flip.
# Stance changes invalidate the old confirmation naturally through the board key.
# The title inside this standalone experiment identifies Duality.
a=s.index('<script type="text/plain" id="f190-pure-engine">');b=s.index('</script>',a);j=s[a:b]
j=j.replace("modal('Formations',`<div class=\"f77\">", "modal('Formations: Duality',`<div class=\"f77\">")
s=s[:a]+j+s[b:]
# Use the actual role in the recruit tooltip, and include stance in the fusion key.
old="[u.id,u.sh,u.co,u.lv,u.n].join(':')"
# Shared reserve script also runs in Classic, where this additional key bit stays zero.
s=s.replace(old,"[u.id,u.sh,u.co,u.lv,u.n,+!!u.flip245].join(':')")
a=s.index('<script type="text/plain" id="f190-pure-engine">');b=s.index('</script>',a);j=s[a:b]
j=j.replace("F83_CORNERS[u.sh]%2?'Offense (+10% damage, −10% HP)'", "p245Off(u)?'Offense (+10% damage, −10% HP)'")
s=s[:a]+j+s[b:]
# Mark experimental build without affecting default rules of the production artifact.
s=s.replace('ROOTED PURE · v2.45 Duality','ROOTED PURE · DUALITY EXPERIMENT')
actual=hashlib.sha256(s.encode()).hexdigest();assert actual=='5b72e9e70ae3cfa90deef0add30f2cf8dd94bf50d21b44aba48f3084a55eac81',actual;print('Duality hash',actual);p.write_text(s)
