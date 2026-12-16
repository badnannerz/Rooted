from pathlib import Path
import sys,hashlib,subprocess,zipfile,zlib,base64
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build289.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8');assert hashlib.sha256(s.encode()).hexdigest()=='5eefd053a8cd3f75f4a42aa4b581f34156d0c5444dece55663250c2a345a71c5'
js=zlib.decompress(base64.b64decode((root/'save290.b64').read_bytes()))
assert hashlib.sha256(js).hexdigest()=='4af3ba5754f3f3e9da49ffd420cd58ce20a5eec23787f5cfab5538a88c9f0dd8'
old="(!pressure||p.board.length>=5)";assert s.count(old)==1;s=s.replace(old,"(!pressure||p.board.length>=g.settings.shapes)")
s=s.replace('v2.89','v2.90').replace("F171_VERSION='2.89","F171_VERSION='2.90")
s=s.replace('</html>','<script>\n'+js.decode('utf-8')+'\n</script>\n<style>#p290-save-exit{white-space:nowrap;font-size:12px}#p278-exit .p278-actions{flex-wrap:wrap}#p278-exit .p278-actions button{flex:1 1 85px}</style>\n</html>')
assert hashlib.sha256(s.encode()).hexdigest()=='8038904639c890dc6d4299e4f6255a3906a8311a1e6150238cf124919731df37'
p.write_text(s,encoding='utf-8')
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for name in ['index.html','pure.html','banana-blitz-theme.mp3','blade-step-theme.mp3','formations-theme.mp3']: z.write(out/name,name)
print(hashlib.sha256(s.encode()).hexdigest())
