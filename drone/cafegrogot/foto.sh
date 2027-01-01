#!/bin/bash
# foto.sh <folder> <skala%> <spp> "kafe sudut,sudut" ... : satu proses render, berurutan
cd "$(dirname "$0")/../.."; o=$1; p=$2; s=$3; shift 3; for k in "$@"; do set -- $k; PF=FAST ${PY:-python3} drone/cafegrogot/scene.py $1 $2 $o $p $s; echo "SELESAI $1"; done
