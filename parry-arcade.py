from pathlib import Path
import argparse,hashlib,json,zipfile
BASE='4ac763f527a692ba718c92a2b987dde8a5245f1e4d14322089addd54e5777fb4'
OLD='parryBuffer:.05,parryStart:.085,parryEnd:.265,parryRecovery:.57'
# Extend both the active end and total action by 5 fixed 60Hz frames.
# Startup and recovery duration stay the same (10 -> 15 active frames).
NEW='parryBuffer:.05,parryStart:.085,parryEnd:.3483333333333333,parryRecovery:.6533333333333333'
def main():
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);p.add_argument('--archive',type=Path);a=p.parse_args()
    f=a.out/'index.html';old=f.read_bytes()
    assert hashlib.sha256(old).hexdigest()==BASE,'Unexpected score baseline'
    assert old.count(OLD.encode())==1,'Unexpected parry definition'
    new=old.replace(OLD.encode(),NEW.encode(),1)
    assert new.replace(NEW.encode(),OLD.encode(),1)==old
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    f.write_bytes(new)
    sha=hashlib.sha256(new).hexdigest()
    (a.out/'arcade-parry-status.json').write_text(json.dumps({'feature':'blade-parry-15-frames','sha256':sha}))
    if a.archive:
        with zipfile.ZipFile(a.archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            for p in sorted(a.out.iterdir()):
                if p.is_file() and p.suffix in ('.html','.mp3'):z.write(p,p.name)
    assert hashes=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    print('Rooted parry SHA-256',sha,'unchanged original audio assets:',len(hashes))
if __name__=='__main__':main()
