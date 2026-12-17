const R326_COST=[1,1,2,1,2,2,2.8,2.8,2.8,4.2,5.8,5.5,4.5,3.25,3.25,3.25,3.25,3.25,3.25,3.8,3.8,3.8],R326_SHAPE=[0,1,1,1.2,1.55,1.8,2.05,2.3,2.55,2.8,3.05],R326_GRAND='222222233333333333333333334344333333333333434433334344344434333222222233333333333333333334444333333333334434433434344344434333222222222222222222222223222222222222222322222222222222222232333222222222222222222222223222222222222222322222222222222222232333222222222323222232232223222222223322222322222222222222222232333222222222222222222222222222222222222222222222222222222222222223';
const r326Band=(score,cuts,start=0)=>start+cuts.filter(c=>score>c+1e-7).length;
const r326Pair=(a,b)=>2*Math.min(a,b)+1.35*Math.max(a,b);
const r326Sum=a=>a.reduce((n,x)=>n+x,0)+.35*Math.max(...a);
function r326ArcRank(k){const d=P261_ARC.find(x=>x[0]===k);return d?r326Band(R326_COST[d[2]]+r326Sum(d.slice(3,6).map(n=>R326_SHAPE[n])),[9.58,11.2425],2):2;}
function r324Rarity(e){const key=e.key.split(':'),C=R326_COST,S=R326_SHAPE;let r=0;
 if(e.family==='Tribes')r=r326Band(3*C[+key[1]],[6,8.4,11.4,13.5]);
 else if(e.family==='Color alliances')r=r326Band(r326Pair(...key[1].split(',').map(n=>C[+n])),[8.075,10.73,12.17,13.925]);
 else if(e.family==='Grand'){const mask=key[2].split(',').reduce((m,n)=>m|(1<<+n),0);r=Number(R326_GRAND[+key[1]*63+mask-1]??2);}
 else if(e.family==='Shape hosts')r=r326Band(3*S[+key[1]],[3.6,6.15,7.65,8.4]);
 else if(e.family==='Shape alliances')r=r326Band(r326Pair(...key[1].split(',').map(n=>S[+n])),[5.105,6.3675,7.7175,8.7175]);
 else if(e.family==='Ladders & pyramids')r=r326Band(r326Sum(e.ss.map(n=>S[n])),[7.88,10.68,13.48,15.8675]);
 else if(e.family==='Links')r=r326Band(r326Sum([+key[1],...key[2].split(',').map(Number)].map(n=>C[n])),[10.425,12.17,13.88,15.175]);
 else if(e.family==='Arcane')r=r326ArcRank(key[1]);
 else if(e.family==='Mythic')r=e.key.includes('Infinite Weave')||e.key.includes('Chromatic Convergence')?3:4;
 else if(e.key==='twilight')r=4;
 return R325_NAMES[Math.max(0,Math.min(4,r||0))];}