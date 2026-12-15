"""Reconstruct the tested v2.17 release from content-addressed embedded assets."""
from pathlib import Path
import hashlib, lzma, re, shutil, subprocess, sys, tempfile, zipfile

root = Path(__file__).resolve().parent
out = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
archive = Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'rooted.zip'
expected = {'index.html': '8874c659157a44963e298cdaed1eddae716dddb8f0adeb41fd3258e114d8584a', 'pure.html': '7cb734540b2811d30393a442dde18a6aa3dce8837afd71ff526f1b3c1cf4b2ac', 'banana-blitz-theme.mp3': '7a6d1290855d1bbf0a1e2b9da6280e515002e9edbdfc8267cd36b19d069ca417', 'blade-step-theme.mp3': '34b05eff1a3a5bbd2c5be3d60406250034709b40ad56f3b01949dc9b8b85d972', 'formations-theme.mp3': 'e45878149ae4b3bf472d5e51706b630a5c5629fca57fb9db6db1fd56a6cb25d4'}
def digest(b): return hashlib.sha256(b).hexdigest()
compressed=(root/'source217.xz').read_bytes()
if digest(compressed) != '8ffed4c32f9df713f69013a6d4de90c260fef5dc534328363977c866db3bb351':
    raise RuntimeError('Source template hash mismatch')
template=lzma.decompress(compressed)
pattern=rb'\x00([0-9a-f]{64})\x00'
needed={m[1].decode() for m in re.finditer(pattern,template)}

def assemble(z):
    assets={digest(m[0]):m[0] for m in re.finditer(rb'[A-Za-z0-9+/=]{1000,}',z.read('index.html'))}
    if not needed.issubset(assets):
        raise ValueError('Embedded assets missing')
    files={name:z.read(name) for name in expected if name!='index.html'}
    files['index.html']=re.sub(pattern,lambda m:assets[m[1].decode()],template)
    for name,data in files.items():
        if digest(data)!=expected[name]: raise ValueError('Release hash mismatch: '+name)
    return files

# Most releases can reuse the original base archive directly. If its assets
# differ, reconstruct the prior production build in a disposable directory.
try:
    with zipfile.ZipFile(archive) as z: files=assemble(z)
except (KeyError,ValueError):
    with tempfile.TemporaryDirectory(prefix='rooted-v212-') as d:
        tmp=Path(d); copied=tmp/'rooted.zip'; shutil.copyfile(archive,copied)
        subprocess.run([sys.executable,str(root/'build212.py'),str(tmp/'dist'),str(copied)],check=True)
        with zipfile.ZipFile(copied) as z: files=assemble(z)
out.mkdir(parents=True,exist_ok=True)
for name,data in files.items(): (out/name).write_bytes(data)
print('ROOTED v2.17 verified:',expected['index.html'])
