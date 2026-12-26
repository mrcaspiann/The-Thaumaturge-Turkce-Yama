"""Türkçe yamayı ceviri/*.tsv dosyalarından derler. İngilizce metin içermez; anahtar bilgileri kendi oyununuzdan okunur.
  py -I tools\\derle.py "<oyun klasörü>" "<oo2core/oo2ext DLL yolu>"     ->  Turkce_Yama_P.pak"""
import sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(Path(__file__).parent))
import locres
import pak
from pakyaz import write_pak

if len(sys.argv) < 3:
    sys.exit(__doc__)
pak.OODLE = Path(sys.argv[2])
game = pak.Pak(Path(sys.argv[1]) / 'TheThaumaturge/Content/Paks/pakchunk0-Windows.pak')
unesc = lambda s: s.replace('\\\\', '\0').replace('\\r', '\r').replace('\\n', '\n').replace('\\t', '\t').replace('\0', '\\')
files, n, miss = {}, 0, 0
for f in sorted((Path(__file__).resolve().parents[1] / 'ceviri').glob('*.tsv')):
    tr = {}
    for l in f.read_text(encoding='utf-8').split('\n'):
        if l:
            ns, k, t = l.split('\t')
            tr[unesc(ns), unesc(k)] = unesc(t)
    name = f'TheThaumaturge/Content/Localization/{f.stem}/en/{f.stem}.locres'
    ver, d = locres.load(game.read(name))
    out = []
    for nh, ns, es in d:
        n += len(es)
        miss += sum((ns, k) not in tr and bool(x.strip()) for _, k, _, x in es)
        out.append((nh, ns, [(kh, k, sh, tr.get((ns, k), x)) for kh, k, sh, x in es]))
    files[name] = locres.dump(ver, out)
dest = Path('Turkce_Yama_P.pak')
write_pak(files, dest)
print('satır', n, 'çevrilmemiş', miss, 'dosya', len(files), '->', dest.resolve())
