#!/usr/bin/env bash
# Verificación rápida (≈2–3 min, CPU) de todas las integraciones de Cloud X en una sesión nueva. No renderiza ninguna escena de producción.
# uso: bash cloud-x/smoke.sh        Resultado: línea PASS/FAIL por integración.
cd "$(dirname "$0")"; mkdir -p out work; ok=0; bad=0
t() { local n="$1"; shift; if "$@" >/tmp/cx_smoke.log 2>&1; then echo "PASS  $n"; ok=$((ok+1)); else echo "FAIL  $n  (ver /tmp/cx_smoke.log)"; tail -n 3 /tmp/cx_smoke.log | cut -c1-160; bad=$((bad+1)); fi; }
t "ext/fetch.sh (repos fijados)"            bash ext/fetch.sh
t "motion-pack · selector de sonidos CC0"  python3 audio/mp_sfx.py export snd.hw.click_latch out/smoke_latch.wav
t "motion-pack · mp lint (CPU)"             bash -c 'ffmpeg -v error -y -f lavfi -i color=c=0x203040:s=540x960:d=2:r=30 -f lavfi -i sine=f=440:d=2 -shortest -pix_fmt yuv420p out/smoke_in.mp4 && bash qa/mp_lint.sh out/smoke_in.mp4 proof-clip | grep -q score'
t "idea-to-3d · escena vertical (WebGL sw)" bash -c 'rm -rf work/smoke_i3d && node ext/vendor/idea-to-3d/skills/idea-to-3d/scripts/scaffold.mjs work/smoke_i3d --scene ext/vendor/idea-to-3d/examples/b-robot-mishap/scene.js && node render.mjs work/smoke_i3d --driver i3d --duration 19 --fps 30 --size 540x960 --test 5 --workers 1'
t "cinematic-3d-video · render software"    bash -c 'V=ext/vendor/cinematic-3d-video; node $V/scripts/render.mjs $PWD/$V/examples/title-reveal/index.html --root $PWD/$V --gl software --size 540x960 --stills 3 --out out/smoke_c3v'
t "what-if-video-kit · escena + fotograma"  bash -c 'rm -rf work/smoke_whatif && bash whatif/scaffold.sh smoke_whatif Prueba && cd work/smoke_whatif && node tools/shoot.mjs 2 --w=540 --h=960'
t "hyperframes · superposición con alfa"    bash -c 'bash hf/render_overlay.sh lower-third out/smoke_lt.webm && ffprobe -v error -show_entries stream_tags=alpha_mode -of csv=p=0 out/smoke_lt.webm | grep -q 1'
t "polyhaven · lista CC0"                   bash -c 'python3 ext/polyhaven.py list --type hdris --q factory --n 2 | grep -q factory'
t "khronos glTF · descarga selectiva + licencia" bash -c 'bash ext/fetch_gltf.sh Fox && python3 tools/glb_info.py ext/vendor/gltf/Models/Fox/glTF-Binary/Fox.glb | grep -q "animaciones 3"; ! bash ext/fetch_gltf.sh DamagedHelmet'
echo "== $ok PASS · $bad FAIL"; [ $bad -eq 0 ]
