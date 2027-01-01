# render.sh <folder> <skala%> <spp> <langkah> <fps> <detik> [BALANCED|FAST] : satu sesi render +-115 menit, bisa disambung.
# Draf : render.sh out/draf 40 1 2 30 73 FAST       HD : render.sh out/hd 160 3 1 30 73
# WAJIB lewat run_in_background (timeout 7200000); nohup/setsid mati ketika chat diam. Selesai sesi: jalankan lagi.
. "$(dirname "$0")/_atur.sh"; F=$1; hidup && { echo "sudah ada render jalan"; exit 1; }
mkdir -p $F; for f in $(ls -t $F/*.jpg 2>/dev/null | head -2); do [ "$(tail -c2 $f | od -An -tx1 | tr -d ' \n')" = ffd9 ] || { echo "buang gambar terpotong $f"; rm $f; }; done
rm -f $LOG; bash drone/alat/siaga.sh & Q=$!
until grep -qE "^SIAGA" $LOG 2>/dev/null; do kill -0 $Q 2>/dev/null || { echo MATI; tail -5 $LOG; exit 1; }; sleep 2; done
echo "anim $F $2 $3 $4 $5 ${7:-BALANCED}" > $W/sg/m; mv $W/sg/m $W/sg/minta.txt
while [ $SECONDS -lt ${BATAS:-6900} ] && ! grep -qE "^(BERES|GAGAL)" $LOG; do kill -0 $Q 2>/dev/null || { echo MATI; tail -5 $LOG; exit 1; }; sleep 2; done
touch $W/sg/henti; until grep -qE "^(BERES|GAGAL)" $LOG; do kill -0 $Q 2>/dev/null || break; sleep 1; done; grep "^GAGAL" $LOG
echo selesai > $W/sg/m; mv $W/sg/m $W/sg/minta.txt; wait $Q; echo "GAMBAR $(ls $F/*.jpg | wc -l) / $(( ($6*$5+$4-1)/$4 ))"; date
