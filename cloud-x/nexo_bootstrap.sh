#!/usr/bin/env bash
# Recupera en una sesión cloud NUEVA lo que no persiste entre contenedores (apt, venv de Manim, fuente Manrope Nexo, PySceneDetect, node_modules, integraciones fijadas).
# Idempotente, gratuito, sin credenciales y TOLERANTE: nunca sale con error (apto como script de preparación del entorno).
# uso: bash cloud-x/nexo_bootstrap.sh [--check]     --check: solo informa qué falta, no instala nada
cd "$(dirname "$0")/.." || exit 0; CHECK=0; [ "$1" = "--check" ] && CHECK=1
VENV=/root/.venvs/nexo-manim; MISS=()
say(){ echo "[nexo-bootstrap] $*"; }
need(){ # need <nombre> <test> <instalar...>
  local n="$1" t="$2"; shift 2
  if bash -c "$t" >/dev/null 2>&1; then say "ok        $n"; return 0; fi
  MISS+=("$n"); if [ $CHECK = 1 ]; then say "FALTA     $n"; return 0; fi
  say "instalando $n"; bash -c "$*" >/tmp/nexo_bootstrap_$$.log 2>&1 && say "ok        $n" || { say "AVISO     $n no se pudo instalar (ver /tmp/nexo_bootstrap_$$.log)"; tail -n 2 /tmp/nexo_bootstrap_$$.log; }
}
need "libs de Cairo/Pango (Manim)" 'pkg-config --exists pangocairo' 'apt-get update -q && apt-get install -y -q libcairo2-dev libpango1.0-dev pkg-config python3-dev'
need "Manim CE en venv uv" "$VENV/bin/manim --version" "command -v uv >/dev/null || pip install -q uv; uv venv -q --python 3.13 $VENV && VIRTUAL_ENV=$VENV uv pip install -q manim fonttools brotli"
need "fuente Manrope Nexo (Manim)" 'fc-list | grep -q "Manrope Nexo"' "mkdir -p ~/.fonts && $VENV/bin/python - <<'P'
from fontTools.ttLib import TTFont
f=TTFont('cloud-x/fonts/manrope-latin-700-normal.woff2'); f.flavor=None
for r in f['name'].names:
    if r.nameID in (1,16,4): r.string='Manrope Nexo'
    if r.nameID in (2,17): r.string='Regular'
    if r.nameID==6: r.string='ManropeNexo-Regular'
f.save('/root/.fonts/ManropeNexo.ttf')
P
cp -n cloud-x/fonts/Inter-Regular.otf ~/.fonts/ 2>/dev/null; fc-cache -f"
need "PySceneDetect + OpenCV" 'python3 -c "import scenedetect, cv2"' 'pip install -q scenedetect opencv-python-headless'
need "dependencias de OpenMontage (registro)" 'python3 -c "import websockets, yaml, pydantic"' 'pip install -q -r requirements.txt'
need "node_modules de Cloud X (three, gsap, playwright)" 'test -d cloud-x/node_modules/three' '(cd cloud-x && npm ci --no-audit --no-fund)'
need "node_modules de Remotion" 'test -d remotion-composer/node_modules/remotion' '(cd remotion-composer && npm ci --no-audit --no-fund)'
need "integraciones fijadas (cloud-x/ext/vendor)" 'test -d cloud-x/ext/vendor/idea-to-3d' 'bash cloud-x/ext/fetch.sh'
say "HyperFrames se resuelve por npx (pin 0.10.4) al primer uso; no requiere instalación previa."
if [ ${#MISS[@]} -eq 0 ]; then say "entorno completo."; elif [ $CHECK = 1 ]; then say "faltan ${#MISS[@]}: ejecuta sin --check para instalarlos."; fi
[ $CHECK = 1 ] || { say "verificando…"; bash cloud-x/nexo_doctor.sh 2>&1 | tail -n 12; }
exit 0
