"""Speed-only cumulative shape availability: 3 / 5 / 7 / 9 / 10 / 10."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v236' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build236.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='32c8e294ab084636c9254c7231c0fabe9edd02103c803a566441a830787ef3fc'
s=s.replace('v2.36','v2.37').replace("F171_VERSION='2.36","F171_VERSION='2.37")
old="""// New complex shapes are craftable from tier one; rare natural offers enter in tiers 4–6.
 let shape=f112ShopShape(r,t);const rare=f77Rand(r);if(t===4&&rare<.01)shape=7;else if(t===5&&rare<.04)shape=rare<.03?7:8;else if(t===6&&rare<.10)shape=rare<.05?7:rare<.08?8:9;let co="""
new="""// Speed conveyor unlocks 3, 5, 7, 9, 10, 10 corners cumulatively. Crafting is not tier-gated.
 const weights=[[45,35,20],[30,25,20,16,9],[21,20,18,16,12,9,4],[15,15,15,14,12,10,8,7,4],[12,12,12,12,12,10,9,9,7,5],[8,9,10,11,12,12,11,10,9,8]][t-1];let q=f77Rand(r)*100, c=weights.length;for(let i=0;i<weights.length;i++){q-=weights[i];if(q<0){c=i+1;break;}}const shape=sh(c);f77Rand(r); // Preserve the existing color/evolution random stream.
 let co="""
assert s.count(old)==1;s=s.replace(old,new)
actual=hashlib.sha256(s.encode()).hexdigest();expected='d8d65fd21385455660a0d1524d7364a38e20c1603f9e6bd59ea81cfd5fa6f072'
if expected!='TO_BE_SET' and actual!=expected: raise RuntimeError('v2.37 hash mismatch '+actual)
p.write_text(s,encoding='utf-8');print('ROOTED v2.37',actual)
