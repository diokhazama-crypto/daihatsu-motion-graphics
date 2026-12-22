#!/bin/sh
# Karakter: "AvatarSample_A" oleh VRoid Project (boleh komersial & modifikasi, tanpa wajib kredit).
set -e; cd "$(dirname "$0")/.."; mkdir -p public/vrm; T=$(mktemp -d)
(cd "$T" && npm pack @v-idol/vidol-agent-sample-a@1.0.0 --silent >/dev/null && tar xzf ./*.tgz)
cp "$T/package/model.vrm" public/vrm/a.vrm; rm -r "$T"
