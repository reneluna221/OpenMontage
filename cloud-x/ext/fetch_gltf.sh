#!/usr/bin/env bash
# Descarga selectiva (sparse, solo .glb + README) de modelos de KhronosGroup/glTF-Sample-Assets (commit fijado) en ext/vendor/gltf.
# uso: bash ext/fetch_gltf.sh [Modelo ...]   (por defecto: el conjunto CC0/CC-BY revisado). Los modelos de la lista NO_USAR se rechazan.
set -euo pipefail
cd "$(dirname "$0")"; C=e124e8d8d7330a5372bc2b4d00d39a4a9d7997ea
NO_USAR=" BrainStem DamagedHelmet "          # BrainStem: Poser EULA · DamagedHelmet: parte CC BY-NC 4.0 (no comercial)
M=("$@"); [[ ${#M[@]} -eq 0 ]] && M=(Fox ToyCar WaterBottle Lantern BoomBox FlightHelmet Avocado CesiumMan RiggedFigure)
for n in "${M[@]}"; do [[ "$NO_USAR" == *" $n "* ]] && { echo "RECHAZADO por licencia: $n"; exit 1; }; done
d=vendor/gltf; mkdir -p "$d"; cd "$d"; [[ -d .git ]] || { git init -q; git remote add origin https://github.com/KhronosGroup/glTF-Sample-Assets; git config core.sparseCheckout true; }
: > .git/info/sparse-checkout; echo "LICENSE.md" >> .git/info/sparse-checkout; echo "LICENSES/" >> .git/info/sparse-checkout
for n in "${M[@]}"; do echo "Models/$n/README.md" >> .git/info/sparse-checkout; echo "Models/$n/glTF-Binary/" >> .git/info/sparse-checkout; done
git fetch -q --depth 1 --filter=blob:none origin "$C"; git checkout -q FETCH_HEAD
for n in "${M[@]}"; do echo "ok $n  $(ls Models/$n/glTF-Binary/*.glb 2>/dev/null | head -1)  $(grep -o -i -E 'Creative Commons (Zero|Attribution)[^]]*' Models/$n/README.md | head -2 | tr '\n' ';')"; done
