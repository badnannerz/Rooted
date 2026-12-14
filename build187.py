from pathlib import Path
import sys,subprocess,hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v186' not in sys.argv: subprocess.run([sys.executable,str(root/'build186.py'),str(out),str(archive)],check=True)
p=out/'pure.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='d6faeb99152226daab08f09d5449621ebda88ac19bf481757efaf23c2d48691e'
s=p.read_text(encoding='utf-8')
def change(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
change('v1.86 Pure','v1.87 Pure')
change("F171_VERSION='1.86 Pure'","F171_VERSION='1.87 Pure'")
change('ROOTED PURE · v1.86 prototype','ROOTED PURE · v1.87 prototype')
# Easy and player Auto use same rules-aware evaluator; preserve intentionally weak levels.
change('if(!difficulty){yield* f134EasyCPU(g,side);return}', '')
change("const plan=side<g.humans?'adaptive':F99_PLAN[side],hard=difficulty===2", "const plan=side<g.humans?'adaptive':(F99_PLAN[side]==='math'?'shape':F99_PLAN[side]),hard=difficulty===2,easy=difficulty===0")
a=s.index(" if(plan==='fusion'&&round>=4&&")
b=s.index('\n const fusionPotential=',a)
s=s[:a]+" const focus=p187Focus(p),pursuing=plan==='fusion'&&!pressure&&focus?.lv===2;"+s[b:]
change("[u.sh,u.co,u.n,u.lv,u.a,u.h].join(',')", "[u.sh,u.co,u.lv,!!u.tauntShield].join(',')")
change("if(plan==='math'&&(F145_NUMBER_RULES.some(r=>r[0]===group.name)||['Ascending corner ladder','Descending corner ladder','Pyramid'].includes(group.name)))", "if(plan==='shape'&&['Ascending corner ladder','Descending corner ladder','Pyramid','Same shape','Alternating shapes'].includes(group.name))")
change('if(u.sh===focus)value+=(u.lv===1?8:u.lv===2?35:100)', 'if(p187FitFocus(u,focus))value+=(u.lv===1?5:u.lv===2?18:0)')
change('if(pursuing&&u.sh===focus&&u.lv===1&&p.board.filter(x=>x.sh===focus&&x.lv===2).length<3){gain+=12;if(sell>=0&&b[sell].sh===focus)gain-=b[sell].lv===2?35:8;}','if(pursuing&&p187FitFocus(u,focus)){gain+=u.lv===2?12:5;if(sell>=0&&p187FitFocus(b[sell],focus))gain-=b[sell].lv===2?35:8;}')
change("p.board.filter(v=>v.sh===u.sh&&v.lv===u.lv).length*12+p.board.filter(v=>v.sh===u.sh&&v.n===u.n&&v.lv===u.lv&&(v.co===u.co||v.co===10)).length*24", "p187Matches(p.board,u)*36")
change('step<22;step++','step<(easy?9:22);step++')
change('if(changed<12&&transforms())','if(!easy&&changed<12&&transforms())')
change('rolls<(hard?7:5)','rolls<(hard?7:easy?2:5)')
change('pass<(hard?3:2)','pass<(hard?3:easy?1:2)')
change("if(p.shop.length&&!p.frozen&&p.shop.some((u,i)=>acquisition(u,'shop',i).gain>8)&&act({act:'freeze'}))yield;act({act:'ready'});", "if(p.shop.length&&!p.frozen&&p.shop.some((u,i)=>acquisition(u,'shop',i).gain>8)&&act({act:'freeze'}))yield;if(!easy&&p187Shield(g,side))yield;act({act:'ready'});")
# Old number-based near-completion hints cannot enter Pure.
a=s.index("for(let i=0;i+2<b.length;i++){const triple=b.slice(i,i+3).map(u=>u.n)")
b=s.index('\n',a)
# tail on same line includes closing preview block; preserve structural braces by replacing its old conditions with false instead.
change("if(triple[0]!==triple[1]&&triple[0]===triple[2]", "if(false&&triple[0]!==triple[1]&&triple[0]===triple[2]")
change("if(!groups.some(g=>['Ascending accelerating numbers','Descending accelerating numbers'].includes(g.name)","if(false&&!groups.some(g=>['Ascending accelerating numbers','Descending accelerating numbers'].includes(g.name)")
marker="click('arcadeTravel36',fastArcade36);"
assert s.count(marker)==1
s=s.replace(marker,(root/'pure187.js').read_text(encoding='utf-8')+'\n'+marker,1)
p.write_text(s,encoding='utf-8')
print('Pure v1.87',hashlib.sha256(p.read_bytes()).hexdigest())
assert hashlib.sha256(p.read_bytes()).hexdigest()=='9593d87c0824bdbfc5935ea2480fcdbe530e7e9f3afa7a012c99c91815e25e38', 'Unexpected Pure v1.87 HTML hash'
