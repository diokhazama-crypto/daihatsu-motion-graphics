#!/bin/bash
# Lembar gambar cepat. Pakai: scripts/still.sh <KomposisiId> <nama> <frame...>  (SKALA=0.5, KOLOM=6) -> out/still_<nama>/ dan out/still_<nama>.png
cd "$(dirname "$0")/.."; ID=${1:?}; N=${2:?}; shift 2; D=out/still_$N; [ -e "$D" ] && { echo "nama sudah dipakai: $D"; exit 1; }; mkdir -p "$D"; npx tsc | head -20
npx remotion bundle --out-dir "$D/bundle" >/dev/null 2>&1; J=$#
printf '%05d\n' "$@" | xargs -P4 -I{} sh -c "npx remotion still $D/bundle $ID $D/{}.jpeg --frame=\$(expr {} + 0) --scale=${SKALA:-0.5} --image-format=jpeg --gl=swangle --timeout=170000 2>&1 | grep -iE 'error' | head -3"
C=${KOLOM:-6}; ffmpeg -v error -y -pattern_type glob -i "$D/*.jpeg" -vf "scale=330:-2,tile=${C}x$(((J+C-1)/C)):padding=6" -frames:v 1 "$D.png"; echo "$D.png"
