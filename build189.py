from pathlib import Path
import sys, subprocess, hashlib
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
archive=Path(sys.argv[2]) if len(sys.argv)>2 else root/'rooted.zip'
if '--from-v188' not in sys.argv:
    subprocess.run([sys.executable,str(root/'build188.py'),str(out),str(archive)],check=True)
expected_in={'index.html':'98a65b01e3c0a6859b5cd71e85f1b49d44cdfa0abdac8a9fe1e19450771c97e3','pure.html':'1e92e0947ba26988c985393e2aef1d8b46f987ce45a29336fe11e3292fc46a03'}
expected_out={'index.html':'a75b6d40086609d33d5a817376c8607c1a017d3bd8b15a5fb81f03a91562aae2','pure.html':'1b0bf096dad9bb19beb3febecffa7f296628efe39def9b096fde1c9395d45144'}
for filename,expected in expected_in.items():
    p=out/filename
    assert hashlib.sha256(p.read_bytes()).hexdigest()==expected, filename
    s=p.read_text(encoding='utf-8')
    def change(a,b):
        global s
        assert s.count(a)==1,(filename,a,s.count(a))
        s=s.replace(a,b,1)
    s=s.replace('v1.88','v1.89').replace("F171_VERSION='1.88'","F171_VERSION='1.89'")
    if filename=='pure.html':
        change('<div class="f132armytitle"><small>PURE · YOUR BUILD · ${f183Limit(v.settings.shapes)} SHAPE MODE</small><strong>${esc(f126Title(active))}</strong></div>', '<div class="f132armytitle f189title"><strong title="${esc(f126Title(active))}">${esc(f126Title(active))}</strong></div>')
        change('${f183Limit(v.settings.shapes)<7?`<small class="f183legend">⚔ Slots 1–${f183Limit(v.settings.shapes)} fight · ${f183Limit(v.settings.shapes)+1}–7 reserve / fusion</small>`:\'\'}','')
        change("if(v.phase==='recruit'&&bar.classList.contains('f132armytitle'))", "if(v.phase==='recruit'&&bar.classList.contains('f132armytitle')&&!bar.classList.contains('f189title'))")
        css='.f132armytitle.f189title{display:grid;grid-template-columns:minmax(0,1fr);gap:2px;padding:2px 4px;text-align:center}.f132armytitle.f189title>strong{display:block;min-width:0;width:100%;white-space:normal;overflow-wrap:anywhere;font-size:clamp(13px,3.4vw,17px);line-height:1.12}.f132armytitle.f189title>.f134controls{justify-self:center;margin:0;max-width:100%;flex-wrap:wrap;justify-content:center}'
        change('</style><main>',css+'</style><main>')
    p.write_text(s,encoding='utf-8')
    assert hashlib.sha256(p.read_bytes()).hexdigest()==expected_out[filename],filename
    print(filename,hashlib.sha256(p.read_bytes()).hexdigest())
