# Q=<folder kerja> bash do.sh [batas detik] [baris log] < perintah.py   : jalankan perintah di adegan yang sudah dimuat
n=$(grep -c SELESAI "$Q/log"); cat > "$Q/p.tmp"; mv "$Q/p.tmp" "$Q/perintah.py"
for i in $(seq 1 ${1:-100}); do [ $(grep -c SELESAI "$Q/log") -gt $n ] && break; sleep 1; done; tail -${2:-8} "$Q/log"
