/* Presentation-only Kintroop identity. Never writes Rooted profile or save. */
const ktArcadeRoute=/^#kintroop-(solo|lobby|watch)-(banana|blade|pickle)$/.exec(location.hash);
const ktArcadeIdentity={active:window.parent!==window&&!!ktArcadeRoute,mode:ktArcadeRoute?.[1],game:ktArcadeRoute?.[2],role:null,names:['Player 1','Player 2'],local:'Player'};
function ktArcadeCleanName(v,fallback){const name=typeof v==='string'?v.replace(/[\x00-\x1f\x7f-\x9f]/g,'').trim():'';return name?Array.from(name).slice(0,40).join(''):fallback}
function ktArcadeLocalName(fallback='You'){return ktArcadeIdentity.active?ktArcadeIdentity.mode==='solo'?ktArcadeIdentity.local:ktArcadeIdentity.names[ktArcadeIdentity.role==='guest'?1:0]:fallback}
function ktArcadeSideName(i,fallback){return !ktArcadeIdentity.active?fallback:ktArcadeIdentity.mode==='solo'?i===0?ktArcadeIdentity.local:fallback:ktArcadeIdentity.names[i]||fallback}
function ktDuelDisplayName(g,i){return ktArcadeSideName(i,duelName49(g,i))}
function ktDuelNote(g){if(!ktArcadeIdentity.active)return g.note;if(g.note==='JADE WINS')return ktDuelDisplayName(g,0)+' WINS';if(g.note==='CRIMSON WINS')return ktDuelDisplayName(g,1)+' WINS';return g.note}
if(ktArcadeIdentity.active)window.addEventListener('message',e=>{
 const d=e.data;if(e.origin!=='https://chimpn.fly.dev'||e.source!==window.parent||e.ports.length!==1||d?.game!==ktArcadeIdentity.game)return;
 if(ktArcadeIdentity.mode==='solo'&&d.type==='kintroop-solo-init'){ktArcadeIdentity.local=ktArcadeCleanName(d.player_name,'Player')}
 else if(ktArcadeIdentity.mode==='lobby'&&d.type==='kintroop-arcade-init'&&['host','guest'].includes(d.role)||ktArcadeIdentity.mode==='watch'&&d.type==='kintroop-watch-init'&&d.role==='spectator'){
  ktArcadeIdentity.role=d.role;ktArcadeIdentity.names=[ktArcadeCleanName(d.player_names?.[0],'Player 1'),ktArcadeCleanName(d.player_names?.[1],'Player 2')];
 }else return;
 document.querySelectorAll('[data-kt-local-name]').forEach(el=>el.textContent=ktArcadeLocalName());
});
