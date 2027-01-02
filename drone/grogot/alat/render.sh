#!/bin/bash
# render bertahap 30 fps; bingkai yang sudah ada dilewati, mengulang bila proses mati
S=${KERJA:-/tmp/grogot}; cd "$(git rev-parse --show-toplevel)"; export PF=FAST DQ=BALANCED
for l in 30 10 5 1; do for c in 1 2 3; do ${BPY:-python3} drone/grogot/scene.py video 30,0,1350,$l $S/v 160 3 >> $S/v.log 2>&1 && break; sleep 5; done; done; echo SELESAI >> $S/v.log
