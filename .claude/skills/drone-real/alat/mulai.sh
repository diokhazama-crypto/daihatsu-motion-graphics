# Q=<folder kerja> bash mulai.sh   (dari folder drone/; jalankan di latar). Siap bila $Q/log berisi SIAP
mkdir -p "$Q"; rm -f "$Q/perintah.py"; exec python3 ${SCENE:-scene.py} siaga "$Q" > "$Q/log" 2>&1
