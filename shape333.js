// Shape-only difficulty: early shop access, base corner level, length and skipped levels.
function r333ShopTier(c){const tier=F112_SHAPE_WEIGHTS.findIndex(w=>w&&w[c-1]>0);return tier>0?tier:5;}
function r333HostRank(c){const tier=r333ShopTier(c);return tier<=2?0:tier<=4?1:2;}
function r333ShapeDifficulty(e){const ss=e.ss,n=ss.length,lo=Math.min(...ss),hi=Math.max(...ss),tier=r333ShopTier(hi),d=Math.abs(ss[1]-ss[0]),peak=e.key.startsWith('shape:Pyramid:'),inverted=peak&&ss[0]>ss[1];
 if(e.family==='Shape hosts'){const rank=r333HostRank(+e.key.split(':')[1]);return {rank,reason:'Three matching recruits; first available in shop tier '+tier+'. Matching one shape is simpler than alternating two.'};}
 if(e.family==='Shape alliances'){const pair=e.key.split(':')[1].split(',').map(Number),rank=1+Math.max(...pair.map(r333HostRank));return {rank,reason:'Two different shapes in alternating order. One rarity above the rarer matching-shape host; highest required shop tier '+r333ShopTier(Math.max(...pair))+'.'};}
 if(peak){const score=.55*(lo-1)+.95*(n-5)+1.8*(d-1)+.20*(tier-1)+(inverted?.45+.12*(hi-lo):0),rank=Math.min(d===1?3:4,2+[1.9,4].filter(t=>score+1e-8>=t).length);return {rank,score,reason:(inverted?'Inverted pyramid':'Pyramid')+'; base '+lo+', '+n+' recruits, step '+d+', highest required shop tier '+tier+'. '+(inverted?'Repeated larger outer shapes increase difficulty. ':'')+'Pyramids start at Rare; consecutive patterns never exceed Epic.'};}
 const score=.52*(lo-1)+1.1*(n-3)+1.8*(d-1)+.25*(tier-1),rank=Math.min(d===1?3:4,[1.6,3,4.5,5.5].filter(t=>score+1e-8>=t).length);return {rank,score,reason:'Ladder; base '+lo+', '+n+' recruits, step '+d+', highest required shop tier '+tier+'. Ascending and descending versions share the same difficulty; only skip-level ladders can be Legendary.'};
}
function r332ShapeRank(e){return r333ShapeDifficulty(e).rank;}
