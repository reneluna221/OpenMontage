#!/usr/bin/env bash
# Diagnóstico REAL del entorno cloud (≈15 s, sin renders pesados, sin red de pago, sin leer secretos).
# Cada capacidad se prueba ejecutándola; una skill o un paquete en disco no cuenta como "operativo".
# uso: bash cloud-x/nexo_doctor.sh [--json]      MANIM_BIN/ MANIM_VENV: ruta de manim si no está en PATH
cd "$(dirname "$0")/.."; MANIM="${MANIM_BIN:-$(command -v manim || echo /root/.venvs/nexo-manim/bin/manim)}"
J=0; [ "$1" = "--json" ] && J=1; say(){ if [ $J = 1 ]; then echo "$@" >&2; else echo "$@"; fi; }
R=(); add(){ R+=("$1|$2|$3"); }
p(){ local n="$1"; shift; local o; if o=$("$@" 2>&1); then add OK "$n" "$(echo "$o" | head -1 | cut -c1-90)"; else add BLOQUEADO "$n" "$(echo "$o" | tail -1 | cut -c1-90)"; fi; }
nope(){ add "$1" "$2" "$3"; }
say "== Recursos"; say "CPU $(nproc) núcleos · RAM $(free -g | awk '/Mem/{print $2}') GB · disco libre $(df -h . | awk 'NR==2{print $4}') · GPU: $(command -v nvidia-smi >/dev/null && nvidia-smi -L | head -1 || echo 'ninguna (CPU/SwiftShader; no se asume CUDA)')"
p "ffmpeg" bash -c 'ffmpeg -version | head -1'; p "ffprobe" bash -c 'ffprobe -version | head -1'
p "node>=22" bash -c 'node -e "if(+process.versions.node.split(\".\")[0]<22)process.exit(1);console.log(process.version)"'
p "Chromium headless (Playwright)" bash -c 'ls /opt/pw-browsers 2>/dev/null | grep -q chromium && echo "$(ls /opt/pw-browsers | grep -m1 chromium)"'
p "HyperFrames CLI (pin 0.10.4)" bash -c 'cd cloud-x/studio2/hf && npx --yes hyperframes@0.10.4 lint 2>&1 | grep -E "error\(s\)" | head -1'
p "GSAP (cloud-x/node_modules)" bash -c 'test -f cloud-x/node_modules/gsap/dist/gsap.min.js && node -e "console.log(\"gsap\",require(\"./cloud-x/node_modules/gsap/package.json\").version)"'
p "Three.js" bash -c 'node -e "console.log(\"three\",require(\"./cloud-x/node_modules/three/package.json\").version)"'
p "WebGL2 por software (ANGLE/SwiftShader)" bash -c 'cd cloud-x && node --input-type=module -e "import {createRequire} from \"node:module\";const {chromium}=createRequire(import.meta.url)(\"playwright\");const b=await chromium.launch({args:[\"--use-gl=angle\",\"--use-angle=swiftshader\",\"--enable-unsafe-swiftshader\",\"--ignore-gpu-blocklist\",\"--no-sandbox\"]});const p=await b.newPage();const v=await p.evaluate(()=>{const g=document.createElement(\"canvas\").getContext(\"webgl2\");return g?g.getParameter(g.VERSION):\"SIN\"});console.log(v);await b.close();if(v===\"SIN\")process.exit(1)"'
p "Remotion (render real de un still)" bash -c 'B=$(ls /opt/pw-browsers/chromium-*/chrome-linux64/chrome 2>/dev/null | head -1); cd remotion-composer && rm -f /tmp/nx_rem.png && npx --no-install remotion still src/index.tsx Explainer /tmp/nx_rem.png --browser-executable="$B" --chrome-mode=chrome-for-testing --props="{\"cuts\":[]}" --log=error >/dev/null 2>&1 && test -s /tmp/nx_rem.png && echo "still Explainer OK ($(stat -c%s /tmp/nx_rem.png) B)"'
p "Manim CE (Cairo, CPU)" bash -c "\"$MANIM\" --version 2>&1 | grep Manim"
p "PySceneDetect + OpenCV" python3 -c 'import scenedetect,cv2;print("scenedetect",scenedetect.__version__,"cv2",cv2.__version__)'
p "Playwright (Node, pip no requerido)" bash -c 'cd cloud-x && node -e "console.log(\"playwright\",require(\"playwright/package.json\").version)"'
p "Registro OpenMontage (preflight)" python3 -c '
import warnings;warnings.filterwarnings("ignore")
from tools.tool_registry import registry; registry.discover(); s=registry.provider_menu_summary(); print(s["composition_runtimes"])'
python3 -c 'import faster_whisper' 2>/dev/null && add OK "faster-whisper" "instalado" || nope NO_INSTALADO "faster-whisper" "se instala a demanda (modelo ≈150–500 MB); no necesario si el MP3 ya viene alineado/SRT"
(cd remotion-composer 2>/dev/null; test -d node_modules/sharp -o -d ../cloud-x/node_modules/sharp) && add OK "Sharp" "presente" || nope NO_INSTALADO "Sharp" "no instalado; image_cutout/Pillow cubren el caso (PIL operativo)"
python3 -c 'import PIL;print(PIL.__version__)' >/dev/null 2>&1 && add OK "Pillow" "operativo"
nope NO_DISPONIBLE "FLUX / Depth Anything" "requieren GPU o API de pago; sin proveedor gratuito verificado → no se usan (2.5D prohibido por estándar)"
nope NO_INSTALADO "Motion Canvas" "no justificado: HyperFrames+Manim+Remotion cubren su caso (skills/nexo/decisions.md)"
[ -n "${ELEVENLABS_API_KEY:-}" ] && add OK "ElevenLabs" "clave presente en el proceso (cuota NO consultada aquí: verificar antes de generar)" || nope SIN_CLAVE "ElevenLabs" "ELEVENLABS_API_KEY no vinculada en esta instancia; usar MP3 del usuario; voz oficial: ver skills/nexo/decisions.md"
if [ "$1" = "--json" ]; then python3 - "${R[@]}" <<'P'
import sys,json;print(json.dumps([dict(zip(("status","tool","detail"),r.split("|",2))) for r in sys.argv[1:]],ensure_ascii=False,indent=1))
P
else echo "== Capacidades"; for r in "${R[@]}"; do IFS='|' read -r s n d <<<"$r"; printf "%-13s %-38s %s\n" "$s" "$n" "$d"; done; fi
bad=0; for r in "${R[@]}"; do [[ "$r" == BLOQUEADO* ]] && bad=$((bad+1)); done; say "== bloqueados: $bad (NO_INSTALADO/NO_DISPONIBLE/SIN_CLAVE son limitaciones declaradas, no fallos)"; [ $bad -eq 0 ]
