"""Menulis src/emak/gambar.json: daftar frame tokoh (60 fps) yang tersedia tiap pandangan di public/sales-vs-emak/pandang."""
import glob, json, os, re
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); d = {}
for p in sorted(glob.glob(f'{A}/public/sales-vs-emak/pandang/p*_????.webp')):
    k, n = re.search(r'(p\d+)_(\d+)\.webp', os.path.basename(p)).groups(); d.setdefault(k, []).append(int(n))
json.dump(d, open(f'{A}/src/emak/gambar.json', 'w')); print({k: len(v) for k, v in d.items()})
