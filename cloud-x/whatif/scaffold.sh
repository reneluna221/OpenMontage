#!/usr/bin/env bash
# Crea un proyecto "What If" (simulación 3D vertical: ciudades, fuerzas, destrucción, cielo/FX) en cloud-x/work/<nombre>, sin CDN.
# uso: bash whatif/scaffold.sh <nombre> "<Título>"      luego:  cd work/<nombre> && node tools/shoot.mjs 5 12 --w=540 --h=960   (fotogramas de prueba)
set -euo pipefail
cd "$(dirname "$0")/.."; n="${1:?nombre}"; t="${2:-$1}"; d="work/$n"
bash ext/fetch.sh what-if-video-kit >/dev/null; (cd ext/npm && npm ci --no-audit --no-fund >/dev/null)
node ext/vendor/what-if-video-kit/skills/disaster-animation/scripts/scaffold.mjs "$d" "$t" --no-three
mkdir -p "$d/lib"; cp ext/npm/node_modules/three/build/three.min.js "$d/lib/three.min.js"   # three r149 (MIT) desde npm fijado
(cd "$d/tools" 2>/dev/null || { mkdir -p "$d/tools"; cd "$d/tools"; }; [ -f package.json ] || npm init -y >/dev/null; npm i --no-audit --no-fund puppeteer-core@24.15.0 >/dev/null)
echo "listo: $d"
