from pathlib import Path
import sys,subprocess,hashlib,re
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v185' not in sys.argv: subprocess.run([sys.executable,str(root/'build185.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='a1db53ee648222bdac11e718e85e293898c08ebe5f31907bc8407830b71edf65'
marker="click('arcadeTravel36',fastArcade36);"
assert s.count(marker)==1
classic=s.replace(marker,"const p186ClassicTitle=f77Title;f77Title=function(){p186ClassicTitle();document.querySelector('.f86setup')?.insertAdjacentHTML('afterbegin','<p>Ruleset: Classic · <a href=\"pure.html#formations\">Try ROOTED Pure (numberless prototype)</a></p>');};\n"+marker)
classic=classic.replace('friendLink73();\n</script>',"friendLink73();if(location.hash==='#formations')f77Title();\n</script>")
p.write_text(classic,encoding='utf-8')
def change(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
change('v1.85','v1.86 Pure')
change("F171_VERSION='1.85'","F171_VERSION='1.86 Pure'")
change('const rules=[...F145_NUMBER_RULES,','const rules=[')
change('const stepped=f145Step(nums)>=2,advanced=f145Advanced(nums);','const stepped=true,advanced=true;')
change('u.n=rainbow?1:1+Math.floor(f77Rand(g)*5);','u.n=1;')
change('n=lo+Math.floor(f77Rand(g)*(hi-lo+1));','n=1;')
change("[2,'Number','Add populations'],",'')
change("Choose Shape, Number and/or Color.","Choose Shape and/or Color.")
change("['number','Number'],",'')
change("['numbers','Number patterns','14 mathematical patterns'],",'')
change("['number','Number formations'],",'')
change("['dual','Dual formations'],",'')
change("u.co===10?'blank':u.n+' units'","'individual recruit'")
change("u.co===10?'blank':u.n","''")
change('Starting stack totals before battle damage or temporary buffs. Printed numbers are retained for recipes; intrinsic combat stats have diminishing returns above ${[0,8,20,40][u.lv]||8} for this evolution tier. ${u.co===10?\'Rainbow base reflects its copied population. \':\'\'}','Fixed intrinsic stats before battle damage or temporary buffs. ')
change('if(u.n>=12||u.lv>=2)','if(u.lv>=2)')
# CPU evolves only identical triples and does not chase numerical patterns.
s=re.sub(r'const fusionPotential=b=>\{.*?return s\*goal\*\(pressure\?\.65:1\)\};',"const fusionPotential=b=>{let s=0;for(let sh=0;sh<7;sh++)for(let co=0;co<13;co++)for(let lv=1;lv<=2;lv++){const n=b.filter(u=>u.sh===sh&&u.co===co&&u.lv===lv).length;if(n>=2)s+=(lv===1?17:49)+(n>=3?(lv===1?27:59):0)}return s*goal*(pressure?.65:1)};",s,count=1)
change('x.sh===u.sh&&x.lv===u.lv).length>=3','x.sh===u.sh&&x.co===u.co&&x.lv===u.lv).length>=3')
change('if(a.n===u.n||Math.abs(a.n-u.n)===1||f145Ratio([a.n,u.n]))value+=1.2;else if(plan===\'math\'&&f145Step([a.n,u.n])>=2&&Math.abs(a.n-u.n)<=12)value+=.6;','')
change('if(i>=2&&b[i-2].n===u.n&&a.n!==u.n)value+=2.5;','')
change('Need an even number, even shape or composite color; gold and a free slot','Need an even shape or composite color; gold and a free slot')
change("u.co===10?'Normal per-unit stats · '+u.lv+'× linked stack count':[0,1,3.5,10][u.lv]+'× intrinsic combat stats'+(u.lv===3?' +10 ATK / +20 HP per stack':'')","[0,1,3.5,10][u.lv]+'× intrinsic combat stats'")
change(' / number ${f77Combos(active).wildNumbers?.[i]??1} for formations. Its recruitment tile stays blank. Starts battle with ${f117Counts(active)[i]} units (1 attack and 2 HP per creature before shape and formation modifiers).',' for color formations. Rainbow has fixed intrinsic stats like other recruits.')
change("combat&&u.stack!==undefined?u.stack+' surviving units':'individual recruit'","'individual recruit'")
change('YOUR BUILD · ${f183Limit(v.settings.shapes)} SHAPE MODE','PURE · YOUR BUILD · ${f183Limit(v.settings.shapes)} SHAPE MODE')
change('All essential numbers','Combat coefficients')
change('plus legal shape variants and all number rules','plus legal shape variants')
change('Grand signature, Dual and Mythic','Grand signature and Mythic')
change(' or number pattern','')
# Isolate prototype local storage from Classic, including world state.
s=s.replace('localStorage.getItem(', 'p186StorageGet(').replace('localStorage.setItem(', 'p186StorageSet(').replace('localStorage.removeItem(', 'p186StorageRemove(')
first='<script>'
assert first in s
s=s.replace(first,first+"\nfunction p186StorageGet(k){return localStorage.getItem('rooted-pure:'+k)}function p186StorageSet(k,v){return localStorage.setItem('rooted-pure:'+k,v)}function p186StorageRemove(k){return localStorage.removeItem('rooted-pure:'+k)}\n",1)
s=s.replace(marker,(root/'pure186.js').read_text(encoding='utf-8')+'\n'+marker,1)
s=s.replace('friendLink73();\n</script>',"if(location.hash==='#formations')f77Title();\n</script>")
(out/'pure.html').write_text(s,encoding='utf-8')
print('CLASSIC',hashlib.sha256(p.read_bytes()).hexdigest(),'PURE',hashlib.sha256((out/'pure.html').read_bytes()).hexdigest())
assert hashlib.sha256(p.read_bytes()).hexdigest()=='fad6ae04ee05ac37a0a49b39774fe9e4c4c7467070f256390b8706009e273769'
assert hashlib.sha256((out/'pure.html').read_bytes()).hexdigest()=='d6faeb99152226daab08f09d5449621ebda88ac19bf481757efaf23c2d48691e'
