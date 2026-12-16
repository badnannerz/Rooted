from pathlib import Path
import hashlib,sys,subprocess,zlib,base64
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
if '--from-base' not in sys.argv: subprocess.run([sys.executable,str(root/'build286.py'),str(out),str(archive)],check=True)
p=out/'index.html';s=p.read_text(encoding='utf-8')
assert hashlib.sha256(s.encode()).hexdigest()=='628499cc114578c9fdb4882064959b549c80c58c16d6768c46fa36c071fcf1d1'
raw=(root/'book287.b64').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='e307f0228063019335572715c107be01c0e282c4ff50b67a7bf6039ed80950d2'
js=zlib.decompress(base64.b64decode(raw)).decode()
assert hashlib.sha256(js.encode()).hexdigest()=='2f3665f12c34bbc490c21402f2cc1efcd5cc77fb2c2f560c1a6df5d8915657d1'
start=s.index('function p285Ready');end=s.index('</script>',start);s=s[:end]+'\n'+js+'\n'+s[end:]
old="esc(f99Benefit(picked))}"+chr(96)+":'No active formation · try 3 equal numbers, 3 same colors or a number ladder'"
new="esc(f99Benefit(picked))}<small class=\"p287-trigger\">"+chr(36)+"{esc(p287StripReason(picked,b))}</small>"+chr(96)+":'No active formation · try three matching colors or an ordered shape pattern'"
assert s.count(old)==1;s=s.replace(old,new)
s=s.replace('v2.86','v2.87').replace("F171_VERSION='2.86","F171_VERSION='2.87")
s=s.replace('</html>','<style>.p287-trigger{display:block;font-size:11px;line-height:1.35;margin-top:3px;opacity:.9;white-space:normal;overflow-wrap:anywhere}#p287-list{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,270px),1fr));gap:9px}#p287-list .p287-type{display:block;margin-top:4px;color:#e6c98c}#p287-list .p274-entry{display:grid;gap:4px}#p287-list .fg-tabs button{min-height:44px}</style>\n</html>')
actual=hashlib.sha256(s.encode()).hexdigest();assert actual=='f4836e7288406f2e6608b1738a448fcf4c4682ce5add444d8450bb1771eff8c4',actual;print(actual);p.write_text(s,encoding='utf-8')
