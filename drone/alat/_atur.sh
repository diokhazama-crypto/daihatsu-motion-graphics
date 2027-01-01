# dipakai semua alat. Wajib: P=drone/<proyek>. Opsional: W (folder kerja), BPY (python ber-bpy), CV (python ber-cv2)
cd "$(dirname "${BASH_SOURCE[0]}")/../.."; : "${P:?isi P=drone/<proyek>}"; W=${W:-$PWD/out/kerja/$(basename $P)}; mkdir -p $W/sg
BPY=${BPY:-$PWD/out/bv/bin/python}; CV=${CV:-python3}; LOG=$W/sg.log
hidup(){ pgrep -f "still siag[a]" >/dev/null; }
