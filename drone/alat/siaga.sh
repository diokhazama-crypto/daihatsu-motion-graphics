# siaga.sh [skala%] : muat adegan SEKALI dan tunggu perintah. Jalankan lewat run_in_background.
. "$(dirname "$0")/_atur.sh"; hidup && { echo "sudah ada render jalan"; exit 1; }
rm -f $W/sg/* $LOG; export THR=${THR:-4} PF=FAST DQ=BALANCED JALUR=penuh; exec $BPY $P/scene.py still siaga $W/sg ${1:-40} 4 > $LOG 2>&1
