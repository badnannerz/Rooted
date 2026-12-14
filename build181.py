from pathlib import Path
import sys, subprocess, hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v180' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build180.py'),str(out),str(archive)],check=True)
p=out/'index.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='edd9ba236758f30fdfd88aa226a2bdc8622511dc6a861301b52b0585662227a8'
s=p.read_text(encoding='utf-8')
def change(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
change('v1.80','v1.81')
change("F171_VERSION='1.80'","F171_VERSION='1.81'")
change('F102_LO=[0,1,4,8,12,16,21],F102_HI=[0,3,7,11,15,20,25]','F102_LO=[0,1,6,11,16,21,26],F102_HI=[0,5,10,15,20,25,30]')
change('F81_SHOP_CAP=[0,3,11,15,20,25,25]','F81_SHOP_CAP=[0,5,15,20,25,30,30]')
for a,b in [('1–3 / 4–7 / 8–11 / 12–15 / 16–20 / 21–25','1–5 / 6–10 / 11–15 / 16–20 / 21–25 / 26–30'),('caps 11/15/20/25/25','caps 15/20/25/30/30'),('from 1 to 25; Gold','from 1 to 30; Gold'),('Normal 25, Gold','Normal 30, Gold'),("z==='party'?25:","z==='party'?30:"),('[0,25,125','[0,30,125'),('>25?2:1','>30?2:1'),('n=>n>25','n=>n>30'),("l===1&&n>25","l===1&&n>30"),('caps 25/125/unlimited','caps 30/125/unlimited')]:change(a,b)
# Three-term doubling is acceleration, including all scaled and reversed forms.
change('Number.isInteger(r)&&r>=2&&b.slice(1).every((v,i)=>v===b[i]*r)','Number.isInteger(r)&&r>=2&&(a.length<3||((b[0]===1||b[0]===r)&&!(r===2&&a.length===3)))&&b.slice(1).every((v,i)=>v===b[i]*r)')
change('if(a.length<4||!a.every(x=>Number.isSafeInteger(x)&&x>0))','if(a.length<3||f145Ratio(a)||!a.every(x=>Number.isSafeInteger(x)&&x>0))')
change("['Ascending accelerating numbers',4,","['Ascending accelerating numbers',3,")
change("['Descending accelerating numbers',4,","['Descending accelerating numbers',3,")
change('function f145AccelPyramid(a){return f145AccelMeta(a)}','function f145AccelPyramid(a){return !f145Pyramid(a,true)&&f145AccelMeta(a)}')
change('const side=f158ValleySide(a);if(!side)return false;','const side=f158ValleySide(a);if(!side||f145Ratio(side))return false;')
change('F149_ACCEL=[0,0,0,0,14,30,31,32]','F149_ACCEL=[0,0,0,6,14,30,31,32]')
change('F149_GEO=[0,0,0,8,24,40,45,50]','F149_GEO=[0,0,0,12,26,42,46,50]')
change("case 'Exponential pyramid':return n===5?32:85","case 'Exponential pyramid':return n===5?40:90")
change("case 'Inverted exponential pyramid':return n===5?48:128","case 'Inverted exponential pyramid':return n===5?60:135")
change('Math.round(v*f161PopulationFactor(a)*100)/100',"Math.round(v*(name.toLowerCase().includes('exponential')?f181Mastery(a):f161PopulationFactor(a))*100)/100")
change('Population mastery: ${f161PopulationFactor(ns).toFixed(2)}× base number reward',"Population mastery: ${(g.name.toLowerCase().includes('exponential')?f181Mastery(ns):f161PopulationFactor(ns)).toFixed(2)}× base number reward")
change('start*step**x','start===1?step**x:start**(x+1)')
change("if(kind==='acc'&&n<4)return 'Accelerating ladders require at least 4 recruits.';","if(kind==='acc'&&n<3)return 'Accelerating ladders require at least 3 recruits.';")
change("if((kind==='acc'||kind==='alt')&&n<4)","if((kind==='acc'&&n<3)||(kind==='alt'&&n<4))")
change("(kind.startsWith('acc')&&!kind.toLowerCase().includes('peak')&&!kind.toLowerCase().includes('valley')||kind==='alternating')&&n<4","(kind==='alternating')&&n<4")
change('alternating and accelerating ladders need 4+','alternating ladders need 4+; accelerating ladders need 3+')
change('Accelerating pyramids that are also exponential use the exponential stat bonus.','Three-term doubling (1–2–4 and scaled/reversed variants) is accelerating, including mirrored pyramids. True exponential powers take precedence over other accelerating triples.')
change('for a constant integer ratio of 2 or more','for successive integer powers of the starting base (or beginning at 1 with a chosen base)')
change('+8/24/40/45/50 base scale','+12/26/42/46/50 base scale')
change('exponential pyramid +32/85','exponential pyramid +40/90')
change('exponential +48/128','exponential +60/135')
change('Pick a pattern, length, starting population and step/ratio.','Pick a pattern, length, starting population and step. Exponential uses the starting population as its base; at start 1, step selects the base.')
change('This shorter version does not also trigger accelerating side chains because each side is only 3 recruits long.','Both three-recruit accelerating side chains also count.')
# Catalog examples must be valid power recipes rather than doubling triples.
change('f171Nums(num,n,1,2)','f171Nums(num,n,1,num.startsWith(\'geo\')&&(n===3||n===5&&/peak|valley/i.test(num))?3:2)')
change("if(max>=1){const b=Math.min(start,max);f174Apply(base,'n',units.map(k=>geo?k*b:k+b));", "if(geo){notes.push(f181Fit(base,dir,start,start===1?ratio:2));}else if(max>=1){const b=Math.min(start,max);f174Apply(base,'n',units.map(k=>k+b));")
marker="click('arcadeTravel36',fastArcade36);"
assert s.count(marker)==1
s=s.replace(marker,(root/'powers181.js').read_text(encoding='utf-8')+'\n'+marker,1)
p.write_text(s,encoding='utf-8')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='1dc0dc67469984b286e4292b35205145aebab23958a77feb8e2d6d71a6a22f92','Unexpected release HTML hash'
print('ROOTED v1.81',hashlib.sha256(p.read_bytes()).hexdigest())
