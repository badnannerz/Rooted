from pathlib import Path
import argparse,hashlib,json,zipfile
ROOT=Path(__file__).resolve().parent
BASE='a09d96a4f13578bc6877e8f431819120177966a50570ae38dcc50ae0932f0898'
BOOT="""<script>if(window.parent!==window&&['#kintroop-solo-banana','#kintroop-solo-blade','#kintroop-solo-pickle'].includes(location.hash))document.documentElement.dataset.kintroopSolo='loading';</script><style>html[data-kintroop-solo] main{visibility:hidden}html[data-kintroop-solo="loading"] #overlay{visibility:hidden}html[data-kintroop-solo]{background:#101c29}</style>"""
HOOKS=[
 ("cabinetResult65('bananaSolo'+g.turbo,g.score);", "if(show)window.kintroopSoloScore?.('banana','bananaSolo'+g.turbo,g.score);"),
 ("r.last=e.kos;r.runs++;save();", "window.kintroopSoloScore?.('blade','bladeEndless',e.kos);"),
 ("cabinetResult65('pickleRally'+[50,100,150].indexOf(pickleCC56(result.cc)),result.best);cabinetMatch65('pickle',d,result);", "if(d.mode==='cpu')window.kintroopSoloScore?.('pickle','pickleRally'+[50,100,150].indexOf(pickleCC56(result.cc)),result.best);"),
]
def patch(source,script):
    anchor='<main><header>';assert source.count(anchor)==1
    s=source.replace(anchor,BOOT+anchor,1)
    for found,addition in HOOKS:
        assert s.count(found)==1,found
        s=s.replace(found,found+addition,1)
    return s+'\n<script>\n'+script+'\n</script>\n'
def main():
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);p.add_argument('--archive',type=Path);a=p.parse_args()
    f=a.out/'index.html';old=f.read_bytes();assert hashlib.sha256(old).hexdigest()==BASE,'Unexpected stage2 baseline'
    script=(ROOT/'score-arcade.js').read_text();new=patch(old.decode(),script).encode()
    back=new.decode().replace(BOOT,'',1).removesuffix('\n<script>\n'+script+'\n</script>\n')
    for found,addition in HOOKS:back=back.replace(found+addition,found,1)
    assert back.encode()==old
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    f.write_bytes(new);(a.out/'arcade-score-status.json').write_text(json.dumps({'feature':'kintroop-solo-scores','sha256':hashlib.sha256(new).hexdigest()}))
    if a.archive:
        with zipfile.ZipFile(a.archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            for p in sorted(a.out.iterdir()):
                if p.is_file() and p.suffix in ('.html','.mp3'):z.write(p,p.name)
    assert hashes=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in a.out.glob('*.mp3')}
    print('Rooted score adapter SHA-256',hashlib.sha256(new).hexdigest(),'Unchanged audio assets:',len(hashes))
if __name__=='__main__':main()
