"""Apply isolated direct arcade launch route to the exact Rooted v3.66 output."""
from pathlib import Path
import argparse, hashlib, zipfile

root = Path(__file__).resolve().parent
BASE = "074aad2a4a4f5011616989009eb667f22aea7adac586460bc9ec9df5866a3631"
ROUTES = "'#arcade-banana','#arcade-blade','#arcade-pickle','#arcade-scripture'"
BOOT = f"""<script>if([{ROUTES}].includes(location.hash))document.documentElement.dataset.directArcade='loading';</script><style>html[data-direct-arcade] main{{visibility:hidden}}html[data-direct-arcade="loading"] #overlay{{visibility:hidden}}html[data-direct-arcade]{{background:#101c29}}.direct-arcade-error{{position:fixed;top:25%;left:50%;transform:translateX(-50%);z-index:9999;padding:14px;color:#fff;background:#28424b;border-radius:12px;white-space:nowrap}}</style>"""
def patch(source, launch):
    anchor = '<main><header>'
    if source.count(anchor) != 1:
        raise ValueError('Expected exactly one Rooted main element')
    for fn in ('climbTitleScreen40','duelTitle46','pickleTitle55','arcadeHome31'):
        if ('function '+fn+'(') not in source:
            raise ValueError('Missing cabinet entry: '+fn)
    # Prepaint hide world only in exact direct routes. Keep dimensions for canvas.
    # Append after all Rooted patches. The generated HTML has a permissive trailing body.
    return source.replace(anchor,BOOT+anchor,1)+'\n<script>\n'+launch+'\n</script>\n'

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('out',type=Path)
    parser.add_argument('--archive',type=Path)
    args=parser.parse_args()
    path=args.out/'index.html'
    old=path.read_bytes()
    if hashlib.sha256(old).hexdigest()!=BASE:
        raise SystemExit('Refusing unknown Rooted baseline; expected exact v3.66 SHA '+BASE)
    launch=(root/'arcade-launch.js').read_text()
    source=old.decode()
    new=patch(source,launch).encode()
    # Exact reverse check: only these two inserts, no modified music/code/assets.
    restored=new.decode().replace(BOOT,'',1).removesuffix('\n<script>\n'+launch+'\n</script>\n')
    if restored.encode()!=old:
        raise SystemExit('Unexpected change to original Rooted content')
    sound_hashes={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in args.out.glob('*.mp3')}
    path.write_bytes(new)
    print('Rooted v3.66 direct arcade SHA-256',hashlib.sha256(new).hexdigest())
    if args.archive:
        with zipfile.ZipFile(args.archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            for item in sorted(args.out.iterdir()):
                if item.is_file() and item.suffix in ('.html','.mp3'):
                    z.write(item,item.name)
    after={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in args.out.glob('*.mp3')}
    if sound_hashes!=after:
        raise SystemExit('Existing audio asset changed')
    print('Verified unchanged original content plus',len(after),'existing audio assets')
if __name__=='__main__':main()
