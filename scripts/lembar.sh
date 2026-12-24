#!/bin/bash
# Lembar gambar cepat, satu peramban. Pakai: scripts/lembar.sh <Id> <nama> <frame...>  (SKALA=0.35 KOLOM=6 LEBAR=330; PAKAI=1 memakai bundle yang sudah ada). Komponen harus menerima prop `peta`.
set -e; cd "$(dirname "$0")/.."; ID=${1:?}; N=${2:?}; shift 2; J=$#; D=out/lembar_$N; mkdir -p "$D"; rm -f "$D"/f/*.jpeg
B=out/bundle_$ID; if [ -z "$PAKAI" ] || [ ! -d "$B" ]; then npx remotion bundle --out-dir "$B" >/dev/null 2>&1; fi
npx remotion render "$B" "$ID" "$D/f" --sequence --image-format=jpeg --props="{\"peta\":[$(echo "$@" | tr ' ' ',')]}" --frames=0-$((J-1)) --scale=${SKALA:-0.35} --muted --gl=swangle --timeout=170000 --concurrency=4 --log=error
C=${KOLOM:-6}; ffmpeg -v error -y -pattern_type glob -i "$D/f/*.jpeg" -vf "scale=${LEBAR:-330}:-2,tile=${C}x$(((J+C-1)/C)):padding=6" -frames:v 1 "$D.png"; echo "$D.png"
