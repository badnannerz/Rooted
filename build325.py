from pathlib import Path
import base64,zlib,hashlib
src=zlib.decompress(base64.b64decode(Path(__file__).with_name('rarity325.b64').read_bytes()))
exec(compile(src,__file__,'exec'))
assert hashlib.sha256(new).hexdigest()=='5971815788fe146beb9ff6ca8e2a030c9c7b3e78080ca631b0c1f488c47bb43e'
