from pathlib import Path
import hashlib, subprocess, sys, zipfile
root = Path(__file__).resolve().parent
out = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive = Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build307.py'),str(out),str(archive)],check=True)
p=out/'index.html'
old=p.read_bytes()
assert hashlib.sha256(old).hexdigest()=='da3a5179267fed313a364de24e3ab8f0b4370c2a11a4e3c0e784fe28ef8a4a06'
s=old.decode()
for a,b in [["function f106Sell(u){return u?.saleCredit??(u?.lv===3?9:u?.lv===2?3:1)}","function f106Sell(u){return Math.max(1,u?.saleCredit??(u?.lv===3?9:u?.lv===2?3:1))}"],["const credit=f106Sell(u),base=f86Base(1,1,u.co)","const credit=Math.max(2,f106Sell(u)),base=f86Base(1,1,u.co)"],["saleCredit:u.lv>1?(k===keep?credit-normalCredit:normalCredit):(k?credit-Math.floor(credit/2):Math.floor(credit/2))","saleCredit:u.lv>1?(k===keep?credit-normalCredit:normalCredit):1"],["Split pieces share the original resale value.","Both split pieces sell for at least 1g; evolved splits retain the remaining resale credit on the evolved piece."],["Resale credit and shields are shared, never duplicated.","Each split piece sells for at least 1g. Evolved resale credit is shared, and shields carry over only once."],["(shared sale credits after splitting)","(split pieces sell for at least 1g each; evolved resale credit is shared)"],["Only Normal recruits can split; primary colors and Rainbow cannot. Resale credit is shared.","Splits cost 1/2/3g for Normal/Gold/Platinum; primary colors and Rainbow cannot split. Each piece sells for at least 1g."],["Gold and Platinum preserve tier while merging and can never split.","Gold and Platinum preserve the higher tier when merging; on splitting, one chosen piece retains evolution and the other becomes Normal."],["v3.07","v3.08"],["F171_VERSION='3.07","F171_VERSION='3.08"]]:
    assert s.count(a)==(6 if a=='v3.07' else 1),(a,s.count(a))
    s=s.replace(a,b)
new=s.encode()
assert hashlib.sha256(new).hexdigest()=='5a11c6e39f86f146b85a594f11a62a0730cb35c43faff09f30e3350e1f15a710'
p.write_bytes(new)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in ['index.html','pure.html','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3']:
        z.write(out/name,name)
print('ROOTED v3.08',hashlib.sha256(new).hexdigest())
