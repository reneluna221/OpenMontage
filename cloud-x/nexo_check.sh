#!/usr/bin/env bash
# Verificación ligera de la metodología Archivo Nexo (≈20 s, sin renders de producción): skills detectables, enlaces, y capacidades compartidas por ambos perfiles.
# uso: bash cloud-x/nexo_check.sh [--smoke]   (--smoke añade cloud-x/smoke.sh, ≈40 s)
cd "$(dirname "$0")/.."; ok=0; bad=0
t() { local n="$1"; shift; if "$@" >/tmp/nexo_check.log 2>&1; then echo "PASS  $n"; ok=$((ok+1)); else echo "FAIL  $n"; tail -n 4 /tmp/nexo_check.log | cut -c1-170; bad=$((bad+1)); fi; }
CMDS="nexo-short nexo-documental nexo-reference nexo-review nexo-refine nexo-thumbnail nexo-publish nexo-cinema nexo-science nexo-real nexo-motion nexo-remaster nexo-qa nexo-doctor nexo-render nexo-sync nexo-flow nexo-assets nexo-retention"
t "19 skills: frontmatter name=carpeta, description y argument-hint" python3 - <<P
import re,sys
for c in "$CMDS".split():
    t=open(f".claude/skills/{c}/SKILL.md",encoding="utf-8").read(); m=re.match(r"---\n(.*?)\n---\n",t,re.S); assert m,c+": sin frontmatter"; fm=m.group(1)
    assert re.search(rf"^name: {c}$",fm,re.M),c+": name distinto de la carpeta"; assert re.search(r"^description: .{40,}",fm,re.M),c+": description corta"; assert "argument-hint:" in fm,c+": sin argument-hint"
P
t "rutas citadas por las skills existen" python3 - <<P
import re,os,glob
miss=set()
for f in glob.glob(".claude/skills/nexo-*/SKILL.md")+glob.glob("skills/nexo/*.md"):
    for p in re.findall(r"(?:skills/|cloud-x/|pipeline_defs/|docs/)[A-Za-z0-9_./\-]+\.(?:md|py|mjs|sh|yaml|json)",open(f,encoding="utf-8").read()):
        if "<" in p or "*" in p or p.startswith("cloud-x/out/"): continue
        if not os.path.exists(p): miss.add((f,p))
assert not miss, sorted(miss)[:6]
P
t "CLAUDE.md, CODEX.md y AGENTS.md apuntan a skills/nexo/README.md" bash -c 'grep -q "skills/nexo/README.md" CLAUDE.md && grep -q "skills/nexo/README.md" CODEX.md && grep -q "skills/nexo/README.md" AGENTS.md'
t "recepción de recursos de Flow (nexo_assets.py doctor: caché, formato, aprobación, manifest válido)" python3 -I cloud-x/tools/nexo_assets.py doctor
t "perfil SHORT: QC acepta 1080x1920 y rechaza 1920x1080" bash -c 'ffmpeg -v error -y -f lavfi -i color=c=0x304050:s=1080x1920:d=2:r=30 -f lavfi -i sine=f=440:d=2 -shortest -c:v libx264 -pix_fmt yuv420p -c:a aac -movflags +faststart /tmp/nx_short.mp4 && python3 cloud-x/qa/nexo_qc.py /tmp/nx_short.mp4 short | grep -q "MEDIDO  formato" && ! python3 cloud-x/qa/nexo_qc.py /tmp/nx_short.mp4 documentary >/dev/null'
t "perfil DOCUMENTARY: QC acepta 1920x1080" bash -c 'ffmpeg -v error -y -f lavfi -i color=c=0x304050:s=1920x1080:d=2:r=30 -f lavfi -i sine=f=440:d=2 -shortest -c:v libx264 -pix_fmt yuv420p -c:a aac -movflags +faststart /tmp/nx_doc.mp4 && python3 cloud-x/qa/nexo_qc.py /tmp/nx_doc.mp4 documentary | grep -q "MEDIDO  formato"'
t "capacidades compartidas (render, HyperFrames, sonido, Poly Haven, glTF, lock)" bash -c 'test -f cloud-x/render.mjs && test -x cloud-x/hf/render_overlay.sh && python3 cloud-x/audio/mp_sfx.py list --q latch | grep -q click_latch && python3 cloud-x/ext/polyhaven.py 2>&1 | grep -q polyhaven && grep -q idea-to-3d cloud-x/ext/external.lock && ! bash cloud-x/ext/fetch_gltf.sh DamagedHelmet'
t "Neuroretention: plan de demo sin errores y plantilla vacía rechazada" bash -c 'python3 cloud-x/tools/nexo_retention.py cloud-x/studio2/demo_retention.json | grep -q "0 errores" && python3 cloud-x/tools/nexo_retention.py --template short > /tmp/nx_ret.json && ! python3 cloud-x/tools/nexo_retention.py /tmp/nx_ret.json >/dev/null'
[ "$1" = "--smoke" ] && t "smoke.sh (9 integraciones)" bash cloud-x/smoke.sh
t "Studio 2.0: selector por beat (4 beats de la demo → real/real/manim/hyperframes)" bash -c 'python3 cloud-x/tools/nexo_select.py cloud-x/studio2/demo_beats.json --main-engine hyperframes | python3 -c "import json,sys;print([b[chr(116)+chr(111)+chr(111)+chr(108)] for b in json.load(sys.stdin)[chr(98)+chr(101)+chr(97)+chr(116)+chr(115)]])" | grep -q "real.*real.*manim.*hyperframes"'
t "narración: nexo_narration detecta 3 bloques de habla y no modifica el audio" bash -c 'ffmpeg -v error -y -f lavfi -i "sine=f=220:d=1.6" -f lavfi -i "anullsrc=r=44100:cl=mono:d=0.7" -f lavfi -i "sine=f=260:d=2.3" -f lavfi -i "anullsrc=r=44100:cl=mono:d=0.9" -f lavfi -i "sine=f=300:d=1.4" -filter_complex "[0][1][2][3][4]concat=n=5:v=0:a=1" /tmp/nx_narr.mp3 && h1=$(sha256sum /tmp/nx_narr.mp3) && python3 cloud-x/tools/nexo_narration.py /tmp/nx_narr.mp3 --out /tmp/nx_narr.json | grep -q "3 bloques de habla" && [ "$h1" = "$(sha256sum /tmp/nx_narr.mp3)" ]'
t "Flow: pack y registro (clip sin derechos queda PENDIENTE)" bash -c 'echo "[{\"id\":\"r1\",\"text\":\"x\",\"kind\":\"recreation\",\"action\":\"a\"}]" > /tmp/nx_fb.json && python3 cloud-x/tools/nexo_flow.py pack /tmp/nx_fb.json --out /tmp/nx_pack.md | grep -q "1 planos" && ffmpeg -v error -y -f lavfi -i testsrc2=s=1920x1080:d=2:r=24 -pix_fmt yuv420p /tmp/nx_fl.mp4 && rm -f /tmp/nx_reg.json && python3 cloud-x/tools/nexo_flow.py import /tmp/nx_fl.mp4 --shot r1 --prompt p --registry /tmp/nx_reg.json | grep -q PENDIENTE'
[ "$1" = "--doctor" ] && t "nexo_doctor: sin herramientas BLOQUEADAS" bash cloud-x/nexo_doctor.sh
echo "== $ok PASS · $bad FAIL"; echo "Nota: la lista de comandos de Claude Code se carga al iniciar una sesión; aquí se verifica la estructura (frontmatter y rutas)."; [ $bad -eq 0 ]
