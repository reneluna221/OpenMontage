#!/usr/bin/env bash
# Control de calidad de un MP4 con el linter de ANVEAI/motion-pack (CPU; ojos y oídos: zona segura, gancho, sonido, ritmo, destellos).
# uso: bash qa/mp_lint.sh render.mp4 [formato]   (formatos: mp formats; para Shorts narrados use explainer o proof-clip)
set -euo pipefail
cd "$(dirname "$0")/.."; bash ext/fetch.sh anveai-motion-pack >/dev/null
python3 -c 'import soundfile, numpy, scipy, PIL' 2>/dev/null || python3 -m pip install --quiet "soundfile==0.13.1"
PYTHON=python3 node ext/vendor/anveai-motion-pack/tools/mp.mjs lint "$1" --format "${2:-explainer}" 2>&1 | grep -E "FAIL|WARN|score|PASS" | cut -c1-220
