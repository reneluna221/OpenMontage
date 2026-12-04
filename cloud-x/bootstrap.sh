#!/usr/bin/env bash
# Arranque reproducible de Cloud X en una sesión Linux limpia (sin GPU). Idempotente; no usa credenciales.
set -euo pipefail
cd "$(dirname "$0")"
need() { command -v "$1" >/dev/null || { echo "FALTA: $1"; exit 1; }; }
need node; need ffmpeg; need python3
node -e 'if (+process.versions.node.split(".")[0] < 20) { console.error("Se requiere Node >= 20 (probado: 22)"); process.exit(1); }'
python3 -c 'import numpy, scipy' 2>/dev/null || python3 -m pip install --quiet "numpy>=1.26" "scipy>=1.11"
npm ci --no-audit --no-fund                      # three 0.170.0 y playwright 1.63.0 (fijados en package-lock.json)
node -e 'require("playwright")' 2>/dev/null || { echo "playwright no resuelve"; exit 1; }
# prueba de humo: WebGL2 por software en Chromium headless
node --input-type=module -e '
import {createRequire} from "node:module"; const {chromium}=createRequire(import.meta.url)("playwright");
const b=await chromium.launch({args:["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--no-sandbox"]});
const p=await b.newPage(); const v=await p.evaluate(()=>{const g=document.createElement("canvas").getContext("webgl2"); return g? g.getParameter(g.VERSION):"SIN WEBGL2"});
console.log("WebGL:", v); await b.close(); if(v==="SIN WEBGL2") process.exit(1);'
bash ext/fetch.sh && python3 -c "import soundfile" 2>/dev/null || python3 -m pip install --quiet "soundfile==0.13.1"
mkdir -p out frames work
echo "Cloud X listo. Render de la prueba:  npm run render:industrial   (antes: python3 audio/industrial_test.py out/industrial_test_raw.wav && ffmpeg -y -i out/industrial_test_raw.wav -af loudnorm=I=-16:TP=-1.5:LRA=7 -ar 48000 out/industrial_test.wav)"
