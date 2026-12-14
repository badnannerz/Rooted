// v1.70: actionable recruitment advice, evaluated with the real formation resolver.
function f170Coach(p){
 const b=p.board||[], gold=Number(p.gold)||0, shop=[...(p.shop||[]).map(u=>({u,held:false})),...(p.held?[{u:p.held,held:true}]:[])], opts=[], waits=[];
 const evalBoard=board=>{const c=f77Combos(board,false,true);return {c,power:f99ArmyPower(board,c).total}};
 const old=evalBoard(b), label=u=>F77_CO[u.co]+' '+F77_SH[u.sh]+' '+(u.co===10?'wild':u.n)+(u.lv>1?' '+(u.lv===2?'Gold':'Platinum'):''), signature=g=>f95Label(g)+'/'+(g.shapeRecipe||'')+'/'+(g.numberRecipe||'');
 const oldGroups=new Map(old.c.groups.map(g=>[signature(g),g.ix.length]));
 function offer(board,cost,text,u,affordable=true,kind='buy'){
  const next=f120Preview(board), v=evalBoard(next), delta=v.power-old.power, gain=Math.round(delta), fused=next.length<board.length;
  if(delta<=Math.max(1,kind==='replace'?old.power*.045:old.power*.008))return;
  const fresh=v.c.groups.filter(g=>g.name!=='Freestyle'&&g.ix.length>(oldGroups.get(signature(g))||0)).sort((a,b)=>f159Rank(b)-f159Rank(a)||b.ix.length-a.ix.length);
  const lost=old.c.groups.filter(g=>g.grand&&!v.c.groups.some(h=>h.grand&&signature(h)===signature(g)&&h.ix.length>=g.ix.length));
  if(lost.length&&delta<old.power*.18)return;
  const detail=(fused?' Auto-fusion → '+next.length+(next.length===1?' recruit.':' recruits.'):'')+(fresh.length?' '+f95Label(fresh[0])+' ×'+fresh[0].ix.length+'.':'')+(lost.length?' Loses '+f95Label(lost[0])+'.':'');
  const entry={score:delta/(1+Math.max(0,cost)*.14),text:text+' ('+Math.max(0,cost)+'g; est. +'+gain+' power).'+detail,match:x=>!!u&&x.id===u.id,kind,gain,cost};
  (affordable?opts:waits).push(entry);
 }
 for(const {u,held} of shop){const cost=f102Cost(u),verb=held?'Buy held ':'Buy ';
  if(b.length<7){for(let j=0;j<=b.length;j++){const a=b.slice();a.splice(j,0,u);offer(a,cost,verb+label(u)+' at slot '+(j+1),u,gold>=cost);}}
  else{for(let i=0;i<b.length;i++){const a=b.slice();a.splice(i,1);const sold=f120Preview(a);if(sold.length!==a.length)continue;const net=cost-f106Sell(b[i]);for(let j=0;j<=sold.length;j++){const test=sold.slice();test.splice(j,0,u);offer(test,net,'Sell slot '+(i+1)+', then '+verb.toLowerCase()+label(u)+' at slot '+(j+1),u,gold>=net,'replace');}}}
 }
 for(let i=0;i<b.length;i++)for(let j=0;j<b.length;j++)if(i!==j){const a=b.slice();a.splice(j,0,a.splice(i,1)[0]);offer(a,0,'Move slot '+(i+1)+' to slot '+(j+1),null,true,'move');}
 if(b.length>0&&b.length<7)for(let i=0;i<b.length;i++)for(const pair of f87Split(p,'party',i)){const a=b.slice();a.splice(i,1,...pair.map((u,k)=>({...u,id:900000000+i*2+k})));offer(a,pair.cost,'Split slot '+(i+1)+' by '+pair.scope,null,true,'split');}
 const rank=(a,z)=>z.score-a.score, unique=a=>{const seen=new Set();return a.sort(rank).filter(x=>{const key=x.kind+'|'+x.text.split(' at slot ')[0].split(' to slot ')[0];if(seen.has(key))return false;seen.add(key);return true;});};
 const good=unique(opts), later=unique(waits), best=good[0];
 if(best)return {text:'Recommended: '+best.text,match:best.match,alternatives:good.slice(1,3).map(x=>x.text)};
 if(later.length){const x=later[0];return {text:'Save gold: '+x.text+' Need '+Math.max(0,x.cost-gold)+'g more.'+(!p.held&&b.length<7?' Consider holding the recruit.':''),match:x.match,alternatives:[]};}
 const cap=p.tierCap??6, tier=p.tier||1, upgrade=f77Upgrade(p), forms=old.c.groups.filter(g=>g.name!=='Freestyle').sort((a,z)=>f159Rank(z)-f159Rank(a)||z.ix.length-a.ix.length), g=forms[0];
 if(tier<cap&&gold>=upgrade&&b.length>=Math.min(3,tier+1))return {text:'Progression: upgrade shop to Tier '+(tier+1)+' ('+upgrade+'g) for rarer shapes and larger populations. No clear immediate power gain in shop.',match:()=>false,alternatives:[]};
 if(b.length>=2&&b.length<7){
  const goal=f148Coach({...p,shop:[],held:null}), maxN=F102_HI[tier]||3, maxShape=Math.min(7,tier+1), colors=Array.from({length:13},(_,i)=>i).filter(co=>co===10?tier>=4:co>=9?tier>=5:co>=6?tier>=3:[0,1,3].includes(co)||tier>=2);let reachable=false;
  if(goal?.text?.startsWith('Goal: ')&&goal.match)outer:for(let sh=1;sh<=maxShape;sh++)for(let n=1;n<=maxN;n++)for(const co of colors){if(goal.match({id:-1,sh:F83_CORNERS.indexOf(sh),co,n,lv:1})){reachable=true;break outer;}}
  if(reachable)return {text:goal.text+' Not currently in the shop.',match:()=>false,alternatives:[]};
 }
 return {text:g?'Goal: preserve '+f95Label(g)+' ×'+g.ix.length+'. Seek a stronger matching recruit, higher population, or an evolved core. No clear immediate upgrade.':b.length?'Goal: build around equal numbers, matching colors or a three-shape pattern. No clear immediate upgrade.':'Recruit a unit when you have 3g; matching numbers and colors are easy early goals.',match:()=>false,alternatives:[]};
}
let F170_CACHE={key:'',value:null};
f99Hint=function(p){const key=JSON.stringify([p.gold,p.tier,p.tierCap,p.tierSince,p.roundNow,p.board,p.shop,p.held]);if(key!==F170_CACHE.key)F170_CACHE={key,value:f170Coach(p)};return F170_CACHE.value;};
// Current progression, not the obsolete all-Platinum tournament rankings.
f154EndgameGuide=function(){return '<details data-f154-endgame open><summary><b>Strategy guide · practical progression</b></summary><p><b>Early:</b> equal numbers, tribes, Chromatic or alternating shapes. Buy affordable recruits and keep multiple traits aligned; do not force a rare recipe.</p><p><b>Mid:</b> build a five-slot core. Example shapes 1–2–3–2–1, numbers 1–4–7–4–1, alternating Green/Purple: a Grand when all three traits align. A stronger population pattern can beat a higher-corner army. Upgrade the shop when your board is stable.</p><p><b>Late:</b> choose between extending a ladder and evolving its strongest recruits. Gold and Platinum scale more with population; do not sacrifice useful numbers solely to evolve. Same-shape high-corner armies gain Cohesion Mastery; wide-contrast alternation strengthens its tactical specialty (Circle–Heptagon or Circle–Hexagon), while high-corner pairs have stronger raw stats.</p><p><b>Endgame:</b> advanced pyramids, inverted pyramids, seven-slot Grands or a five-unit evolved core with two supports. Example inverted exponential numbers 25–5–1–5–25; 125–25–5–25–125 requires Gold/Platinum ends. These are examples, not a current tournament ranking. Shop availability, opponent and evolution matter.</p><p><b>Coach:</b> compares legal purchases, replacements, moves and selective army splits using the actual formation resolver and estimated Army Power. Gold, sale credits, automatic fusion and lost Grands are considered. Power is a heuristic, not a predicted win rate; splash, counters and opponent positioning can change outcomes. The shop upgrade is a progression suggestion, not a combat-power increase.</p></details>';};
