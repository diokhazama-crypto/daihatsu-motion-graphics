#!/bin/bash
# uji.sh <keluaran> <skala> <spp> nama.. ; foto + grading + lembar
S=${KERJA:-/tmp/grogot}; o=$1; k=$2; p=$3; shift 3; cd "$(git rev-parse --show-toplevel)"
${BPY:-python3} drone/grogot/scene.py still $(IFS=,; echo "$*") $S/f $k $p > $S/r.log 2>&1; grep -E "FRAME|Error|petak|File|rumah" $S/r.log | tail -14; $(git rev-parse --show-toplevel)/drone/grogot/alat/lb.sh $o "$@"
