from pathlib import Path
import sys, subprocess, hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v189' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build189.py'),str(out),str(archive)],check=True)
expected={'index.html':'a75b6d40086609d33d5a817376c8607c1a017d3bd8b15a5fb81f03a91562aae2','pure.html':'1b0bf096dad9bb19beb3febecffa7f296628efe39def9b096fde1c9395d45144'}
parts={}
for name,digest in expected.items():
    p=out/name
    assert hashlib.sha256(p.read_bytes()).hexdigest()==digest,name
    s=p.read_text(encoding='utf-8').replace('v1.89','v1.90').replace("F171_VERSION='1.89'","F171_VERSION='1.90'")
    pre,script=s.split('<script>',1)
    script,end=script.rsplit('</script>',1)
    assert end.strip()=='</html>'
    if name=='index.html':
        old='const p186ClassicTitle=f77Title;f77Title=function(){p186ClassicTitle();document.querySelector(\'.f86setup\')?.insertAdjacentHTML(\'afterbegin\',\'<p>Ruleset: Classic · <a href="pure.html#formations">Try ROOTED Pure (numberless prototype)</a></p>\');};'
    else:
        old='const setup=document.querySelector(\'.f86setup\');if(setup)setup.insertAdjacentHTML(\'afterbegin\',\'<p>Numberless prototype · local CPU and Formation Lab. <a href="index.html#formations">Switch to Classic</a></p>\');'
    assert script.count(old)==1,name
    script=script.replace(old,'',1)
    marker="click('arcadeTravel36',fastArcade36);"
    assert script.count(marker)==1
    toggle=r'''// One Formations setup for both isolated engines. Preserve unfinished settings on switching.
const f190Mode=document.documentElement.dataset.ruleset==='pure';
const f190Fields=['f89hp','f124arena','f183shapes','f77difficulty','f77speed'];
const f190Title=f77Title;
f77Title=function(){
 f190Title();const menu=document.querySelector('.f86setup');if(!menu)return;
 const url=new URL(location.href);const pending=url.searchParams.get('formationSetup');
 if(pending){try{const values=JSON.parse(pending);for(const id of f190Fields){const el=document.getElementById(id);if(el&&typeof values[id]==='string'){if(el.tagName==='SELECT'){if([...el.options].some(o=>o.value===values[id]))el.value=values[id];}else el.value=values[id];}}}catch(_){}url.searchParams.delete('formationSetup');try{history.replaceState(null,'',url.href);}catch(_){}}
 const row=document.createElement('label');row.className='f190ruleset';row.innerHTML='<span class="f190classic">Classic</span><input type="checkbox" role="switch" aria-label="Pure ruleset"><span class="f190pure">Pure</span>';
 const input=row.querySelector('input');input.checked=f190Mode;
 input.onchange=()=>{const dest=new URL(location.href),values={};for(const id of f190Fields){const el=document.getElementById(id);if(el)values[id]=el.value;}if(input.checked)dest.searchParams.set('ruleset','pure');else dest.searchParams.delete('ruleset');dest.searchParams.set('formationSetup',JSON.stringify(values));dest.hash='formations';location.replace(dest.href);};
 menu.prepend(row);
};
'''
    script=script.replace(marker,toggle+'\n'+marker,1)
    parts[name]=(pre,script)
classic,classicjs=parts['index.html'];pure,purejs=parts['pure.html']
# Use the common shell, plus the Pure-only army header CSS (unused by Classic).
assert pure.replace('v1.90 Pure','v1.90').replace('Light v1.90 Pure','Light v1.90')!=classic
extra=pure[pure.index('.f132armytitle.f189title{'):pure.index('</style><main>')]
assert extra.startswith('.f132armytitle.f189title{')
assert pure.replace(extra,'').replace('v1.90 Pure','v1.90')==classic
css='''
.f190ruleset{display:flex!important;align-items:center;justify-content:center;gap:10px;padding:7px 10px;border:1px solid #a6835080;border-radius:9px;background:#211a14a0;font-weight:750;cursor:pointer}.f190ruleset input{appearance:none;-webkit-appearance:none;width:45px;height:24px;border-radius:20px;padding:0;margin:0;position:relative;background:#785b3b;border:1px solid #c6aa79;cursor:pointer;flex:none}.f190ruleset input:before{content:'';position:absolute;width:17px;height:17px;top:2px;left:3px;border-radius:50%;background:#fff1d1}.f190ruleset input:checked{background:#307d7c;border-color:#9ce1dc}.f190ruleset input:checked:before{left:23px;background:#e5fffb}.f190ruleset input:focus-visible{outline:2px solid #fff;outline-offset:3px}.f190ruleset .f190pure{opacity:.58}html[data-ruleset=pure] .f190ruleset .f190classic{opacity:.58}html[data-ruleset=pure] .f190ruleset .f190pure{opacity:1;color:#b5f2e8}
html[data-ruleset=pure] body{background:radial-gradient(ellipse at 50% 0,#23565a,#102f38 45%,#0b1a26 90%)}
html[data-ruleset=pure] #panel.f78-full{background:radial-gradient(ellipse at 50% 0%,#245d60,#10272e 78%)}
html[data-ruleset=pure] #panel.f78-full:has(.f86){background:radial-gradient(ellipse at 50% 0%,#245d60,#10272e 78%)}
html[data-ruleset=pure] #panel.f78-full>.top{background:#133039}
html[data-ruleset=pure] .f86setup,html[data-ruleset=pure] .f190ruleset{background:#183c42;border-color:#74b8af80}
html[data-ruleset=pure] .f86 .f78arena{background:radial-gradient(ellipse,#30676b,#102b35);border-color:#6fb5b3}
html[data-ruleset=pure] .f86 .f86slot,html[data-ruleset=pure] .f86 .f86hold{background:#102d35aa;border-color:#75b6ad60}
html[data-ruleset=pure] .f86 .f86tile:not(.f86drop):not(.f91chosen){background:radial-gradient(ellipse at top,#315b60,#182e36);border-color:#80b4b180}
html[data-ruleset=pure] .f132armytitle{background:#112e35;color:#c2f3e7}
'''
classic=classic.replace('</style><main>',extra+css+'</style><main>',1)
loader=r'''<script>
(()=>{const pure=new URL(location.href).searchParams.get('ruleset')==='pure';document.documentElement.dataset.ruleset=pure?'pure':'classic';if(pure){document.title+=' Pure';for(const el of document.querySelectorAll('header small, footer')){if(el.textContent.includes('v1.90'))el.textContent=el.textContent.replace('v1.90','v1.90 Pure');}}const a=document.getElementById('f190-classic-engine'),b=document.getElementById('f190-pure-engine');const code=(pure?b:a).textContent;a.remove();b.remove();const script=document.createElement('script');script.textContent=code;document.body.appendChild(script);})();
</script>'''
for js in (classicjs,purejs):assert '</script' not in js.lower()
combined=classic+'<script type="text/plain" id="f190-classic-engine">'+classicjs+'</script><script type="text/plain" id="f190-pure-engine">'+purejs+'</script>'+loader+'</html>\n'
legacy='''<!doctype html><html lang="en"><meta charset="utf-8"><title>ROOTED Pure</title><script>const u=new URL('index.html',location.href);u.search=location.search;u.searchParams.set('ruleset','pure');u.hash=location.hash||'formations';location.replace(u.href);</script><p>Opening ROOTED Pure… <a href="index.html?ruleset=pure#formations">Continue</a></p></html>\n'''
(out/'index.html').write_text(combined,encoding='utf-8')
(out/'pure.html').write_text(legacy,encoding='utf-8')
for name in expected:print(name,hashlib.sha256((out/name).read_bytes()).hexdigest())
assert hashlib.sha256((out/'index.html').read_bytes()).hexdigest()=='4c17ea6cb6b50b402d2a25d256434585bca95467c2e2e90292e0cf4357aa3bfc'
assert hashlib.sha256((out/'pure.html').read_bytes()).hexdigest()=='7cb734540b2811d30393a442dde18a6aa3dce8837afd71ff526f1b3c1cf4b2ac'
