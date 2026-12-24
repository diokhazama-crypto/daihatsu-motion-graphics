#!/bin/bash
# Lembar gambar cepat (halaman dimuat sekali saja). Pakai: SKALA=0.4 KOLOM=6 scripts/lembar.sh <Id> <nama> <frame,frame,...>; komposisi harus menerima prop `daftar`
cd "$(dirname "$0")/.."; ID=${1:?}; N=${2:?}; L=${3:?}; D=out/lb_$N; mkdir -p "$D"; npx tsc | head -20; J=$(tr ',' '\n' <<<"$L" | wc -l); C=${KOLOM:-6}
npx remotion render src/index.ts "$ID" "$D/s" --sequence --image-format=jpeg --props="{\"daftar\":[$L]}" --frames=0-$((J-1)) --scale=${SKALA:-0.4} --gl=swangle --timeout=170000 --concurrency=4 --muted --log=error 2>&1 | grep -iE "error|TypeError|at " | head -12
ffmpeg -v error -y -pattern_type glob -i "$D/s/*.jpeg" -vf "scale=${LEBAR:-330}:-2,tile=${C}x$(((J+C-1)/C)):padding=6" -frames:v 1 "$D/lembar.jpg"; ls "$D/s" | wc -l; echo "$D/lembar.jpg"
