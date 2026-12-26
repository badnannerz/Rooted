/* Kintroop private multiplayer adapter. No standalone route behavior changes. */
(()=>{
'use strict';
const PARENT_ORIGIN='https://chimpn.fly.dev';
const directButton=({'#arcade-banana':'bvFriend58','#arcade-blade':'duelOnline46','#arcade-pickle':'pickleFriend55'})[location.hash];
if(directButton&&window.parent===window){const panel=document.getElementById('panel');const bind=()=>{const b=document.getElementById(directButton);if(!b)return;if(b.textContent!=='Play together in Kintroop')b.textContent='Play together in Kintroop';b.onclick=()=>location.replace(PARENT_ORIGIN+'/?open=games')};bind();if(panel)new MutationObserver(bind).observe(panel,{childList:true,subtree:true});return}
const game=({'#kintroop-lobby-banana':'banana','#kintroop-lobby-blade':'blade','#kintroop-lobby-pickle':'pickle'})[location.hash];
if(!game||window.parent===window)return;
const panel=document.getElementById('panel'),overlay=document.getElementById('overlay');
let port=null,role=null,seed=0,pc=null,dc=null,joined=false,remote=null,started=false,ending=false,peerReady=false,localReady=false,signalSent=false;
function post(type,data={}){port?.postMessage({type,...data})}
function status(text){const el=document.getElementById('ktArcadeStatus');if(el)el.textContent=text;post('status',{text})}
function exit(){if(ending)return;ending=true;try{dc?.close();pc?.close()}catch{}try{close()}catch{}post('exit')}
function decorate(){for(const id of ['closeModal','duelAgain46','duelDisconnect46','bvExit58','pickleAgain55']){const el=document.getElementById(id);if(el){el.setAttribute('aria-label','Return to Kintroop Games');if(id!=='closeModal'&&el.textContent!=='Return to Kintroop Games')el.textContent='Return to Kintroop Games';el.onclick=exit}}}
function send(data){if(dc?.readyState==='open'&&dc.bufferedAmount<65536)dc.send(JSON.stringify(data))}
function currentGame(){return game==='banana'?bv58:game==='blade'?duel46:pickle55}
function startGame(){if(started||ending)return;started=true;const n={role,pc,dc,match:true,bvMatch:game==='banana',pickleMatch:game==='pickle',ready:false,remoteReady:false};try{
 // Direct match uses the same rollback engine/transport; no world presence, movement or voice.
 if(game==='blade'){duelNet46=n;duelStart46('online',undefined,false,false,2)}
 else {friend52=n;if(game==='banana')bvStart58('online',seed,2,{target:1,wins:[0,0],round:1});else pickleStart55('online',pickleCC56(150))}
 decorate();post('connected');
 }catch(e){console.error('Arcade start unavailable',e);status('Could not start the match. Leave and create a new lobby.')}
}
function startIfReady(){if(role==='host'&&localReady&&peerReady&&!started){send({type:'kt-start'});startGame()}}
function bind(channel){dc=channel;dc.onopen=()=>{localReady=true;status('Connected · waiting for your friend');send({type:'kt-ready'});startIfReady()};dc.onmessage=e=>{if(typeof e.data!=='string'||e.data.length>16000||ending)return;let m;try{m=JSON.parse(e.data)}catch{return}if(!m||typeof m!=='object')return;if(m.type==='kt-ready'){peerReady=true;startIfReady();return}if(m.type==='kt-start'&&role==='guest'&&localReady){startGame();return}if(!started)return;if(m.type==='rb57'&&m.game===game){rb57Receive(currentGame(),game,m);return}if(['bananaCancel58','pickleCancel55','cancel52'].includes(m.type)){status('Your friend left the match.');exit()}};dc.onclose=()=>{if(!ending)status('Connection closed. Leave the match to return to Games.')}} 
function gather(){return new Promise(resolve=>{if(pc.iceGatheringState==='complete'){resolve();return}const done=()=>{clearTimeout(timer);pc.removeEventListener('icegatheringstatechange',change);resolve()};const change=()=>{if(pc.iceGatheringState==='complete')done()};const timer=setTimeout(done,7000);pc.addEventListener('icegatheringstatechange',change)})}
async function applyRemote(){if(!joined||!remote||!pc||ending)return;const d=remote;remote=null;try{if(role==='host'){if(d.type!=='answer')return;await pc.setRemoteDescription(d)}else{if(d.type!=='offer'||signalSent)return;await pc.setRemoteDescription(d);await pc.setLocalDescription(await pc.createAnswer());await gather();signalSent=true;post('signal',{description:pc.localDescription.toJSON()})}status('Connecting directly to your friend…')}catch(e){status('Could not connect. Leave and try again.');console.error(e)}}
async function join(){if(joined||!role||ending)return;joined=true;document.getElementById('ktJoin').disabled=true;try{unlockAudio()}catch{}try{pc=new RTCPeerConnection({iceServers:[{urls:'stun:stun.l.google.com:19302'}]});pc.onconnectionstatechange=()=>{if(['failed','disconnected'].includes(pc.connectionState)&&!ending)status('Peer connection interrupted. Some networks require a relay. Leave and try again.')};pc.ondatachannel=e=>{if(role==='guest'&&!dc&&e.channel.label==='kintroop-arcade')bind(e.channel)};if(role==='host'){bind(pc.createDataChannel('kintroop-arcade'));await pc.setLocalDescription(await pc.createOffer());await gather();signalSent=true;post('signal',{description:pc.localDescription.toJSON()})}else await applyRemote();status('Waiting for the other player…')}catch(e){status('This browser could not create a direct connection.');console.error(e)}}
try{
 // Remove only world presence for this isolated route, never change a saved avatar/world location.
 friendSendPresence52=()=>{};
 modal('Private arcade match','<div class="card"><h2>Play together</h2><p id="ktArcadeStatus" role="status">Waiting for Kintroop lobby…</p><button id="ktJoin" class="primary" disabled>Join game</button></div>');document.getElementById('ktJoin').onclick=join;document.documentElement.dataset.kintroopArcade='ready';decorate();new MutationObserver(decorate).observe(panel,{childList:true,subtree:true});new MutationObserver(()=>{if(overlay.hidden&&!ending)exit()}).observe(overlay,{attributes:true,attributeFilter:['hidden']});
 window.addEventListener('message',e=>{if(e.origin!==PARENT_ORIGIN||e.source!==window.parent||e.data?.type!=='kintroop-arcade-init'||port||e.ports.length!==1||e.data.game!==game||!['host','guest'].includes(e.data.role)||!Number.isInteger(e.data.seed)||e.data.seed<0||e.data.seed>0xffffffff)return;role=e.data.role;seed=e.data.seed;port=e.ports[0];port.onmessage=ev=>{const m=ev.data;if(m?.type==='remote-description'&&m.description&&['offer','answer'].includes(m.description.type)&&typeof m.description.sdp==='string'&&m.description.sdp.length<=48000){remote=m.description;void applyRemote()}};port.start();document.getElementById('ktJoin').disabled=false;status('Both players: tap Join game.');});
 window.parent.postMessage({type:'kintroop-arcade-ready'},PARENT_ORIGIN);
}catch(e){console.error('Arcade lobby unavailable',e);document.documentElement.dataset.kintroopArcade='ready';}
})();
