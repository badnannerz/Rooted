from pathlib import Path
import argparse,hashlib,json,zipfile
ROOT=Path(__file__).resolve().parent
BASE='77c4030ca4faff99a43c43285eb6c9de7a4bf0c51e3e0896f98b8788bd4be4e1'
BOOT="""<script>if(window.parent!==window&&['#kintroop-watch-banana','#kintroop-watch-blade','#kintroop-watch-pickle'].includes(location.hash))document.documentElement.dataset.kintroopWatch='loading';</script><style>html[data-kintroop-watch] main{visibility:hidden}html[data-kintroop-watch="loading"] #overlay{visibility:hidden}html[data-kintroop-watch]{background:#101c29}</style>"""
def patch(source,script):
    anchor='<main><header>';assert source.count(anchor)==1
    for f in ('bvPaint58','duelPaint46','picklePaint55'):assert 'function '+f+'(' in source
    return source.replace(anchor,BOOT+anchor,1)+'\n<script>\n'+script+'\n</script>\n'
def main():
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);p.add_argument('--archive',type=Path);a=p.parse_args()
    f=a.out/'index.html';old=f.read_bytes();assert hashlib.sha256(old).hexdigest()==BASE,'Unexpected stage1 baseline'
    script=(ROOT/'spectator-arcade.js').read_text();new=patch(old.decode(),script).encode()
    assert new.decode().replace(BOOT,'',1).removesuffix('\n<script>\n'+script+'\n</script>\n').encode()==old
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    f.write_bytes(new);(a.out/'arcade-spectator-status.json').write_text(json.dumps({'feature':'kintroop-spectators','sha256':hashlib.sha256(new).hexdigest()}))
    if a.archive:
        with zipfile.ZipFile(a.archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            for p in sorted(a.out.iterdir()):
                if p.is_file() and p.suffix in ('.html','.mp3'):z.write(p,p.name)
    assert hashes=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    print('Rooted spectators SHA-256',hashlib.sha256(new).hexdigest(),'Unchanged audio assets:',len(hashes))
if __name__=='__main__':main()
