from pathlib import Path
import argparse,hashlib,json,zipfile
BASE='7da99b59b7c65af1e69a6cb88b320303b5c22cbe46d2fab8d2217b4f0187d9b0'
SONG='blade-step-rounded-square-wave.mp3'
SONG_SHA='5a40f459cc806ad4f9e9d1b92130e7b3a4cc3d80eb990117e132f11fe37ecb4e'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def patch(s):
    old="blade:{src:'blade-step-theme.mp3'}"
    assert s.count(old)==1
    s=s.replace(old,"blade:{src:'"+SONG+"'}")
    # Hop evasion uses fixed simulation frames; a dodged strike takes its normal whiff path.
    reach="if(gap>(a.heavy?DUEL46.heavyReach:DUEL46.reach)){"
    assert s.count(reach)==1
    s=s.replace(reach,"if(gap>(a.heavy?DUEL46.heavyReach:DUEL46.reach)||(b.state==='hop'&&b.hopFrames>=1&&b.hopFrames<=6)){")
    rules='const KT_BLADE_RULES="blade-hop-analog-1";'
    assert s.count(rules)==1
    s=s.replace(rules,'const KT_BLADE_RULES="blade-hop-iframe-2";')
    start=s.index('<p>Slow steps. Exact spacing. One opening.</p>',s.index('function duelTitle46()'))
    end=s.index('<button id="duelCPU46"',start)
    assert 'Swipe' in s[start:end] or 'swipe' in s[start:end]
    s=s[:start]+('<p class="duelQuickHelp"><b>Move:</b> Slide or hold.<br><b>Hop:</b> Quick left/right swipe (6 invincible frames).<br><b>Strike:</b> Tap to slash, double tap to thrust, hold and release to charge.<br><b>Parry:</b> Tap the shield to deflect.</p>')+s[end:]
    return s
def main():
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);p.add_argument('--archive',type=Path);a=p.parse_args()
    f=a.out/'index.html';old=f.read_bytes();assert hashlib.sha256(old).hexdigest()==BASE
    asset=Path(__file__).parent/'arcade-assets'/SONG
    assert digest(asset)==SONG_SHA,'Uploaded song hash mismatch'
    hashes={p.name:digest(p) for p in a.out.glob('*.mp3') if p.name not in ('blade-step-theme.mp3',SONG)}
    new=patch(old.decode()).encode();f.write_bytes(new);sha=hashlib.sha256(new).hexdigest()
    (a.out/SONG).write_bytes(asset.read_bytes())
    (a.out/'blade-step-theme.mp3').unlink(missing_ok=True)
    (a.out/'arcade-blade-song-status.json').write_text(json.dumps({'feature':'blade-rounded-square-wave-concise-help-iframe','sha256':sha,'audio_sha256':SONG_SHA}))
    if a.archive:
        with zipfile.ZipFile(a.archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            for p in sorted(a.out.iterdir()):
                if p.is_file() and p.suffix in ('.html','.mp3'):z.write(p,p.name)
    assert hashes=={p.name:digest(p) for p in a.out.glob('*.mp3') if p.name not in ('blade-step-theme.mp3',SONG)}
    assert digest(a.out/SONG)==SONG_SHA
    print('Rooted Blade song SHA',sha,'audio SHA',SONG_SHA,'unchanged other audio assets',len(hashes))
if __name__=='__main__':main()
