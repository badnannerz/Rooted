// First flipped Arcane wave. Anchor orientation is exclusive; companions match corners.
P261_ARC.push(
 ['obsidianhalo','Obsidian Halo',7,1,4,8,'Black Ring gains 9/15/22.5 percentage points of mitigation and 18/30/45% extra retaliation damage.',true],
 ['mercyhalo','Halo of Mercy',6,1,2,6,'When White Ring loses HP, the weakest living companion heals for 12/20/30% of that damage.',true],
 ['thornhalo','Thorn Halo',20,1,5,9,'Olive Ring gains 12/20/30 percentage points of mitigation against attackers already wounded for damaging Olive, and 12/20/30% extra retaliation.',true],
 ['crimsonfocus','Crimson Focus',0,2,3,10,'Red Lens gains 18/30/45% direct damage on the first strike of each action.',true],
 ['sapphirerefraction','Sapphire Refraction',1,2,7,9,'Actual splash HP damage stores 15/25/37.5% as a charge for Blue Lens’s next direct strike; charge caps at 25% max HP.',true],
 ['conduitprism','Conduit Prism',21,2,5,6,'Casal Lens amplifies its native support-copy rates by 15/25/37.5% and gains 6/10/15 percentage points of magic penetration.',true],
 ['rootedward','Rooted Ward',8,3,4,8,'Brown Inverted Triangle and its companions gain 6/10/15 percentage points of general damage mitigation.',true],
 ['twilightcovenant','Twilight Covenant',12,3,2,10,'Astral Inverted Triangle grants its companions 12/20/30 percentage points of retaliation protection; their counters restore 12/20/30% of actual damage to the anchor.',true],
 ['sanctuaryseal','Sanctuary Seal',11,3,5,6,'Healing received by the three members grants armor equal to 15/25/37.5% of actual healing, capped at 25% max HP per battle per member.',true]
);
const p266GuardBefore=p241Guard;p241Guard=function(u){return Math.min(.75,p266GuardBefore(u)+p261Rate(p261Own(u,'obsidianhalo'))*.30+p261Rate(p261Active(u,'rootedward',true))*.20);};
const p266RetaliateBefore=p261Retaliate;p261Retaliate=function(u){return p266RetaliateBefore(u)+p261Rate(p261Own(u,'obsidianhalo'))*.60+p261Rate(p261Own(u,'thornhalo'))*.40;};
const p266ProtectionBefore=f130Protection;f130Protection=function(b,u){const g=p261Active(u,'twilightcovenant',true);return Math.min(1,p266ProtectionBefore(b,u)+(g&&u!==g.anchor?p261Rate(g)*.40:0));};
const p266CopyBefore=p262Copy;p262Copy=function(u,b,fn){return p266CopyBefore(u,b,fn)*(1+p261Rate(p261Own(u,'conduitprism'))*.50);};
const p266PenBefore=p242Pen;p242Pen=function(u,type=p242Native(u)){return Math.min(.85,p266PenBefore(u,type)+(type==='magic'?p261Rate(p261Own(u,'conduitprism'))*.20:0));};
const p266DamageBefore=f97Damage;f97Damage=function(u,v,raw,kind,q=0){const c=p261Own(u,'crimsonfocus'),s=p261Own(u,'sapphirerefraction'),t=p261Own(v,'thornhalo');let m=1,charge=0;if(c&&kind==='direct'&&q===0)m+=p261Rate(c)*.60;if(s&&kind==='direct'&&u.p266Charge>0){charge=u.p266Charge;u.p266Charge=0;}const r=p266DamageBefore(u,v,raw*m+charge,kind,q);if(t&&u.p261OliveWound===v.id&&u.wound>0){r.amount*=1-p261Rate(t)*.40;r.labels.push('THORN HALO');}if(m>1)r.labels.push('CRIMSON FOCUS');if(charge)r.labels.push('SAPPHIRE REFRACTION');return r;};
const p266AfterBefore=p264AfterHit;p264AfterHit=function(u,source,lost,kind,old,enemies,events){p266AfterBefore(u,source,lost,kind,old,enemies,events);if(!(lost>0))return;const g=p261Own(u,'mercyhalo');if(g){const x=g.members.slice(1).filter(x=>x.h>0).sort((a,b)=>a.h/a.max-b.h/b.max||a.order-b.order)[0];if(x)p261Heal(x,lost*p261Rate(g)*.40,enemies,events);}const s=p261Own(source,'sapphirerefraction');if(s&&kind==='splash')source.p266Charge=Math.min(source.max*.25,(source.p266Charge||0)+lost*p261Rate(s)*.50);};
const p266EclipseBefore=p261Eclipse;p261Eclipse=function(v,counter,enemies,events,labels){p266EclipseBefore(v,counter,enemies,events,labels);const g=p261Active(v,'twilightcovenant',true);if(g&&v!==g.anchor&&counter>0){p261Heal(g.anchor,counter*p261Rate(g)*.40,enemies,events);labels.push('TWILIGHT COVENANT');}};
const p266SacredBefore=p261Sacred;p261Sacred=function(boards,events,labels){p266SacredBefore(boards,events,labels);for(const e of events.slice()){if(!(e.heal>0)||e.resurrection)continue;const x=boards.flat().find(u=>u.id===e.id),g=p261Active(x,'sanctuaryseal',true);if(!g||x.h<=0)continue;const a=Math.min(e.heal*p261Rate(g)*.50,Math.max(0,x.max*.25-(x.p266SealArmor||0)));if(a>0){x.armor+=a;x.p266SealArmor=(x.p266SealArmor||0)+a;events.push({id:x.id,buff:a,arcane:true});labels.push('SANCTUARY SEAL');}}};
function p266FlippedRecipe(e){return P261_ARC.some(d=>d[1]===e.name&&d[7]);}
function p266RecipeBoard(e){const b=f171Board(e.ss,e.ns,e.cs,e.lv);if(p266FlippedRecipe(e))for(const u of b)u.flip245=true;return b;}
