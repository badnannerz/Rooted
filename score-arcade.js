/* Kintroop solo cabinet adapter. Only numeric ranked results cross the origin. */
(()=>{
'use strict';
const PARENT_ORIGIN='https://chimpn.fly.dev';
const game=({'#kintroop-solo-banana':'banana','#kintroop-solo-blade':'blade','#kintroop-solo-pickle':'pickle'})[location.hash];
if(!game||window.parent===window)return;
let port=null,ending=false;const queued=[];
const html=document.documentElement,panel=document.getElementById('panel'),overlay=document.getElementById('overlay');
const ranked={banana:'bananaSolo2',blade:'bladeEndless',pickle:'pickleRally2'};
function send(d){if(port)port.postMessage(d);else if(d.type==='score'&&queued.length<3)queued.push(d)}
function exit(destination='games'){if(ending)return;ending=true;send({type:'exit',destination})}
function decorate(){
 const back=document.getElementById('closeModal');if(back){back.setAttribute('aria-label','Return to Kintroop Games');back.title='Return to Kintroop Games'}
 const banana=document.getElementById('climbBack40');if(banana){if(banana.textContent!=='Back to Kintroop Games')banana.textContent='Back to Kintroop Games';banana.onclick=()=>exit()}
 const online=document.getElementById(({banana:'bvFriend58',blade:'duelOnline46',pickle:'pickleFriend55'})[game]);if(online){if(online.textContent!=='Play together in Kintroop')online.textContent='Play together in Kintroop';online.onclick=()=>exit('together')}
}
window.addEventListener('message',e=>{if(port||e.origin!==PARENT_ORIGIN||e.source!==window.parent||e.data?.type!=='kintroop-solo-init'||e.data.game!==game||e.ports.length!==1)return;port=e.ports[0];port.start();for(const d of queued.splice(0))port.postMessage(d)});
window.kintroopSoloScore=(source,key,value)=>{if(ending||source!==game||key!==ranked[game]||!Number.isSafeInteger(value)||value<0||value>1e9)return;send({type:'score',score:value,run_id:crypto.randomUUID()})};
try{
 const launch={banana:climbTitleScreen40,blade:duelTitle46,pickle:pickleTitle55}[game];
 // Top cabinet exit never opens the ordinary Rooted hub inside Kintroop.
 arcadeHome31=()=>exit();launch();decorate();html.dataset.kintroopSolo='ready';panel.setAttribute('aria-label',({banana:'Banana Blitz',blade:'Blade & Step',pickle:'Pickle Pop'})[game]);
 new MutationObserver(decorate).observe(panel,{childList:true,subtree:true});
 new MutationObserver(()=>{if(overlay.hidden)exit()}).observe(overlay,{attributes:true,attributeFilter:['hidden']});
 window.parent.postMessage({type:'kintroop-solo-ready',game},PARENT_ORIGIN);
}catch(e){html.dataset.kintroopSolo='ready';window.parent.postMessage({type:'kintroop-solo-ready',game},PARENT_ORIGIN);console.error('Could not open Kintroop solo cabinet',e)}
})();
