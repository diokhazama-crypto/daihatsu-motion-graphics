"""Menulis src/emak/gambar.json: daftar frame tokoh yang tersedia tiap adegan (dari public/sales-vs-emak/adegan)."""
import glob, json, os, re
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); d = {}
for p in sorted(glob.glob(f'{A}/public/sales-vs-emak/adegan/a*_tokoh_*.webp')):
    k, n = re.search(r'(a\d+)\w*?_tokoh_(\d+)', os.path.basename(p)).groups(); d.setdefault(k, []).append(int(n))
json.dump(d, open(f'{A}/src/emak/gambar.json', 'w')); print({k: len(v) for k, v in d.items()})
