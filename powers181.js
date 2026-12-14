// v1.81: true powers; three-term doubling is acceleration.
function f181Mastery(a){return 1+.8*Math.min(3,Math.max(0,Math.log2(a.reduce((x,y)=>x+y,0)/a.length/3.4)));}
function f181Values(n,dir,start,ratio=2){return f174Indices(n,dir).map(k=>start===1?ratio**k:start**(k+1));}
function f181Valid(v,dir){return dir==='peak'?!!f145Pyramid(v,true):dir==='valley'?!!f158Valley(v,true):!!f145Ratio(v);}
function f181Legal(b,v){return v.every((x,i)=>Number.isSafeInteger(x)&&x>=1&&x<=f174Cap(b[i]));}
function f181Fit(b,dir,start,ratio=2){
 if(b.length<3||(['peak','valley'].includes(dir)&&![5,7].includes(b.length)))return 'Choose 3–7 recruits; pyramids require 5 or 7.';
 const orig=start;let v=f181Values(b.length,dir,start,ratio);
 if(!f181Valid(v,dir)){if(start===2)start=1;ratio=3;v=f181Values(b.length,dir,start,ratio);}
 if(!f181Legal(b,v)){for(let t=start-1;t>=1;t--){const q=f181Values(b.length,dir,t,t===1?ratio:2);if(f181Valid(q,dir)&&f181Legal(b,q)){start=t;v=q;break;}}}
 if(!f181Legal(b,v)&&start===1){for(let r=2;r<=3;r++){const q=f181Values(b.length,dir,1,r);if(f181Valid(q,dir)&&f181Legal(b,q)){v=q;break;}}}
 if(!f181Valid(v,dir)||!f181Legal(b,v))return 'Population limits prevent this exponential. Upgrade recruits or select a smaller base.';
 return f174Apply(b,'n',v)?'Exponential powers applied'+(start!==orig?' · start adjusted to '+start:'')+'.':'Population limits prevent this pattern.';
}
const f181NumbersBefore=f174Numbers;
f174Numbers=function(b,kind,dir){if(kind!=='geo')return f181NumbersBefore(b,kind,dir);const x=f174Info(b),a=[...new Set(x.ns)].sort((a,b)=>a-b);return f181Fit(b,dir,a[0],x.kind==='geo'&&a[0]===1?a[1]:2);};
function f181Choices(b){const x=f174Info(b),a=[...new Set(x.ns)].sort((a,b)=>a-b),start=a[0],ratio=start===1?a[1]:2,opts=[];for(let r=2;r<=100;r++){const v=f181Values(b.length,x.dir,1,r);if(f181Valid(v,x.dir)&&f181Legal(b,v))opts.push(['1,'+r,'1 · base '+r]);}for(let k=2;k<=100;k++){const v=f181Values(b.length,x.dir,k);if(f181Valid(v,x.dir)&&f181Legal(b,v))opts.push([k+',2',String(k)]);}const value=start+','+ratio;if(!opts.some(o=>o[0]===value))opts.push([value,String(start)+' · current']);return {x,opts,value};}
const f181PanelBefore=f174Panel;
f174Panel=function(){const t=document.createElement('template');t.innerHTML=f181PanelBefore();const b=f171LabBoard,x=f174Info(b),slider=t.content.querySelector('[data-fg-quick-select="base"]');if(x.kind==='geo'&&slider){const s=f181Choices(b);const label=slider.closest('label');label.innerHTML='Starting population '+f171Select(s.opts,s.value,'data-fg-quick-select="powerbase"');const hint=[...t.content.querySelectorAll('p')].find(p=>p.textContent.includes('Scales the entire exponential chain'));if(hint)hint.textContent='Start 1 uses exponent zero and a chosen base. Starts 3, 4… use their own powers. Three-term doubling belongs to acceleration. Choices respect current evolution caps.';}return t.innerHTML;};
const f181ActionBefore=f174Action;
f174Action=function(k,v){if(k!=='powerbase')return f181ActionBefore(k,v);const b=f171LabBoard,x=f174Info(b),[start,ratio]=v.split(',').map(Number);f174Messages[f172Side]=f181Fit(b,x.dir,start,ratio);f171LabRender();};
const f181GuideBefore=f171Numbers;
f171Numbers=function(){return f181GuideBefore()+f171Card('True exponential powers','<p>Start 3: 3 → 9 → 27 → 81. Start 4: 4 → 16 → 64. Start 1: 1 → 3 → 9, or 1 → 2 → 4 → 8 for longer chains. Three-term doubling, including 1–2–4, 4–2–1, 1–2–4–2–1 and 4–2–1–2–4, is accelerating. Exponential rewards are stronger at low population, with mastery capped at 3.4×.</p>');};
