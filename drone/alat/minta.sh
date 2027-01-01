# minta.sh "d2 d5 a=x,y,z,tx,ty,tz,lensa" : foto jadi SATU lembar kecil $W/lembar.jpg (cukup sekali lihat)
# minta.sh "cek 1" : hitung jarak kamera ke benda | minta.sh "py berkas.py" : tambal kode tanpa memuat ulang
. "$(dirname "$0")/_atur.sh"; hidup || { echo "MATI: jalankan siaga.sh"; exit 1; }
until grep -q "^SIAGA" $LOG; do hidup || { tail -5 $LOG; exit 1; }; sleep 2; done
n=$(grep -c "^BERES" $LOG); g=$(grep -c "^GAGAL" $LOG); echo "$1" > $W/sg/m; mv $W/sg/m $W/sg/minta.txt
until [ $(grep -c "^BERES" $LOG) -gt $n ]; do hidup || { echo MATI; tail -5 $LOG; exit 1; }; sleep 1; done
[ $(grep -c "^GAGAL" $LOG) -gt $g ] && { grep "^GAGAL" $LOG | tail -1; exit 1; }
case "$1" in cek*) grep "^CEK" $LOG | tail -1 | cut -c1-400;; py*) ;; *) $CV drone/alat/lembar.py $P/grade.txt $W/lembar.jpg $(for a in $1; do echo $W/sg/${a%%=*}.jpg; done);; esac
