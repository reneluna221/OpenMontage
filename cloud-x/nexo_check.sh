#!/usr/bin/env bash
# Verificación ligera de la metodología Archivo Nexo (≈20 s, sin renders de producción): skills detectables, enlaces, y capacidades compartidas por ambos perfiles.
# uso: bash cloud-x/nexo_check.sh [--smoke]   (--smoke añade cloud-x/smoke.sh, ≈40 s)
cd "$(dirname "$0")/.."; ok=0; bad=0; na=0
t() { local n="$1"; shift; if "$@" >/tmp/nexo_check.log 2>&1; then echo "PASS  $n"; ok=$((ok+1)); else echo "FAIL  $n"; tail -n 4 /tmp/nexo_check.log | cut -c1-170; bad=$((bad+1)); fi; }
# na: capacidad opcional NO DISPONIBLE (no es PASS ni FAIL; se declara, nunca se oculta). Requiere repos externos fijados (cloud-x/ext/fetch.sh).
n() { local nm="$1"; shift; if "$@" >/tmp/nexo_check.log 2>&1; then echo "PASS  $nm"; ok=$((ok+1)); else echo "N/D   $nm  (no disponible: $(tail -n 1 /tmp/nexo_check.log | cut -c1-120))"; na=$((na+1)); fi; }
CMDS="nexo-short nexo-documental nexo-reference nexo-review nexo-refine nexo-thumbnail nexo-publish nexo-cinema nexo-science nexo-real nexo-motion nexo-remaster nexo-qa nexo-doctor nexo-render nexo-sync nexo-flow nexo-assets"
t "18 skills: frontmatter name=carpeta, description y argument-hint" python3 - <<P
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
t "capacidades compartidas (render, HyperFrames, Poly Haven, glTF, lock)" bash -c 'test -f cloud-x/render.mjs && test -x cloud-x/hf/render_overlay.sh && python3 cloud-x/ext/polyhaven.py 2>&1 | grep -q polyhaven && grep -q idea-to-3d cloud-x/ext/external.lock && ! bash cloud-x/ext/fetch_gltf.sh DamagedHelmet'
n "biblioteca de sonido CC0 (mp_sfx.py; requiere el repositorio externo motion-pack: bash cloud-x/ext/fetch.sh)" bash -c 'python3 cloud-x/audio/mp_sfx.py list --q latch | grep -q click_latch'
[ "$1" = "--smoke" ] && t "smoke.sh (9 integraciones)" bash cloud-x/smoke.sh
t "Studio 2.0: selector por beat (4 beats de la demo → real/real/manim/hyperframes)" bash -c 'python3 cloud-x/tools/nexo_select.py cloud-x/studio2/demo_beats.json --main-engine hyperframes | python3 -c "import json,sys;print([b[chr(116)+chr(111)+chr(111)+chr(108)] for b in json.load(sys.stdin)[chr(98)+chr(101)+chr(97)+chr(116)+chr(115)]])" | grep -q "real.*real.*manim.*hyperframes"'
t "narración: nexo_narration detecta 3 bloques de habla y no modifica el audio" bash -c 'ffmpeg -v error -y -f lavfi -i "sine=f=220:d=1.6" -f lavfi -i "anullsrc=r=44100:cl=mono:d=0.7" -f lavfi -i "sine=f=260:d=2.3" -f lavfi -i "anullsrc=r=44100:cl=mono:d=0.9" -f lavfi -i "sine=f=300:d=1.4" -filter_complex "[0][1][2][3][4]concat=n=5:v=0:a=1" /tmp/nx_narr.mp3 && h1=$(sha256sum /tmp/nx_narr.mp3) && python3 cloud-x/tools/nexo_narration.py /tmp/nx_narr.mp3 --out /tmp/nx_narr.json | grep -q "3 bloques de habla" && [ "$h1" = "$(sha256sum /tmp/nx_narr.mp3)" ]'
t "Flow: pack y registro (clip sin derechos queda PENDIENTE)" bash -c 'echo "[{\"id\":\"r1\",\"text\":\"x\",\"kind\":\"recreation\",\"action\":\"a\"}]" > /tmp/nx_fb.json && python3 cloud-x/tools/nexo_flow.py pack /tmp/nx_fb.json --out /tmp/nx_pack.md | grep -q "1 planos" && ffmpeg -v error -y -f lavfi -i testsrc2=s=1920x1080:d=2:r=24 -pix_fmt yuv420p /tmp/nx_fl.mp4 && rm -f /tmp/nx_reg.json && python3 cloud-x/tools/nexo_flow.py import /tmp/nx_fl.mp4 --shot r1 --prompt p --registry /tmp/nx_reg.json | grep -q PENDIENTE'
t "Studio 3.0: contrato íntegro, cláusula «estándar predeterminado» en CLAUDE/CODEX/AGENTS/AGENT_GUIDE y studio3.md citado por los 18 comandos" bash -c 'test -s skills/nexo/contrato-studio3.md && for n in "## 1. INFRAESTRUCTURA" "## 6. GOOGLE FLOW" "## 9. MINIATURAS Y CTR" "## 12. ENTREGA"; do grep -q "$n" skills/nexo/contrato-studio3.md || exit 1; done; for f in CLAUDE.md CODEX.md AGENTS.md AGENT_GUIDE.md; do grep -q "studio3.md" $f && grep -q "ESTÁNDAR PREDETERMINADO Y OBLIGATORIO" $f && grep -q "lenguaje natural" $f || { echo "falta cláusula predeterminada en $f"; exit 1; }; done; for c in '"$CMDS"'; do grep -q "skills/nexo/studio3.md" .claude/skills/$c/SKILL.md || { echo falta en $c; exit 1; }; done'
t "Studio 3.0: nexo_learn.py (24h/48h/7d/28d; avg_pct_viewed >100 admitido; subs_net negativo admitido; rechaza sin fuente, sin formato, % fuera de rango; resumen separa formato y ventana)" bash -c 'set -e; r=$(mktemp -d); mkdir -p $r/cloud-x/tools $r/skills/nexo; cp cloud-x/tools/nexo_learn.py $r/cloud-x/tools/; cp -r skills/nexo/learning $r/skills/nexo/; L="python3 $r/cloud-x/tools/nexo_learn.py"; $L validate >/dev/null; $L add-metric --video-id a --format short --window 24h --video-duration-s 40 --avg-pct-viewed 120 --subs-net -2 --source test >/dev/null; $L add-metric --video-id b --format documental --window 24h --video-duration-s 900 --ctr-pct 5 --source test >/dev/null; $L add-metric --video-id c --format short --window 24h --ctr-pct 101 --source test >/dev/null && exit 1; $L add-metric --video-id c --format short --window 24h --views -1 --source test >/dev/null && exit 1; $L add-metric --video-id c --format short --window 12h --source test >/dev/null && exit 1; $L add-metric --video-id c --window 24h --source test >/dev/null && exit 1; $L add-metric --video-id c --format short --window 24h >/dev/null && exit 1; $L validate >/dev/null; $L summary | grep -q "short · 24h" && $L summary | grep -q "documental · 24h"; rm -rf $r'
t "Studio 3.0: nexo_frames.py (limpio=OK; flash, franja localizada, duplicados y hueco de PTS=ALERTA; archivo ilegible=ERROR; clip muy corto=NO COMPROBADO)" bash -c 'set -e; d=$(mktemp -d); F="python3 cloud-x/qa/nexo_frames.py"; mk() { ffmpeg -v error -y -f lavfi -i testsrc2=s=320x180:d=3:r=30 "$@" -pix_fmt yuv420p; }; mk $d/ok.mp4; $F $d/ok.mp4 | grep -q "^OK"; mk -vf "geq=lum=if(eq(N\\,45)\\,255\\,lum(X\\,Y)):cb=128:cr=128" $d/fl.mp4; $F $d/fl.mp4 >/dev/null && exit 1; $F $d/fl.mp4 | grep -q "parpadeo global"; mk -vf "geq=lum=if(eq(N\\,45)*between(Y\\,50\\,80)\\,lum(X+100\\,Y)\\,lum(X\\,Y)):cb=cb(X\\,Y):cr=cr(X\\,Y)" $d/st.mp4; $F $d/st.mp4 | grep -q "fragmentaci"; mk -vf "loop=loop=3:size=1:start=30,trim=end_frame=90,setpts=N/30/TB" $d/du.mp4; $F $d/du.mp4 | grep -q "duplicado"; mk -vf "select=not(between(n\\,30\\,34))" -fps_mode passthrough $d/gp.mp4; $F $d/gp.mp4 | grep -q "PTS irregular"; echo x > $d/bad.mp4; $F $d/bad.mp4 >/dev/null && exit 1; $F $d/bad.mp4 | grep -q "^ERROR"; ffmpeg -v error -y -f lavfi -i testsrc2=s=320x180:d=0.07:r=30 -pix_fmt yuv420p $d/sh.mp4; $F $d/sh.mp4 | grep -q "^NO COMPROBADO"; rm -rf $d'
t "Studio 3.0 compuerta: preflight pasa y lint creativo detecta fotos consecutivas, sustitución no autorizada y NO aprueba" bash -c 'python3 cloud-x/tools/nexo_preflight.py >/dev/null && d=$(mktemp -d) && python3 - "$d" <<PY
import json,sys
sh=[dict(id="a%d"%i,t0=i*3.0,t1=i*3.0+3,chapter="c",type="photo",motion="zoom_pan",asset="x%d"%i,engine_planned="manim",engine_used="ffmpeg") for i in range(4)]
json.dump({"profile":"documentary","beats":[],"shots":sh},open(sys.argv[1]+"/e.json","w"))
PY
o=$(python3 cloud-x/qa/nexo_creative_lint.py $d/e.json); rc=$?; [ $rc = 1 ] && echo "$o" | grep -q "FOTOS CONSECUTIVAS" && echo "$o" | grep -q "SUSTITUCI" && echo "$o" | grep -q "PENDIENTE" && ! echo "$o" | grep -qi "aprobado."' 
t "Studio 3.0 compuerta efectiva: bloquea beats vacíos, motor no verificable y exención del agente; solo exime con autorización del usuario y alcance; QC marca NO APROBADO sin revisión; CLAUDE/CODEX/AGENTS/AGENT_GUIDE y 18 comandos citan creative-gate.md" bash -c 'R=$PWD; for f in CLAUDE.md CODEX.md AGENTS.md AGENT_GUIDE.md; do grep -q creative-gate.md $f || exit 1; done; for f in .claude/skills/nexo-*/SKILL.md; do grep -q creative-gate.md $f || exit 1; done; d=$(mktemp -d); cd $d; ffmpeg -v error -y -f lavfi -i testsrc=s=320x180:d=3:r=10 p.mp4 && ffmpeg -v error -y -f lavfi -i sine=f=300:d=3 n.wav || exit 1
A="python3 $R/cloud-x/tools/nexo_assemble.py"
mk(){ python3 - "$1" "$2" <<PY
import json,sys
b=[] if sys.argv[1]=="nobeats" else [{"id":"b1","kind":"abstract","engine_planned":"ffmpeg"}]
c={"src":"p.mp4","start":0,"beat":"b1","chapter":"c","type":"photo","motion":"zoom_pan","engine_planned":"ffmpeg"}
if sys.argv[2]=="used": c["engine_used"]="ffmpeg"
json.dump({"profile":"documentary","narration":"n.wav","output":"o.mp4","beats":b,"clips":[c]},open("e.json","w"))
PY
}
mk nobeats used; ! $A e.json >/dev/null 2>&1 || exit 2
mk beats none; echo "{\"autorizado_por\":\"usuario\",\"mensaje_literal\":\"Autorizo esta excepción puntual para la prueba\",\"fecha\":\"2026-12-08\",\"alcance\":[\"FOTO\",\"ZOOM\",\"SIN TRANSFORMACI\",\"MOTOR NO\"],\"motivo\":\"prueba\"}" > w.json; ! $A e.json --waive-auth w.json >/dev/null 2>&1 || exit 3
mk beats used; ! $A e.json >/dev/null 2>&1 || exit 4
echo "{\"autorizado_por\":\"agente\",\"mensaje_literal\":\"me autorizo a mi mismo la excepcion\",\"fecha\":\"x\",\"alcance\":[\"FOTO\"],\"motivo\":\"m\"}" > a.json; ! $A e.json --waive-auth a.json >/dev/null 2>&1 || exit 5
echo "{\"autorizado_por\":\"usuario\",\"mensaje_literal\":\"Autorizo esta excepción puntual para la prueba\",\"fecha\":\"2026-12-08\",\"alcance\":[\"FOTO\",\"ZOOM\",\"SIN TRANSFORMACI\"],\"motivo\":\"prueba\"}" > w.json; $A e.json --waive-auth w.json >/dev/null 2>&1 || exit 6
grep -q "NO APROBADO" o.mp4.json && grep -q "usuario" o.mp4.json || exit 7
python3 $R/cloud-x/qa/nexo_qc.py o.mp4 documentary 2>&1 | grep -q "NO APROBADO"'
t "Privacidad del repositorio público: sin productions/ ni projects/ versionados; términos privados (lista local NEXO_PRIVATE_TERMS, fuera del repositorio) ausentes" bash -c '! git ls-files | grep -qE "^(productions|projects)/" && { [ -z "$NEXO_PRIVATE_TERMS" ] || [ ! -s "$NEXO_PRIVATE_TERMS" ] || ! git grep -qiFf "$NEXO_PRIVATE_TERMS" -- . ":!cloud-x/nexo_check.sh"; }'
t "nexo_snapshot rechaza una salida dentro del repositorio" bash -c '! python3 cloud-x/tools/nexo_snapshot.py cloud-x/hf --out ./_snap_x >/dev/null 2>&1; rm -rf ./_snap_x'
[ "$1" = "--doctor" ] && t "nexo_doctor: sin herramientas BLOQUEADAS" bash cloud-x/nexo_doctor.sh
echo "== $ok PASS · $bad FAIL · $na NO DISPONIBLE (opcional, declarado arriba)"; echo "Nota: la lista de comandos de Claude Code se carga al iniciar una sesión; aquí se verifica la estructura (frontmatter y rutas)."; [ $bad -eq 0 ]
