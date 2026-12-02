"""Kalimat Enci untuk game Piano Ajaib."""
import re
WARNA = ['merah', 'oranye', 'kuning', 'hijau', 'biru muda', 'biru', 'ungu', 'pink']
P = []
for w in WARNA: P += [f'{w.capitalize()}!', f'Ketuk tuts warna {w}!', f'Pintar! Itu warna {w}!', f'Itu warna {w}. Coba lagi ya!']
P += ['Do!', 'Re!', 'Mi!', 'Fa!', 'Sol!', 'La!', 'Si!', 'Do tinggi!']
P += ['Ayo main piano!', 'Pilih lagu!', 'Ketuk tutsnya ya!', 'Ayo terus ketuk!', 'Hore! Lagunya selesai!', 'Hebat! Kamu jago main piano!',
      'Mode bebas! Ketuk tuts mana saja!', 'Halo! Aku Enci!', 'Ayo main lagi!', 'Lagu pilihan!', 'Kerlip Bintang!', 'Domba Kecil!',
      'Selamat Ulang Tahun!', 'Kebun Pak Tani!', 'Dayung Perahu!', 'Wah, merdu sekali!', 'Ketuk terus, lagunya jalan!', 'Yeay!', 'Keren!',
      'Ayo menari bersama!', 'Satu!', 'Dua!', 'Tiga!', 'Hihi!', 'Lonceng!', 'Piano!', 'Meong!', 'Gambang!', 'Pilih suara!']
def norm(t): return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', t.lower())).strip()
PHRASES = list(dict.fromkeys(P))
