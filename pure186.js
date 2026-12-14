// ROOTED Pure prototype: no population, strict evolution, independent ruleset.
const P186_EVO=[0,1,3.5,10];
function p186Stats(lv){const a=10*P186_EVO[lv];return {a,h:2*a};}
function p186Normalize(u){return Object.assign(u,{n:1},p186Stats(u.lv));}
F104_HP=[0,1,1.05,1.10,1.15,1.20,1.25,1.30];
// Base values are per individual, with no population scaling or accumulated merge stats.
f86Base=(n,lv,co)=>p186Stats(lv);
f148Intrinsic=(n,lv,co)=>p186Stats(lv).a;
f117Stats=(u,count)=>p186Stats(u.lv);
f117Counts=b=>b.map(()=>1);
f117Label=u=>'';
f110WildNumbers=b=>b.map(u=>({...u,n:1}));
f123WildNumbers=f110WildNumbers;
f110FusionCompatible=us=>us.length>0&&us.every(u=>u&&u.sh===us[0].sh&&u.co===us[0].co&&u.lv===us[0].lv);
f100FusionRule=()=> 'IDENTICAL';
const p186Fuse=f80Fusion;
f80Fusion=(b,i,ids,mode)=>{const u=p186Fuse(b,i,ids,mode);return u?p186Normalize(u):null;};
f127SafeOrder=b=>!b.some((u,i)=>u.lv<3&&i+2<b.length&&f110FusionCompatible(b.slice(i,i+3)));
const p186Shop=f77Shop;
f77Shop=(g,p,kept=[])=>{p186Shop(g,p,kept);p.shop.forEach(p186Normalize);};
const p186Merge=f121Merge,p186Split=f87Split;
f121Merge=(p,z,i,j,op='add',scope='shape')=>{if(![1,4,5].includes(f121Mask(scope)))return null;const u=p186Merge(p,z,i,j,op,scope);return u?p186Normalize(u):null;};
f87Split=(p,z,i)=>p186Split(p,z,i).filter(pair=>[1,4,5].includes(f121Mask(pair.scope))).map(pair=>{pair.forEach(p186Normalize);return pair;});
// Half-health revival is actual HP rather than rounded population.
f122Raise=(queue,tick)=>{const events=[],survivors=new Set(queue.flatMap(x=>x.candidates).filter(x=>x.u.h>0).map(x=>x.u));for(const {target,candidates} of queue){if(target.h>0)continue;const source=candidates.find(x=>survivors.has(x.u)&&x.u.h>0&&!x.u.revivedUsed);if(!source)continue;source.u.revivedUsed=true;target.stack=1;target.h=target.max*Math.min(1,source.rate);target.armor=0;target.wound=0;target.brownAtk=0;target.next=f131Next(target,Math.ceil(tick+420/f104Speed(target))-1);f117Refresh(target);events.push({id:target.id,source:source.u.id,heal:target.h,revived:1,resurrection:true,rate:source.rate});}return events;};
// Classic Grand identities now require their preferred shape recipe plus their alternating colors.
f148Candidates=b=>{const out=[];for(let i=0;i<b.length;i++)for(let j=i+4;j<=b.length;j++){const a=b.slice(i,j),n=a.length,sh=f148Shape(a.map(u=>F83_CORNERS[u.sh]));if(!sh)continue;const match=f148Pair(a,true,pair=>F148_GRANDS[pair]?.[1]===sh),ix=Array.from({length:n},(_,k)=>i+k),elite=a.every(u=>u.lv>=2);const make=(row,pair,cs)=>({name:row[0],ix,bonus:{a:0,h:0,armor:0},scale:n,key:'grand:'+row[0]+':'+a.map(u=>u.id).join(','),grand:true,effect:row[3],ability:row[4],detail:row[5],shapeRecipe:sh,shapeVariation:f160Variation(a.map(u=>F83_CORNERS[u.sh])),numberRecipe:'pure',elite,strength:(1+.06*(n-4))*(elite?1.15:1),pair,matchColors:cs,counter:row[6],weak:row[7]});if(match)out.push(make(F148_GRANDS[match.pair],match.pair,match.c));if(sh==='peak'&&n>=5&&a.every((u,k)=>!u.f144Rainbow&&u.co===(k===(n-1)/2?12:Math.abs(k-(n-1)/2)===1?9:11)))out.push(make(['Trinity of Twilight','','','twilight','Eternal Covenant','Center heals; Umbral guardians protect the outer Spectral units.','Attrition','Splash and wounds'],'twilight',[11,9,12]));}const chosen=[];for(const g of out.sort((a,b)=>b.ix.length-a.ix.length||Number(b.pair==='twilight')-Number(a.pair==='twilight')||a.ix[0]-b.ix[0]))if(!chosen.some(h=>h.ix.some(i=>g.ix.includes(i))))chosen.push(g);return chosen;};
f148AddCombos=(b,groups,buffs,names)=>{for(const g of f148Candidates(b)){const lv=Math.min(...g.ix.map(i=>b[i].lv)),v=g.ix.length*.75*P186_EVO[lv]**.5;g.bonus={a:v,h:v,armor:v/2};g.coordinationTier=lv;groups.push(g);names.push(g.name);for(const i of g.ix)for(const k of ['a','h','armor'])buffs[i][k]+=g.bonus[k];}};
// No number formations: scale positional stat rewards down to the fixed stat budget.
const p186Raw=f99RawCombos;
f99RawCombos=(b,preview=false)=>{const c=p186Raw(b.map(u=>({...u,n:1})),preview);for(const g of c.groups){const factor=g.mythic?.20:g.grand?1:g.tribe!==undefined?.60:.45;for(const k of ['a','h','armor','strike','splash','heal','counter','boost','altBoost'])if(typeof g.bonus[k]==='number'){const old=g.bonus[k],v=old*factor;g.bonus[k]=Number(v.toFixed(3));if(['a','h','armor'].includes(k))for(const i of g.ix)c.buffs[i][k]+=g.bonus[k]-old;}}return c;};
const p186Label=f95Label;
f95Label=g=>g.grand?g.name+(g.shapeVariation||''):p186Label(g);
const p186Reason=f139Reason;
f139Reason=(g,b,c)=>g.grand?`${g.ability}: ${g.detail} · Shape recipe and alternating colors. Strong against ${g.counter}; weak against ${g.weak}.`:g.mythic?'At least five evolved recruits with the matching shape and color recipe.':g.prism?'Rainbow and an ordinary color connected through a Brown-style bridge. Rainbow does not copy stats.':p186Reason(g,b,c);
f87Name=u=>`${F77_CO[u.co]} ${F77_SH[u.sh]} ${F171_TIERS[u.lv]}`;
f104LinkText=b=>f104Links(b).map(l=>l.prism?'Prismatic Link: grants the recipient the prismatic color package.':`${F77_CO[l.l.co]} ↔ ${F77_CO[l.m.co]} ↔ ${F77_CO[l.r.co]}: share active color powers.`).join(' · ');
// CPU/coach prioritize actual matching color+shape+evolution instead of population.
f148Coach=p=>{const b=p.board||[],shop=[...(p.shop||[]),...(p.held?[p.held]:[])],cap=p.combatSlots||7,score=x=>f99ArmyPower(f183Active(x,cap),f77Combos(f183Active(x,cap),false,true)).total;let best=null;for(const u of shop)if(b.length<7)for(let j=0;j<=b.length;j++){const a=b.slice();a.splice(j,0,u);const s=score(f120Preview(a))+b.filter(v=>v.lv<3&&f110FusionCompatible([v,u])).length*10;if(!best||s>best.s)best={u,j,s};}return best?{text:`Consider ${f87Name(best.u)} at slot ${best.j+1}. Match three identical shapes and colors to evolve.`,match:u=>u.id===best.u.id}:{text:'Arrange shape and color formations; save identical recruits for evolution.',match:()=>false};};
// Lab and guide: no editable population. Legacy n exists only as a constant for serialization.
const p186LabUnit=f171Unit;
f171Unit=(s,c,n,l)=>p186Normalize(p186LabUnit(s,c,1,l));
for(const b of f172Teams)b.forEach(p186Normalize);
const p186LabRender=f171LabRender;
f171LabRender=function(){f171LabBoard.forEach(p186Normalize);p186LabRender();document.querySelectorAll('#fg-lab-controls input[data-fg-edit$=",n"]').forEach(x=>x.closest('label')?.remove());};
const p186Panel=f174Panel;
f174Panel=function(){const t=document.createElement('template');t.innerHTML=p186Panel();t.content.querySelectorAll('details').forEach(d=>{if(d.querySelector('[data-fg-quick-select="num"]'))d.remove();});return t.innerHTML.replace('Rainbow population becomes 1.','Rainbow is a color wildcard.').replaceAll('numbers, colors','colors');};
const p186Catalog=f171Catalog;
f171Catalog=function(){if(f171CatalogCache?.p186)return f171CatalogCache;const rows=p186Catalog().filter(e=>!['number','dual'].includes(e.family)).map(e=>({...e,ns:e.ss.map(()=>1),detail:e.family==='grand'?'Match the illustrated shape pattern and color alliance.':e.family==='mythic'?'Five or more evolved recruits in the illustrated shape and color arrangement.':e.detail,extra:e.family==='grand'?'':e.extra}));const valid=rows.filter(e=>{const b=f171Board(e.ss,e.ns,e.cs,e.lv),c=f77Combos(b,false,true);return [...c.groups,...f104LinkGroups(b)].some(g=>g.ix.length===b.length&&f171GroupMatch(g,e.match)&&(e.family!=='grand'||g.name===e.name));});valid.forEach((e,i)=>e.id=i);valid.p186=true;return f171CatalogCache=valid;};
f171Evolution=()=>f171Card('Pure evolution',f171Art([1,2,3].map(l=>f171Unit(1,4,1,l)))+'<p>Three adjacent recruits of exactly the same shape, color and tier fuse automatically. Three Normal → Gold; three Gold → Platinum. Rainbow does not substitute. All tiers retain their color abilities.</p><p>Base attack: 10 / 35 / 100; base health: 20 / 70 / 200 before shape and color modifiers.</p>');
f171Economy=()=>f171Card('Pure recruitment',f171Table(['Tier','New shape','Shop slots','Secondary odds*'],[1,2,3,4,5,6].map(t=>[t,t===1?'Circle / Lens':F77_SH[F83_CORNERS.indexOf(t+1)],F102_SLOTS[t],F185_SECONDARY[t-1]+'%']))+'<p>*Primary/secondary pool; support colors retain 15% at Tier 3+. Merge or split shape and color for 1g each. No population attribute. Existing prices, income, and rare-color rules remain.</p>');
f171Shapes=()=>f171Card('Shape and initiative',f131AttackGuide()+'<p>Each Normal recruit starts at 10 ATK and 20 HP. Each additional corner adds 5% base health; Gold and Platinum multiply intrinsic stats. Shapes retain their attack timing and aggro.</p>');
f171Play=()=>f171Card('ROOTED Pure', '<p>Choose 3, 5 or 7 deployed shapes. All seven slots can build, merge and fuse. Arrange colors and shapes for bonuses. Three adjacent identical recruits of the same tier evolve. Hold a recruit in the Lab to toggle its grey taunt shield. No population patterns.</p>');
f171Strategy=()=>f171Card('Pure strategy','<p>Balance shape and color formations with exact-match fusion. Protect key attackers with taunt. Reserve slots let you build future evolutions without sacrificing your current formation.</p>');
const p186Title=f77Title;
f77Title=function(){p186Title();const b=document.querySelector('.f86menu .f86keeper b');if(b)b.textContent='ROOTED PURE · v1.86 prototype';document.querySelector('#f77friend')?.remove();document.querySelector('.f86setup button.primary[style]')?.remove();const setup=document.querySelector('.f86setup');if(setup)setup.insertAdjacentHTML('afterbegin','<p>Numberless prototype · local CPU and Formation Lab. <a href="index.html#formations">Switch to Classic</a></p>');};
// Prevent an incompatible Classic remote game from using Pure rules.
f77Maybe=()=>{};

// Compact truthful Pure help and reward descriptions.
f139Reason=(g,b,c)=>g.grand?`${g.ability}: ${g.detail} · Match the required shape pattern and color alliance.`:g.mythic?'Five or more evolved recruits in the matching shape and color arrangement.':g.prism?'Prismatic link grants borrowed color powers without copying stats.':g.link?'The center bridges the outer recruits and shares their abilities while all live.':`${f95Label(g)} · ${g.ix.length} recruits. ${f79BonusText(g)}${g.ix.some(i=>b[i].co===10)?' Rainbow substitutes for a color.':''}`;
f139Reward=g=>g.link?(g.prism?'Prismatic color package': 'Shared color abilities'):(g.ability?g.ability+' · ':'')+f79BonusText(g);
f171Combat=()=>f171Card('Combat order',f131AttackGuide())+f171Card('Damage and support','<p>Armor absorbs damage before health. A living shape attacks at full strength until defeated. Healing restores lost HP; revival returns a fallen recruit at the appropriate fraction of maximum HP. Shape and color bonuses stack; the strongest identical tactical perk applies. Taunt redirects direct targeting, not splash. Brown links require all three recruits alive.</p>');
const p186ColorGuide=f171Color;
f171Color=c=>c===10?f171Card('Rainbow · color wildcard','<p>Rainbow can fill color formation slots and grants prismatic borrowed powers through a compatible bridge. It has fixed attack and health, and evolves only with two other Rainbow recruits of the same shape and tier.</p>'):p186ColorGuide(c);
const p186PowerGuide=f99PowerHTML;
f99PowerHTML=b=>p186PowerGuide(b).replace('The current equal-population ATK/HP and descending-ladder HP/armor mastery are included directly in the combat-stat estimates. ','');
