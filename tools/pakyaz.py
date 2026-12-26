"""UE5 .pak (v11, sıkıştırmasız) yazar."""
import hashlib, io, struct

SEED = 0x54525941


def fnv(path, seed):
    h = (0xcbf29ce484222325 + seed) & (2 ** 64 - 1)
    for b in path.lower().encode('utf-16-le'):
        h = ((h ^ b) * 0x100000001b3) & (2 ** 64 - 1)
    return h


def ws(s):
    return struct.pack('<i', len(s) + 1) + s.encode('ascii') + b'\0'


def write_pak(files, dest):
    data, enc, offs = io.BytesIO(), b'', {}
    for n, b in files.items():
        offs[n] = len(enc)
        enc += struct.pack('<III', 0xE0000000, data.tell(), len(b))
        data.write(struct.pack('<qqqI', 0, len(b), len(b), 0) + hashlib.sha1(b).digest() + struct.pack('<BI', 0, 0) + b)
    dirs = {'/': {}}
    for n in files:
        d, _, f = n.rpartition('/')
        parts = d.split('/')
        for i in range(1, len(parts) + 1):
            dirs.setdefault('/'.join(parts[:i]) + '/', {})
        dirs[d + '/'][f] = offs[n]
    phi = struct.pack('<I', len(files)) + b''.join(struct.pack('<Qi', fnv(n, SEED), o) for n, o in offs.items()) + struct.pack('<I', 0)
    fdi = struct.pack('<I', len(dirs)) + b''.join(
        ws(d) + struct.pack('<I', len(fs)) + b''.join(ws(f) + struct.pack('<i', o) for f, o in fs.items()) for d, fs in dirs.items())
    ioff, mount = data.tell(), ws('../../../')
    isize = len(mount) + 12 + 40 + 40 + 4 + len(enc) + 4
    sec = lambda o, b: struct.pack('<Iqq', 1, o, len(b)) + hashlib.sha1(b).digest()
    ix = mount + struct.pack('<iQ', len(files), SEED) + sec(ioff + isize, phi) + sec(ioff + isize + len(phi), fdi) + \
        struct.pack('<i', len(enc)) + enc + struct.pack('<i', 0)
    assert len(ix) == isize
    data.write(ix + phi + fdi + bytes(16) + struct.pack('<BIIqq', 0, 0x5A6F12E1, 11, ioff, isize) + hashlib.sha1(ix).digest() + bytes(160))
    dest.parent.mkdir(exist_ok=True)
    dest.write_bytes(data.getvalue())
