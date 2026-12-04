#!/usr/bin/env bash
# Renderiza una superposición de Archivo Nexo (HyperFrames, HTML+GSAP, sin WebGL) a WebM con transparencia.
# uso: bash hf/render_overlay.sh <lower-third|kinetic-title|end-card> [salida.webm]      (4 s, 1080×1920, 30 fps; ~20 s en CPU)
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"; out="$(realpath -m "${2:-$here/../out/hf_$1.webm}")"; mkdir -p "$(dirname "$out")"
p="$here/archivo-nexo-overlays"; mkdir -p "$p/vendor" "$p/fonts"; [ -f "$p/vendor/gsap.min.js" ] || cp "$here/../node_modules/gsap/dist/gsap.min.js" "$p/vendor/"; cp -n "$here/../fonts/manrope-latin-700-normal.woff2" "$here/../fonts/Inter-Regular.otf" "$p/fonts/" 2>/dev/null || true
cd "$p" && npx --no-install hyperframes render -c "compositions/$1.html" --format webm -o "$out" -f 30 -w 2 --quiet >/dev/null && echo "→ $out"
