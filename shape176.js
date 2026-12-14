// v1.76: choose the first recruit's corner count without losing the shape pattern.
const f176ShapePanelBefore=f174Panel,f176ShapeChangeBefore=f171Change;
function f176ShapeStarts(b){
 const x=f174Info(b),ss=x.ss,first=ss[0],par=['same','alt','custom'].includes(x.shape)?(f174Parity[f172Side]||x.par):x.par;
 const legal=v=>F83_CORNERS.includes(v)&&(par==='all'||v%2===(par==='odd'?1:0));
 const shift=v=>ss.map(s=>s+v-first),choices=F83_CORNERS.filter(v=>shift(v).every(legal));
 return {x,first,par,legal,shift,choices};
}
f174Panel=function(){
 const t=document.createElement('template');t.innerHTML=f176ShapePanelBefore();const root=t.content.firstElementChild,par=root?.querySelector('[data-fg-quick-select="par"]');if(!par)return t.innerHTML;
 const s=f176ShapeStarts(f171LabBoard),label=v=>`${v} · ${F77_SH[F83_CORNERS.indexOf(v)]}`;
 const controls=document.createElement('div');controls.className='fg-tabs';controls.innerHTML=`<label>Starting shape ${f171Select(s.choices.map(v=>[v,label(v)]),s.first,'data-fg-start-corner="first" aria-label="Starting shape corners"')}</label>`;
 if(s.x.shape==='alt')controls.innerHTML+=`<label>Second shape ${f171Select(F83_CORNERS.filter(v=>v!==s.first&&s.legal(v)).map(v=>[v,label(v)]),s.x.ss[1],'data-fg-start-corner="second" aria-label="Second shape corners"')}</label>`;
 par.closest('label').after(controls);controls.insertAdjacentHTML('afterend','<p>Starting shape is the first recruit. Shifts the entire pattern without changing spacing; descending and inverted patterns start at the high end. Only legal corner counts are offered.</p>');return root.outerHTML;
};
f171Change=function(e){const kind=e.target.dataset.fgStartCorner;if(!kind)return f176ShapeChangeBefore(e);const b=f171LabBoard,s=f176ShapeStarts(b),v=+e.target.value;let values;if(kind==='first'&&s.choices.includes(v))values=s.shift(v);if(kind==='second'&&s.x.shape==='alt'&&v!==s.first&&s.legal(v))values=s.x.ss.map((_,i)=>i%2?v:s.first);if(values&&f174Apply(b,'sh',values))f174Messages[f172Side]='Shape pattern updated; numbers, colors and evolution preserved.';else f174Messages[f172Side]='This starting shape does not fit the current pattern.';f171LabRender();};
// One direction toggle: invert symmetric pyramids rather than reversing their identical sequence.
const f176ShapesBefore=f174Shapes;
f174Shapes=function(b,kind,par){if(kind!=='reverse')return f176ShapesBefore(b,kind,par);const x=f174Info(b),lo=Math.min(...x.ss),hi=Math.max(...x.ss),values=['peak','valley'].includes(x.shape)?x.ss.map(v=>lo+hi-v):x.ss.slice().reverse();if(values.every((v,i)=>v===x.ss[i]))return 'This shape order is unchanged by reversal.';return f174Apply(b,'sh',values)?(x.shape==='peak'?'Inverted shape pyramid applied; no dedicated inverted-shape bonus.':x.shape==='valley'?'Pyramid restored.':'Shape order reversed.'):'Cannot reverse this shape pattern.';};
const f176DirectionPanelBefore=f174Panel;
f174Panel=function(){const t=document.createElement('template');t.innerHTML=f176DirectionPanelBefore();const root=t.content.firstElementChild;if(!root)return t.innerHTML;const x=f174Info(f171LabBoard),button=v=>root.querySelector(`[data-fg-quick="shape,${v}"]`);button('down')?.remove();button('valley')?.remove();const ladder=button('up'),pyramid=button('peak'),reverse=button('reverse');if(ladder)ladder.textContent='Ladder';if(pyramid)pyramid.textContent='Pyramid';const active=x.shape==='down'?'up':x.shape==='valley'?'peak':x.shape;for(const k of ['same','alt','up','peak']){const el=button(k);if(el)el.setAttribute('aria-pressed',String(active===k));}if(reverse){const reversed=x.shape==='down'||x.shape==='valley';reverse.setAttribute('aria-pressed',String(reversed));reverse.textContent='Reverse';reverse.title='Toggle ladder direction or invert a pyramid';}const row=ladder?.parentElement;if(row){row.insertAdjacentHTML('afterend',`<p style="font-size:11px">${x.shape==='down'?'Descending ladder':x.shape==='up'?'Ascending ladder':x.shape==='valley'?'Inverted pyramid':x.shape==='peak'?'Pyramid (peak)':'Choose a shape pattern.'} · Reverse toggles ladder direction or pyramid orientation.</p>`);}return root.outerHTML;};
