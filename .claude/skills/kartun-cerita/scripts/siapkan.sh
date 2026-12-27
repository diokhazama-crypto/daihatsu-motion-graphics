#!/usr/bin/env bash
# Pasang semua kebutuhan ke satu folder cache (sekali saja, ~200 MB). Aman dijalankan ulang.
set -euo pipefail
C="${KARTUN_CACHE:-$HOME/.cache/kartun-cerita}"; mkdir -p "$C"; cd "$C"
command -v ffmpeg >/dev/null || { echo "ffmpeg belum ada: apt-get install -y ffmpeg"; exit 1; }
[ -d node_modules/three ] || { [ -f package.json ] || npm init -y >/dev/null; npm i --silent three@0.180 @fontsource/poppins@5; }
NODE_PATH="$(npm root -g)" node -e "require('playwright')" 2>/dev/null || [ -d node_modules/playwright ] || { npm i --silent playwright && npx playwright install chromium; }
python3 -c "import piper_tts, numpy" 2>/dev/null || python3 -c "import piper, numpy" 2>/dev/null || pip install -q piper-tts numpy
M=vits-piper-id_ID-news_tts-medium
[ -f "$M/id_ID-news_tts-medium.onnx" ] || { curl -fsSL -o m.tar.bz2 "https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/$M.tar.bz2"; tar xjf m.tar.bz2; rm m.tar.bz2; }
echo "Siap: $C"
