#!/usr/bin/env bash
# Unduh (shallow clone) 20 repo open world ke folder "open world/".
# Aman diulang: repo yang sudah ada dilewati.
# Sumber daftar: https://x.com/seeconvm/status/2137567406092419115
set -uo pipefail
DEST="$(cd "$(dirname "$0")/.." && pwd)/open world"
mkdir -p "$DEST"
export DEST GIT_LFS_SKIP_SMUDGE=1 GIT_TERMINAL_PROMPT=0   # file LFS hanya jadi pointer

clone_one() {
  local repo="$1" dir="$DEST/${1##*/}" tmp="$DEST/.tmp-${1##*/}"
  if [ -e "$dir" ]; then echo "ADA    $repo"; return 0; fi
  rm -rf "$tmp"
  if (cd / && git clone -q --depth 1 "https://github.com/$repo" "$tmp") && mv "$tmp" "$dir"; then
    echo "OK     $repo"
  else
    echo "GAGAL  $repo"; return 1
  fi
}
export -f clone_one

xargs -P 4 -I{} bash -c 'clone_one "$1"' _ {} <<'REPOS'
ahujasid/mcp-for-blender
princeton-vl/infinigen
vvoovv/blosm
microsoft/TRELLIS.2
VAST-AI-Research/TripoSG
wgsxm/PartCrafter
RodZill4/material-maker
armory3d/armory
carson-katri/dream-textures
takram-design-engineering/three-geospatial
google/filament
OpenMoonRay/openmoonray
azakhary/humanoit
makehumancommunity/mpfb2
nv-tlabs/kimodo
Mesh2Motion/mesh2motion-app
Tencent-Hunyuan/HunyuanWorld-1.0
colmap/colmap
sparkjsdev/spark
BabylonJS/Babylon.js
REPOS
status=$?

# Submodule yang wajib untuk repo berikut
for r in TRELLIS.2 infinigen openmoonray; do
  git -C "$DEST/$r" submodule update -q --init --depth 1 --jobs 2 || { echo "GAGAL  submodule $r"; status=1; }
done

# Opsional: ./scripts/install_open_world.sh --deps
# Pasang dependensi repo yang tidak butuh GPU (perlu node 22 + uv).
if [ "${1:-}" = "--deps" ]; then
  for r in spark mesh2motion-app humanoit Babylon.js; do
    (cd "$DEST/$r" && npm ci --ignore-scripts --no-audit --no-fund) || { echo "GAGAL  deps $r"; status=1; }
  done
  (cd "$DEST/three-geospatial" && npx -y pnpm@10 install --frozen-lockfile --ignore-scripts) || { echo "GAGAL  deps three-geospatial"; status=1; }
  (cd "$DEST/mcp-for-blender" && { [ -d .venv ] || uv venv -q .venv; } && uv pip install -q --python .venv/bin/python -e .) || { echo "GAGAL  deps mcp-for-blender"; status=1; }
fi
exit "$status"
