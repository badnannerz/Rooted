'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict'),{pathToFileURL}=require('node:url'),path=require('node:path');
const url=pathToFileURL(path.resolve(process.argv[2]||'dist/index.html')).href;
const target='https://chimpn.fly.dev/?open=games';
const routes=[['banana','Banana Blitz','climbStart40'],['blade','Blade & Step','duelCPU46'],['pickle','Pickle Pop','pickleSolo55'],['scripture','Scripture Arcade','arcNew31']];
(async()=>{const b=await chromium.launch({headless:true,executablePath:process.env.CHROMIUM_PATH||undefined,args:['--no-sandbox','--mute-audio']});try{
for(const width of [320,390])for(const [id,title,start] of routes){const p=await b.newPage({viewport:{width,height:844},isMobile:true,hasTouch:true});let errs=[];p.on('pageerror',e=>errs.push(e.message));await p.route(/\.mp3(?:\?|$)/,r=>r.abort());await p.route(target,r=>r.fulfill({body:'Kintroop Games fixture'}));await p.goto(url+'#arcade-'+id);
assert.equal(await p.title(),title);assert.equal(await p.locator('html').getAttribute('data-direct-arcade'),'ready');assert.equal(await p.locator('main').evaluate(e=>getComputedStyle(e).visibility),'hidden');assert.equal(await p.locator('#overlay').getAttribute('hidden'),null);
assert.equal(await p.locator('#closeModal').getAttribute('aria-label'),'Return to Kintroop Games');
await p.locator('#'+start).tap();await p.waitForTimeout(300);assert.equal(await p.locator('#overlay').getAttribute('hidden'),null);assert.equal(errs.length,0,errs.join('\n'));
await p.locator('#closeModal').tap();await p.waitForURL(target);await p.close();console.log('PASS',width,id,'direct entry, start, return')}
for(const [slug,selector] of [['banana','#climbBack40'],['scripture','#arcExit31']]){const p=await b.newPage();await p.route(/\.mp3(?:\?|$)/,r=>r.abort());await p.route(target,r=>r.fulfill({body:'Kintroop Games fixture'}));await p.goto(url+'#arcade-'+slug);await p.locator(selector).click();await p.waitForURL(target);await p.close()}
for(const hash of ['','#invalid-arcade','#formations','#speed-formations']){const p=await b.newPage();await p.route(/\.mp3(?:\?|$)/,r=>r.abort());await p.goto(url+hash);assert.equal(await p.locator('html').getAttribute('data-direct-arcade'),null);assert.notEqual(await p.locator('main').evaluate(e=>getComputedStyle(e).visibility),'hidden');await p.close()}console.log('PASS ordinary Rooted routes unchanged; explicit cabinet Back returns to Kintroop');
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
