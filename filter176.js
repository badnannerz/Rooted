// v1.76: a single color is an inclusive filter; multiple colors retain exact-set selection.
const f176ExactFilter=f175Filtered, f176PresetBefore=f175Presets, f176ResultsBefore=f175PresetResults;
const f176SingleCache=new Map();
f175Filtered=function(){
 const selected=f175FilterColors;if(!selected||selected.size!==1)return f176ExactFilter();
 const color=[...selected][0],n=f175FilterLength,fam=f175FilterFamily,key=[color,n,fam].join(',');let rows=f176SingleCache.get(key);
 if(!rows){const found=new Map(),allowed=e=>fam==='all'||(fam==='grand'?e.family==='grand':e.family!=='grand'),add=e=>{if(e&&allowed(e)&&(!n||e.ss.length===n)&&f175RecipeColors(e).includes(color))found.set(String(e.id),e);};
  for(const source of f171Catalog()){if(!allowed(source))continue;const e=n?f175Sized(source,n):source;if(!e)continue;add(e);if([8,9,10,11,12].includes(color)&&!f175RecipeColors(e).includes(color)){const chosen=new Set([...f175RecipeColors(e),color]);add(f175Flexible(e,chosen));}}
  if(fam!=='grand'&&(!n||n===3)){const ordinary=F77_CO.map((_,c)=>c).filter(c=>f133Ordinary({co:c}));for(const bridge of [8,9,11])for(const donor of ordinary){const prism=new Set([10,bridge,donor]);if(prism.has(color))for(const e of f175Links(prism))add(e);for(const other of ordinary){if(other<=donor)continue;const set=new Set([bridge,donor,other]);if(set.has(color))for(const e of f175Links(set))add(e);}}}
  rows=[...found.values()].sort((a,b)=>a.name.localeCompare(b.name)||a.ss.length-b.ss.length||String(a.id).localeCompare(String(b.id)));f176SingleCache.set(key,rows);if(f176SingleCache.size>32)f176SingleCache.delete(f176SingleCache.keys().next().value);
 }
 f175Variants.clear();for(const e of rows)f175Variants.set(String(e.id),e);return rows.filter(e=>!f175FilterSearch||[e.name,e.family,e.tag,...f175RecipeColors(e).map(c=>F77_CO[c])].join(' ').toLowerCase().includes(f175FilterSearch.toLowerCase()));
};
f175Presets=function(){f176PresetBefore();const el=document.querySelector('#fg175-preset-list');if(!el)return;const heading=Array.from(el.querySelectorAll('b')).find(b=>b.textContent==='Exact colors');if(heading)heading.textContent='Color filter';const hint=Array.from(el.querySelectorAll('p')).find(p=>p.textContent.includes('Add another color to match that exact set.'));if(hint){const c=f175FilterColors;hint.textContent=c===null?'All colors shown. Tap one to find every recipe containing that color.':c.size===0?'No colors selected.':c.size===1?'Showing every recipe containing '+F77_CO[[...c][0]]+', including mixed-color and Grand formations. Add a second color to match that exact color set.':'Only recipes with exactly '+[...c].map(k=>F77_CO[k]).join(' + ')+'.';}};
f175PresetResults=function(){f176ResultsBefore();if(f175FilterColors?.size===1){const el=document.querySelector('#fg175-results');if(el&&!el.querySelector('[data-fg175-load]'))el.innerHTML='<p style="padding:8px">No recipes containing this color match the current size, category or search filters.</p>';}};
