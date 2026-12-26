'use strict';
const fs=require('fs'),http=require('http'),assert=require('node:assert/strict'),{chromium}=require('playwright');
(async()=>{
 const [file,expected]=process.argv.slice(2);
 assert(['old','new'].includes(expected));
 const html=fs.readFileSync(file);
 const server=http.createServer((q,r)=>{if(q.url!=='/'){r.writeHead(404);return r.end()}r.setHeader('Content-Type','text/html');r.end(html)});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));const origin='http://127.0.0.1:'+server.address().port;
 const browser=await chromium.launch({headless:true,args:['--no-sandbox','--mute-audio','--disable-dev-shm-usage']});
 try{
  const p=await browser.newPage({viewport:{width:390,height:844},isMobile:true,hasTouch:true});
  await p.route('**/*',r=>r.request().resourceType()==='document'&&new URL(r.request().url()).origin===origin?r.continue():r.abort());
  await p.goto(origin);await p.waitForFunction(()=>typeof duelNew46==='function');
  const result=await p.evaluate(()=>{
   const dt=1/60;
   const fixture=()=>{const g=duelNew46();g.phase='fight';g.p[0].x=140;g.p[1].x=180;return g};
   // Trigger a real engine strike on each chosen parry frame and observe an actual disarm result.
   const active=[];
   for(let frame=1;frame<=25;frame++){
    const g=fixture();
    if(!duelAct46(g,0,'parry'))throw new Error('parry cannot start');
    for(let i=1;i<frame;i++)duelStep46(g,dt);
    if(!duelAct46(g,1,'strike'))throw new Error('strike cannot start');
    g.p[1].age=DUEL46.startup-dt/2;
    duelStep46(g,dt);
    if(g.p[1].disarm>0&&g.parries49===1)active.push(frame);
   }
   const recovery=()=>{const g=fixture();duelAct46(g,0,'parry');
    for(let i=1;i<=90;i++){duelStep46(g,dt);if(g.p[0].state==='idle'){if(!duelAct46(g,0,'strike'))throw new Error('still locked after recovery');return i}
     if(duelAct46(g,0,'strike'))throw new Error('strike allowed before recovery');
    }throw new Error('no recovery')};
   return {active,recovery:recovery(),parameters:[DUEL46.parryBuffer,DUEL46.parryStart,DUEL46.parryEnd,DUEL46.parryRecovery]};
  });
  console.log(expected,JSON.stringify(result));
  const last=expected==='old'?15:20,exit=expected==='old'?35:40;
  assert.deepEqual(result.active,Array.from({length:last-5},(_,i)=>i+6));
  assert.equal(result.recovery,exit);assert.equal(exit-last,20);
  assert.equal(result.parameters[0],.05);assert.equal(result.parameters[1],.085);
  console.log('PASS real native strike/parry edge frames and unchanged recovery frame count');
 }finally{await browser.close();server.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
