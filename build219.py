"""Build v2.19 on v2.18; preserve all combat rules and assets."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v218' not in sys.argv: subprocess.run([sys.executable,str(root/'build218.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='83c507a3dd9447995a90ac68915dc95a9066c9a33a97790a060940f683cbffa3'
s=s.replace('v2.18','v2.19').replace("F171_VERSION='2.18","F171_VERSION='2.19")
# Ruleset-neutral physical capacity, never change seven-corner or combat-size limits.
replacements={
 "return z==='party'?7:f102Slots(p)":"return z==='party'?p219Capacity(p):f102Slots(p)",
 'p.board.length>=7':'p.board.length>=p219Capacity(p)',
 'p.board.length<7':'p.board.length<p219Capacity(p)',
 'p.board.length===7':'p.board.length===p219Capacity(p)',
 'Array.from({length:7},(_,i)=>`<div class="f86slot':'Array.from({length:p219Capacity(p)},(_,i)=>`<div class="f86slot',
 'if(limit!==7)g.p.forEach((p,i)=>p.board=originals[i].slice(0,limit));':'g.p.forEach((p,i)=>p.board=originals[i].slice(0,limit));',
 'p.prev=f77Copy(p.board)':'p.prev=f77Copy(f183Active(p.board,g.settings?.shapes))',
 'if(f183Limit(g.settings.shapes)<7){for(let pass=0;':'if(p.board.length>f183Limit(g.settings.shapes)){for(let pass=0;',
 'Math.min(2,7-after.length)':'Math.min(2,p219Capacity(p)-after.length)',
 'if(b.length<7){for(let j=0;j<=b.length;j++)consider':'if(b.length<p219Capacity(p)){for(let j=0;j<=b.length;j++)consider',
 'if(b.length<7){\n  for(const [i,u] of shop.entries())':'if(b.length<p219Capacity(p)){\n  for(const [i,u] of shop.entries())',
 'Math.min(7,p.combatSlots||7)':'f183Limit(p.combatSlots)',
 'Math.min(7,n+2)':'n+2',
 'if(b.length<7)for(let j=0;j<=b.length;j++)':'if(b.length<p219Capacity(p))for(let j=0;j<=b.length;j++)',
 'if(b.length<7){for(let j=0;j<=b.length;j++){const a=b.slice()':'if(b.length<p219Capacity(p)){for(let j=0;j<=b.length;j++){const a=b.slice()',
 'if(b.length>0&&b.length<7)':'if(b.length>0&&b.length<p219Capacity(p))',
 'All seven slots remain available to build and fuse. Only the leftmost selected slots fight.':'Every army has four extra crafting bench slots. Only deployed slots fight.',
 'All seven slots can build, merge and fuse.':'Four additional crafting bench slots can build, merge and fuse without fighting.',
 '5 shapes · 2 reserves':'5 shapes · 4 reserves',
 '7 shapes · original':'7 shapes · 4 reserves',
 'fuse automatically when all non-Rainbow colors match':'qualify for fusion when all non-Rainbow colors match; human players confirm first',
 'Fusion is automatic. Whenever':'Fusion is automatic for CPU-controlled armies; manual players confirm first. Whenever',
 'they fuse into the leftmost slot':'they can fuse into the leftmost slot',
 'fuse automatically; matching color':'qualify for fusion; matching color',
 'fuse automatically; matching':'qualify for fusion; matching',
 'merge, split, sell and auto-fuse with adjacent recruits across the boundary':'merge, split, sell and fuse with adjacent recruits across the boundary after confirmation',
 'instead fuse automatically.':'instead qualify for fusion; confirm to evolve them.',
 'automatically fuse. Matching colors':'qualify for fusion. Confirm to evolve them. Matching colors',
 'fuse automatically. Normal → Gold → Platinum.':'qualify for fusion. Confirm to evolve: Normal → Gold → Platinum.',
 'to auto-fuse into Gold.':'to unlock Gold fusion.',
 'to auto-fuse into Platinum.':'to unlock Platinum fusion.',
 'Three adjacent matching shapes and':'Three adjacent matching shapes and',
 
}
for old,new in replacements.items():
 s=s.replace(old,new)
assert s.count('length:p219Capacity(p)},(_,i)=>`<div class="f86slot')==2
# Existing actions and game render are shared; the new module is appended after v2.18.
s=s.replace('</html>','<style>'+(root/'bench219.css').read_text()+'</style><script>'+(root/'bench219.js').read_text()+'</script>\n</html>')
expected='4c0f76d8cdcb2db7c5ae005580ca6d6fd86d0bf3a6f9c1d108b76e3f2baa74b5'
actual=hashlib.sha256(s.encode()).hexdigest()
if actual!=expected: raise RuntimeError('v2.19 release hash mismatch')
p.write_text(s,encoding='utf-8');print('ROOTED v2.19',actual)
