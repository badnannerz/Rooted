from pathlib import Path
import base64, hashlib, json, subprocess, sys, zipfile, zlib
root = Path(__file__).resolve().parent
out = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else root / 'dist'
archive = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else root / 'rooted.zip'
if '--from-base' not in sys.argv:
    subprocess.run([sys.executable, str(root / 'build312.py'), str(out), str(archive)], check=True)
p = out / 'index.html'
old = p.read_bytes()
assert hashlib.sha256(old).hexdigest() == '374d291bd21585ce2b6261d08dfe4897990c698d75abf2b3422bce1cee5d2701', 'v3.12 source mismatch'
ops = json.loads(zlib.decompress(base64.b64decode((root / 'rooted313-delta.md').read_bytes())))
lines = old.decode('utf-8').splitlines(keepends=True)
for i, j, content in reversed(ops):
    lines[i:j] = [content]
new = ''.join(lines).encode('utf-8')
assert hashlib.sha256(new).hexdigest() == '389524f8dbbb3f5189d54777f091d41482fe978ae4905ed07629758d4dfff0e7', 'v3.13 source mismatch'
p.write_bytes(new)
track = (root / 'binary-grove.mp3').read_bytes()
assert hashlib.sha256(track).hexdigest() == '923aabd7090ac6358cd0f96a87687cce9169e8263dba2af081acb2c150cee4b9', 'Binary Grove audio mismatch'
(out / 'binary-grove.mp3').write_bytes(track)
tracks = [["hub-world.mp3","6ad55bce24e01064393ce96c048b9f5228f524af13348e329cc5308cb2d0328c"],["chromatic-woods.mp3","66bdbea34507f0947496522059b7fcfe3fc7fff6ba76f3d2f71ad8f9cf2b105e"],["ironroot-mountains.mp3","3fccb1fe56f4d6d17ce31b36d81fcdb77b5a960340781daa4f95e59e200b92a5"],["confluence-valley.mp3","4e5a36a235451c47e2f7f72f10f7c32fc3752ed755038cc796775889e124ff56"],["astral-marsh.mp3","43db7de56fb41d4553db44eb1c00d137604ce10c937b30ce3287207dc5d69386"],["gilded-citadel.mp3","fbbb61b2853236e638d7757a0153aeb1461f81de5ce729a9b2332692e9700a47"],["shattered-expanse.mp3","12ad407928aff12445f6241eba13b0df34109ad9bfbd02443e357a65fe908a6c"],["eternal-root.mp3","a762bf383e856d2713784a6fb3beb5cbb8e6b73b319144613718dad0be1bffa7"]]
for name, digest in tracks:
    data = (root / name).read_bytes()
    assert hashlib.sha256(data).hexdigest() == digest, name + ' audio mismatch'
    (out / name).write_bytes(data)
with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for name in ['index.html', 'pure.html', 'banana-blitz-theme.mp3', 'blade-step-theme.mp3', 'formations-theme.mp3', 'binary-grove.mp3'] + [name for name, _ in tracks]:
        z.write(out / name, name)
print('ROOTED v3.13', hashlib.sha256(new).hexdigest())
