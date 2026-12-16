"""ROOTED v2.63: Arcane formations are disabled in Speed only."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build262.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='cf125f8d759eac8c5baa4e005eccd7c9f4d4d67fc07bf28f272ca025b9ffff77'
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
rep('function p261Find(b){if(b.length<3)return [];','function p261Find(b){if(b.length<3||P238_SPEED||b.some(u=>u.speedMode))return [];')
rep('const arcs=opening[side].groups.filter(g=>g.arcane).map(g=>','const arcs=(P238_SPEED||t.some(u=>u.speedMode)?[]:opening[side].groups.filter(g=>g.arcane)).map(g=>')
rep('function p261Active(u,key,member=false){return (u?.p261Arcs||[])','function p261Active(u,key,member=false){if(P238_SPEED||u?.speedMode)return undefined;return (u?.p261Arcs||[])')
rep("f171Card('Arcane formations','<p>One exact colored anchor", "f171Card('Arcane formations','<p>Pure only; Arcane formations do not activate in Speed. One exact colored anchor")
s=s.replace('v2.62','v2.63').replace("F171_VERSION='2.62","F171_VERSION='2.63")
actual=hashlib.sha256(s.encode()).hexdigest()
assert actual=='d2c60d7c2422e76e963de9354a557e413cb060f362689daea014c0b937643c8e',actual
print(actual)
p.write_text(s,encoding='utf-8')
