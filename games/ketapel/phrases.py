"""Daftar semua kalimat yang diucapkan Enci (dipakai untuk membuat rekaman suara)."""
import re
NUM = ['nol','satu','dua','tiga','empat','lima','enam','tujuh','delapan','sembilan','sepuluh','sebelas','dua belas','tiga belas','empat belas','lima belas','enam belas','tujuh belas','delapan belas','sembilan belas','dua puluh']
COL = ['merah','biru','kuning','hijau','ungu','oranye','pink']
SHAPES = ['lingkaran','segitiga','kotak','bintang','hati']
SHAPE_NAME = ['kotak','balok panjang','segitiga','lingkaran','bintang']
LET = [('E','Enci'),('K','Kucing'),('T','Tikus'),('B','Bintang'),('P','Pink'),('U','Ungu'),('O','Oranye'),('S','Salju'),('A','Awan'),('M','Merah'),('H','Hijau'),('L','Lingkaran')]
HER = ['Super Enci','Kucing Ungu','Kucing Putih','Kucing Oranye','Kucing Pink']
FRI = ['Kura-kura','Hamster Petir','Bintang Laut']
SKILL = ['Sinar Hati!','Hover Menukik!','Angin Puyuh!','Pukulan Super!','Laso Benang!','Cangkang Memantul!','Bom Confetti!','Hujan Bintang!']
EMO = ['senang','sedih','marah','kaget']
COST = ['Mahkota','Pita','Bunga Sakura','Bunga Matahari','Bintang','Topi','Kupu-kupu','Stroberi','Topi Tinggi','Topi Pantai','Topi Wisuda','Semanggi','Permata','Pelangi','Donat','Anak Ayam','Unicorn','Permen','Bulan','Kepingan Salju']
TRAIL = ['Warna Tim','Pelangi','Bintang','Hati','Gelembung']
THEME = ['Ini Taman Bunga! Ada banyak bunga dan kupu-kupu.','Ini Pantai! Ada pasir dan ombak laut.','Ini Negeri Salju! Dingin sekali, brrr!',
         'Ini Malam Bintang! Lihat bulan dan bintang di langit.','Ini Negeri Permen! Manis sekali, ada permen di mana-mana.']
P = []
P += NUM[1:]
P += [f'{NUM[n]} tikus!' for n in range(1, 21)]
P += [f'Kita mengalahkan {NUM[n]} tikus!' for n in range(1, 21)]
for c in COL: P += [f'Pilih warna {c}!', f'Pintar! Itu warna {c}!', f'Itu warna {c}. Coba lagi ya!', f'Ayo robohkan balok warna {c}!', f'Pintar! Itu balok {c}!']
for n in range(1, 21): P += [f'Mana angka {NUM[n]}?', f'Pintar! Itu angka {NUM[n]}!', f'Itu angka {NUM[n]}. Coba lagi ya!', f'Betul! Ada {NUM[n]}!']
P += ['Ada berapa? Ayo kita hitung!']
for s in SHAPES: P += [f'Pilih bentuk {s}!', f'Pintar! Itu {s}!', f'Itu {s}. Coba lagi ya!']
for s in SHAPE_NAME: P += [f'Ayo kenai bentuk {s}!', f'Pintar! Itu {s}!'] + [f'{s} {c}!' for c in COL]
for l, w in LET: P += [f'Mana huruf {l}? {l} untuk {w}!', f'Pintar! {l} untuk {w}!', f'Itu huruf {l}. Coba lagi ya!']
for w in ['besar', 'kecil']: P += [f'Pilih tikus yang paling {w}!', f'Pintar! Itu yang paling {w}!']
for h in HER:
    P += [f'Mana {h} yang di {a} kotak?' for a in ['atas', 'bawah']]
    P += [h, f'Pilih {h}!', f'Pintar! Itu {h}!', f'Itu {h}. Coba lagi ya!']
P += ['Pintar! Itu di atas!', 'Pintar! Itu di bawah!']
for e in EMO: P += [f'Mana wajah yang {e}?', f'Pintar! Itu wajah {e}!', f'Itu {e}. Coba lagi ya!']
P += FRI + SKILL + COST + TRAIL + THEME
P += ['Hmm, coba lagi ya!', 'Ketuk sekarang untuk jurus!', 'Lempar!', 'Hore! Bos Gugu Gaga Raksasa kalah!', 'Ayo kalahkan tikus yang paling atas!', 'Pintar! Itu yang paling atas!',
      'Lihat! Hebat sekali!', 'Hihi, tidak kena!', 'Ayo, pasti bisa! Ikuti titik-titiknya ya!', 'Awas! Bos Gugu Gaga Raksasa! Dia BESAR sekali!', 'Hore! Semua tikus kalah!',
      'Ada peti harta! Ketuk petinya!', 'Hore! Dapat kostum baru!', 'Hore! Dapat teman bonus!', 'Hore! Dapat jejak terbang baru!', 'Hore! Dapat dua puluh bintang!',
      'Kerja sama! Hebat sekali!', 'Tarik ke belakang, lalu lepaskan!', 'Ketuk layar untuk jurus!', 'Ketuk gambar untuk ganti teman!', 'Main bebas! Robohkan semua balok!',
      'Ayo Super Enci, robohkan benteng tikus!', 'Ayo main lagi!', 'Waktunya istirahat! Matanya capek.', 'Yang ini belum terbuka. Main terus ya!', 'Yang ini belum terbuka!', 'Halo!',
      'Maaf, kami tidak nakal lagi!', 'Kami menyerah!', 'Stiker baru!']
def norm(t): return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', t.lower())).strip()
PHRASES = list(dict.fromkeys(P))
# --- tambahan: suara di setiap momen (ditaruh di akhir supaya nomor file lama tetap) ---
EXTRA = ['Ayo Enci, kalahkan tikus-tikus!', 'Ayo semua, robohkan bentengnya!', 'Siap? Ayo kita mulai!', 'Ayo Enci, kalahkan Gugu Gaga!',
         'Ayo tarik ketapelnya!', 'Ayo Enci, lempar lagi!', 'Tikusnya masih ada, ayo!', 'Wuuush!', 'Kena!', 'Wah, roboh!', 'Hebat!',
         'Mihuuu!', 'Tinggal satu tikus lagi!', 'Aduh, pusing!', 'Hore!', 'Keren sekali!', 'Wah, baloknya jatuh!', 'Terima kasih, kucing-kucing!']
PHRASES = list(dict.fromkeys(P + EXTRA))
