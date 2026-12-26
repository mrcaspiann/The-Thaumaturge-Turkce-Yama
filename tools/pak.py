"""UE5 .pak (v11) reader. Usage: pak.py list | pak.py extract <regex> <outdir>"""
import ctypes, io, re, struct, sys
from pathlib import Path

GAME = Path(__file__).resolve().parents[2]
PAK = GAME / 'TheThaumaturge/Content/Paks/pakchunk0-Windows.pak'
OODLE = GAME.parent / 'Cyberpunk 2077/bin/x64/oo2ext_7_win64.dll'
_dll = None


def oodle(data, n):
    global _dll
    if _dll is None:
        _dll = ctypes.WinDLL(str(OODLE))
        _dll.OodleLZ_Decompress.restype = ctypes.c_int64
        _dll.OodleLZ_Decompress.argtypes = [ctypes.c_char_p, ctypes.c_int64, ctypes.c_char_p, ctypes.c_int64] + \
            [ctypes.c_int] * 3 + [ctypes.c_void_p, ctypes.c_int64] + [ctypes.c_void_p] * 3 + [ctypes.c_int64, ctypes.c_int]
    out = ctypes.create_string_buffer(n + 64)
    r = _dll.OodleLZ_Decompress(data, len(data), out, n, 1, 0, 0, None, 0, None, None, None, 0, 3)
    if r != n:
        raise ValueError(f'oodle {r} != {n}')
    return out.raw[:n]


def rd(f, fmt):
    v = struct.unpack('<' + fmt, f.read(struct.calcsize('<' + fmt)))
    return v[0] if len(v) == 1 else v


def fstr(f):
    n = rd(f, 'i')
    if n < 0:
        return f.read(-n * 2).decode('utf-16-le')[:-1]
    return f.read(n).decode('utf-8')[:-1]


class Pak:
    def __init__(self, path=PAK):
        self.f = f = open(path, 'rb')
        f.seek(-221, 2)
        ft = io.BytesIO(f.read(221))
        ft.read(16)
        enc, magic, self.version, off, size = rd(ft, 'BIIqq')
        assert magic == 0x5A6F12E1 and not enc, (hex(magic), enc)
        ft.read(20)
        self.methods = [None] + [ft.read(32).rstrip(b'\0').decode() for _ in range(5)]
        f.seek(off)
        ix = io.BytesIO(f.read(size))
        self.mount = fstr(ix)
        self.count, self.seed = rd(ix, 'iQ')
        if rd(ix, 'I'):
            ix.read(36)
        assert rd(ix, 'I'), 'no directory index'
        doff, dsize = rd(ix, 'qq')
        ix.read(20)
        self.enc = ix.read(rd(ix, 'i'))
        f.seek(doff)
        d = io.BytesIO(f.read(dsize))
        self.files = {}
        for _ in range(rd(d, 'i')):
            dn = fstr(d)
            for _ in range(rd(d, 'i')):
                fn = fstr(d)
                self.files[(dn + fn).lstrip('/')] = rd(d, 'i')

    def read(self, name):
        e = io.BytesIO(self.enc)
        e.seek(self.files[name])
        fl = rd(e, 'I')
        bs = rd(e, 'I') if fl & 0x3f == 0x3f else (fl & 0x3f) << 11
        off = rd(e, 'I' if fl >> 31 & 1 else 'Q')
        us = rd(e, 'I' if fl >> 30 & 1 else 'Q')
        m = fl >> 23 & 0x3f
        cs = rd(e, 'I' if fl >> 29 & 1 else 'Q') if m else us
        nb = fl >> 6 & 0xffff
        assert not fl >> 22 & 1, 'encrypted'
        if not m:
            self.f.seek(off + 53)
            return self.f.read(us)
        sizes = [cs] if nb == 1 else [rd(e, 'I') for _ in range(nb)]
        self.f.seek(off + 57 + 16 * nb)
        out = b''
        for s in sizes:
            out += oodle(self.f.read(s), min(bs or us, us - len(out)))
        assert len(out) == us
        return out


if __name__ == '__main__':
    p = Pak()
    if sys.argv[1] == 'list':
        print(p.version, p.mount, p.count, hex(p.seed), p.methods)
        for n in sorted(p.files):
            print(n)
    else:
        rx, out, k = re.compile(sys.argv[2]), Path(sys.argv[3]), 0
        for n in p.files:
            if rx.search(n):
                t = out / n
                t.parent.mkdir(parents=True, exist_ok=True)
                t.write_bytes(p.read(n))
                k += 1
        print('extracted', k)
