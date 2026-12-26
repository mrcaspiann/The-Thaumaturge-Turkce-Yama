"""Unreal .locres (v1-v3) reader / writer. Hashes are kept, so output has the same keys."""
import io, struct

MAGIC = bytes.fromhex('0E147475674A03FC4A15909DC3377F1B')


def _rd(f, fmt):
    return struct.unpack('<' + fmt, f.read(struct.calcsize('<' + fmt)))[0]


def _rs(f):
    n = _rd(f, 'i')
    if n == 0:
        return ''
    if n < 0:
        return f.read(-n * 2).decode('utf-16-le', 'surrogatepass')[:-1]
    return f.read(n).decode('latin-1')[:-1]


def _ws(s):
    if s.isascii():
        return struct.pack('<i', len(s) + 1) + s.encode('ascii') + b'\0'
    b = s.encode('utf-16-le', 'surrogatepass')
    return struct.pack('<i', -(len(b) // 2 + 1)) + b + b'\0\0'


def load(data):
    """-> (version, [(ns_hash, ns, [(key_hash, key, src_hash, text)])])"""
    f = io.BytesIO(data)
    assert f.read(16) == MAGIC, 'legacy locres'
    ver = _rd(f, 'B')
    off = _rd(f, 'q')
    pos = f.tell()
    f.seek(off)
    strs = []
    for _ in range(_rd(f, 'i')):
        s = _rs(f)
        if ver >= 2:
            _rd(f, 'i')
        strs.append(s)
    f.seek(pos)
    if ver >= 2:
        _rd(f, 'I')
    out = []
    for _ in range(_rd(f, 'I')):
        nh = _rd(f, 'I') if ver >= 2 else 0
        ns = _rs(f)
        ents = []
        for _ in range(_rd(f, 'I')):
            kh = _rd(f, 'I') if ver >= 2 else 0
            k = _rs(f)
            sh = _rd(f, 'I')
            ents.append((kh, k, sh, strs[_rd(f, 'i')]))
        out.append((nh, ns, ents))
    return ver, out


def dump(ver, nss):
    idx, refs = {}, []
    body = b''
    total = 0
    parts = []
    for nh, ns, ents in nss:
        p = [struct.pack('<I', nh) if ver >= 2 else b'', _ws(ns), struct.pack('<I', len(ents))]
        for kh, k, sh, t in ents:
            if t not in idx:
                idx[t] = len(refs)
                refs.append(0)
            i = idx[t]
            refs[i] += 1
            p += [struct.pack('<I', kh) if ver >= 2 else b'', _ws(k), struct.pack('<Ii', sh, i)]
            total += 1
        parts.append(b''.join(p))
    head = (struct.pack('<I', total) if ver >= 2 else b'') + struct.pack('<I', len(nss))
    body = head + b''.join(parts)
    tail = struct.pack('<i', len(refs)) + b''.join(
        _ws(t) + (struct.pack('<i', refs[i]) if ver >= 2 else b'') for t, i in idx.items())
    return MAGIC + struct.pack('<Bq', ver, 25 + len(body)) + body + tail
