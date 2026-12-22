#!/bin/sh
# Karakter: "AvatarSample_A/B/C" oleh VRoid Project (boleh komersial & modifikasi, tanpa wajib kredit).
set -e; cd "$(dirname "$0")/.."; mkdir -p public/vrm
for k in a b c; do
  T=$(mktemp -d)
  (cd "$T" && npm pack "@v-idol/vidol-agent-sample-$k@1.0.0" --silent >/dev/null && tar xzf ./*.tgz)
  cp "$T/package/model.vrm" "public/vrm/$k.vrm"; rm -r "${T:?}"
done
