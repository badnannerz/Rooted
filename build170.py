from pathlib import Path
import sys, zipfile
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
if len(sys.argv)>2:
    with zipfile.ZipFile(sys.argv[2]) as z: z.extractall(out)
p=out/'index.html'
s=p.read_text(encoding='utf-8')
marker="click('arcadeTravel36',fastArcade36);"
if 'v1.70: actionable recruitment advice' not in s:
    assert s.count(marker)==1 and 'Chronicles of Light v1.69' in s
    s=s.replace('Chronicles of Light v1.69','Chronicles of Light v1.70',1)
    s=s.replace(marker,(root/'coach170.js').read_text(encoding='utf-8')+'\n'+marker,1)
    old="<p>${esc(hint.text)}</p>"
    assert s.count(old)==1
    s=s.replace(old,old+"${(hint.alternatives||[]).map(t=>'<p>'+esc(t)+'</p>').join('')}",1)
    p.write_text(s,encoding='utf-8')
assert 'Chronicles of Light v1.70' in p.read_text(encoding='utf-8')
