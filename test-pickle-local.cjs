'use strict';
const fs=require('fs'),http=require('http'),assert=require('node:assert/strict'),{chromium}=require('playwright');
const listen=s=>new Promise(r=>s.listen(0,'127.0.0.1',()=>r('http://127.0.0.1:'+s.address().port)));
(async()=>{
 let html,rootOrigin,parentOrigin;
 const ps=http.createServer((q,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end('<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1"><style>html,body{margin:0;width:100%;height:100%;overflow:hidden}iframe{border:0;width:100%;height:100%;display:block}</style><iframe id="game" sandbox="allow-scripts allow-same-origin" src="'+rootOrigin+'/#kintroop-solo-pickle"></iframe><script>let port;window.results=[];window.addEventListener("message",e=>{if(e.origin!=='+JSON.stringify(rootOrigin)+'||e.source!==document.querySelector("#game").contentWindow||e.data?.type!=="kintroop-solo-ready"||e.data.game!=="pickle"||port)return;const c=new MessageChannel;port=c.port1;port.onmessage=e=>window.results.push(e.data);port.start();e.source.postMessage({type:"kintroop-solo-init",game:"pickle"},'+JSON.stringify(rootOrigin)+',[c.port2]);});</script>')});
 parentOrigin=await listen(ps);const rs=http.createServer((q,r)=>{if(q.url!=='/'){r.writeHead(404);return r.end()}r.setHeader('Content-Type','text/html; charset=utf-8');r.end(html)});rootOrigin=await listen(rs);
 html=fs.readFileSync(process.argv[2]||'index.html','utf8').replaceAll("https://chimpn.fly.dev",parentOrigin);
 const browser=await chromium.launch({headless:true,executablePath:process.env.CHROMIUM_PATH||undefined,args:['--no-sandbox','--mute-audio','--disable-dev-shm-usage']});
 const open=async(v)=>{const context=await browser.newContext({viewport:v,hasTouch:true,isMobile:true});const p=await context.newPage(),errors=[];p.on('pageerror',e=>errors.push(e.message));await p.route('**/*',r=>r.request().resourceType()==='document'&&[rootOrigin,parentOrigin].includes(new URL(r.request().url()).origin)?r.continue():r.abort());await p.goto(parentOrigin);const f=p.frames().find(f=>f.url().startsWith(rootOrigin));await f.waitForFunction(()=>document.documentElement.dataset.kintroopSolo==='ready');return{p,f,context,errors}};
 try{
 for(const size of [{width:320,height:700},{width:844,height:390},{width:768,height:1024}]){
  const {p,f,context,errors}=await open(size);
  await f.locator('#pickleLocal55').tap();await f.locator('#pickleCanvas55').waitFor();
  assert.equal(await f.evaluate(()=>pickle55.mode),'local');
  const cdp=await context.newCDPSession(p),outer=await p.locator('#game').boundingBox(),cv=await f.evaluate(()=>{const c=document.getElementById('pickleCanvas55'),r=c.getBoundingClientRect();return {r:{x:r.x,y:r.y,w:r.width,h:r.height},L:pickleLayout55(c,pickle55),rot:pickleLocalRotate55(c,pickle55),w:c.width,h:c.height}});
  assert.equal(cv.rot,size.width>size.height);
  const pt=(id,x,y)=>{const lx=cv.L.x+x*cv.L.w,ly=cv.L.y+y*cv.L.h;return {id,x:Math.round(outer.x+cv.r.x+(cv.rot?(cv.w-ly)/cv.w:lx/cv.w)*cv.r.w),y:Math.round(outer.y+cv.r.y+(cv.rot?lx/cv.h:ly/cv.h)*cv.r.h)}};
  const send=(type,points)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints:points});
  const a=pt(1,.23,.76),b=pt(2,.78,.24);
  await send('touchStart',[a,b]);await send('touchEnd',[]);
  await f.waitForFunction(()=>Math.abs(pickle55.g.p[0].tx-.23)<.025&&Math.abs(pickle55.g.p[1].tx-.78)<.025);
  const moved=await f.evaluate(()=>pickle55.g.p.map(x=>[x.tx,x.ty]));assert(moved[0][1]>.5&&moved[1][1]<.5);
  // Both players can hold independent fingers; ending one finger must not
  // cancel the other. P1 is server and swipes toward net; P2 taps its half.
  const p1start=pt(3,.24,.85),p2start=pt(4,.70,.22);
  await send('touchStart',[p1start,p2start]);
  await send('touchMove',[pt(3,.26,.60),p2start]);
  // End just P1 (remaining P2); then end P2 separately.
  await send('touchEnd',[p2start]);await send('touchEnd',[]);
  await f.waitForFunction(()=>pickle55.g.b&&pickle55.g.b.from===0);
  await f.waitForFunction(()=>Math.abs(pickle55.g.p[1].tx-.70)<.03);
  // P2 is now server; real touch swipe from its end must aim in its perspective.
  await f.evaluate(()=>{const g=pickle55.g;g.phase='serve';g.server=1;g.b=null;g.p=[picklePlayer55(0),picklePlayer55(1)];});
  await send('touchStart',[pt(5,.50,.16)]);await send('touchMove',[pt(5,.39,.42)]);await send('touchEnd',[]);
  await f.waitForFunction(()=>pickle55.g.b&&pickle55.g.b.from===1);const spin=await f.evaluate(()=>({spin:pickle55.g.b.spin,tx:pickle55.g.b.tx,power:pickle55.g.b.power}));assert(spin.tx<.5,'P2 aim should travel screen-left');assert(spin.power>.25);
  // Local completion and early exit must not alter per-speed records or ranking bridge.
  const before=await f.evaluate(()=>JSON.stringify(pickleScore64(150)));await f.evaluate(()=>{const g=pickle55.g;g.best=77;g.score=[10,0];g.phase='serve';picklePoint55(g,0,'WINNER!')});
  await f.getByText('PLAYER 1 WINS!').waitFor();assert.deepEqual(await p.evaluate(()=>results.filter(x=>x.type==='score')),[]);assert.equal(await f.evaluate(()=>JSON.stringify(pickleScore64(150))),before);
  await f.locator('#pickleAgain55').tap();await f.waitForFunction(()=>pickle55.g.server===1&&pickle55.g.phase==='serve');assert.equal(await f.evaluate(()=>pickle55.g.best),0);
  await f.evaluate(()=>{pickle55.g.best=120;});await f.locator('#pickleLocalExit55').tap();await f.locator('#pickleLocal55').waitFor();assert.equal(await f.evaluate(()=>JSON.stringify(pickleScore64(150))),before);assert.equal(await p.evaluate(()=>results.length),0);
  await f.locator('#closeModal').tap();await p.waitForFunction(()=>results.some(x=>x.type==='exit'));
  assert.deepEqual(errors,[]);console.log('PASS real simultaneous mobile touch input, opposite orientation, independent release, rematch, unranked close:',size, 'P2 shot',spin);await context.close();
 }
 const {p,f,context,errors}=await open({width:390,height:844});assert.equal(await f.evaluate(()=>pickleChoice56()),150);await f.locator('#pickleSolo55').tap();await f.locator('#pickleCanvas55').waitFor();assert.equal(await f.evaluate(()=>pickle55.mode),'cpu');await f.evaluate(()=>{const g=pickle55.g;g.best=9;g.score=[10,0];g.phase='serve';picklePoint55(g,0,'WINNER!')});
 await p.waitForFunction(()=>results.some(x=>x.type==='score'));assert.equal(await p.evaluate(()=>results.filter(x=>x.type==='score')[0].score),9);assert.equal(await f.evaluate(()=>pickleScore64(150).best),9);await f.locator('#closeModal').tap();await p.waitForFunction(()=>results.some(x=>x.type==='exit'));assert.deepEqual(errors,[]);await context.close();console.log('PASS 150cc solo submission and return');
 }finally{await browser.close();rs.close();ps.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
