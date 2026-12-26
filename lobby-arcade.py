from pathlib import Path
import argparse,hashlib,json,zipfile
ROOT=Path(__file__).resolve().parent
BASE='7085b8b3386de3404f6c50e8577ef93ee0bc297fdf08032a0a4cdae79bb5c9fa'
BOOT="""<script>if(window.parent!==window&&['#kintroop-lobby-banana','#kintroop-lobby-blade','#kintroop-lobby-pickle'].includes(location.hash))document.documentElement.dataset.kintroopArcade='loading';</script><style>html[data-kintroop-arcade] main{visibility:hidden}html[data-kintroop-arcade="loading"] #overlay{visibility:hidden}html[data-kintroop-arcade]{background:#101c29}</style>"""
def patch(source,script):
    anchor='<main><header>'
    assert source.count(anchor)==1
    for f in ('duelStart46','bvStart58','pickleStart55','rb57Receive','friendSendPresence52'):
        assert 'function '+f+'(' in source, f
    return source.replace(anchor,BOOT+anchor,1)+'\n<script>\n'+script+'\n</script>\n'
def main():
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);p.add_argument('--archive',type=Path);a=p.parse_args()
    f=a.out/'index.html';old=f.read_bytes();assert hashlib.sha256(old).hexdigest()==BASE,'Unexpected Rooted baseline'
    script=(ROOT/'lobby-arcade.js').read_text();new=patch(old.decode(),script).encode()
    assert new.decode().replace(BOOT,'',1).removesuffix('\n<script>\n'+script+'\n</script>\n').encode()==old
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    f.write_bytes(new)
    (a.out/'arcade-lobby-status.json').write_text(json.dumps({'version':'3.66','feature':'kintroop-arcade-lobby','sha256':hashlib.sha256(new).hexdigest()}))
    if a.archive:
        with zipfile.ZipFile(a.archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            for p in sorted(a.out.iterdir()):
                if p.is_file() and p.suffix in ('.html','.mp3'):z.write(p,p.name)
    assert hashes=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    print('Rooted lobby SHA-256',hashlib.sha256(new).hexdigest(),'Unchanged audio assets:',len(hashes))
if __name__=='__main__':main()
