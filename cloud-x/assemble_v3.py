#!/usr/bin/env python3
"""Ensamblado V3 (cinematic edition) · El lago mortal debajo del océano.
Reutiliza V1 (segmentos aprobados) + fotogramas V2 (escenas modificadas) + metraje autorizado (NOAA PD, Ifremer CC BY 4.0), con rótulos de identificación,
gradación global (halación suave, grano) y audio V2 a −14 LUFS. Uso: python3 cloud-x/assemble_v2.py [--clips-only]  (V3: reutiliza V2/V1; nuevos: gancho, barco, muertos, vents)"""
import subprocess, json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
P = f"{ROOT}/projects/jacuzzi-desesperacion"; CX = f"{ROOT}/cloud-x"; FT = f"{P}/assets/footage"; V2 = f"{P}/v3"
os.makedirs(V2, exist_ok=True)
def run(cmd): subprocess.run(cmd, check=True)
# ---- rótulos PNG con Manrope/Inter (Chromium) ----
LABELS = {"crab_a": ("Cangrejo rey", "Imagen ilustrativa de otro sitio · NOAA Okeanos Explorer (dominio público)"),
          "crab_b": ("", "Imagen ilustrativa · NOAA Okeanos Explorer (dominio público)"),
          "vent": ("Otro ambiente extremo", "Imagen ilustrativa: fuente hidrotermal del Atlántico, no un lago de salmuera · Ifremer (CC BY 4.0)"),
          "mus": ("Mejillones", "Imagen ilustrativa de otro sitio: fuentes hidrotermales del Atlántico · Ifremer (CC BY 4.0)")}
js = f"""import {{createRequire}} from "node:module"; const req=createRequire("{CX}/package.json"); const {{chromium}}=req("playwright"); import fs from "node:fs";
const C="{CX}/fonts", b64=(f)=>fs.readFileSync(f).toString("base64"); const L={json.dumps(LABELS)};
const css=`@font-face{{font-family:M;font-weight:700;src:url(data:font/woff2;base64,${{b64(C+"/manrope-latin-700-normal.woff2")}})}}@font-face{{font-family:I;src:url(data:font/otf;base64,${{b64(C+"/Inter-Regular.otf")}})}}
body{{margin:0;width:1080px;height:1920px;background:transparent}}h1{{position:absolute;left:70px;top:300px;margin:0;font:700 54px/1.05 M;letter-spacing:3px;text-transform:uppercase;color:#EAF3F2;text-shadow:0 2px 26px rgba(0,8,14,.8)}}
p{{position:absolute;left:70px;width:900px;margin:0;font:400 26px/1.25 I;color:#d4e6e4;text-shadow:0 1px 14px rgba(0,8,14,.95)}}`;
const br=await chromium.launch(); const pg=await br.newPage({{viewport:{{width:1080,height:1920}}}});
for (const [k,[h,s]] of Object.entries(L)) {{ await pg.setContent(`<style>${{css}}</style>${{h?`<h1>${{h}}</h1>`:""}}<p style="top:${{h?380:310}}px">${{s}}</p>`); await pg.waitForTimeout(300); await pg.screenshot({{path:"{V2}/lab_"+k+".png",omitBackground:true}}); }}
await br.close();"""
open("/tmp/mk_labels.mjs", "w").write(js); run(["node", "/tmp/mk_labels.mjs"])
# ---- clips de metraje autorizado (vertical nativo 1080×1920, 30 fps, gradación de integración) ----
GR = "eq=contrast=1.05:saturation=0.95:gamma=1.02,vignette=PI/5"
def clip(name, src, ss, n, crop, label, lab_delay=0.25):
    cw, ch, x0a, x0b = crop; dur = n / 30
    x = f"{x0a}+({x0b}-{x0a})*t/{dur:.3f}"
    out = f"{V2}/clip_{name}.mp4"
    fc = (f"[0:v]fps=30,crop={cw}:{ch}:'{x}':0,scale=1080:1920:flags=lanczos,setsar=1,{GR},unsharp=5:5:0.6,fade=t=in:st=0:d=0.14:color=0x020a10[v];[1:v]format=rgba,fade=t=in:st=0.1:d=0.5:alpha=1,fade=t=out:st={dur-0.45:.3f}:d=0.45:alpha=1[l];[v][l]overlay=0:0:format=auto[o]")
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(dur + 0.5), "-i", src, "-loop", "1", "-framerate", "30", "-i", f"{V2}/lab_{label}.png", "-filter_complex", fc, "-map", "[o]", "-frames:v", str(n), "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", out])
    return out
kc = f"{FT}/king_crab/king_crab.webm"; mo = f"{FT}/ifremer/modioles.webm"
c1 = clip("kc1", kc, 7.0, 85, (405, 720, 250, 280), "crab_a"); c2 = clip("kc2", kc, 16.6, 46, (405, 720, 440, 440), "crab_b")
cv1 = clip("vA", mo, 305.6, 66, (608, 1080, 330, 330), "vent"); cv2 = clip("vB", mo, 320.6, 66, (608, 1080, 660, 660), "vent", 0.0)
c3 = clip("if1", mo, 726.0, 72, (608, 1080, 920, 980), "mus"); c4 = clip("if2", mo, 749.2, 95, (608, 1080, 696, 740), "mus", 0.0)
if "--clips-only" in sys.argv: sys.exit(0)
# ---- línea de tiempo por fotogramas: (tipo, a, b, fuente) ----
TOTAL = 3649
J2 = f"{CX}/frames/jacuzzi2"; J3 = f"{CX}/frames/jacuzzi3"; J1 = f"{CX}/frames/jacuzzi"; RAW = f"{CX}/out/jz_raw.mp4"
T = [("seq", 0, 199, J3), ("seq", 200, 641, J2), ("seq", 642, 942, J3), ("seq", 943, 1151, J2), ("raw", 1152, 1288, RAW), ("seq", 1289, 1712, J2),
     ("seq", 1713, 1859, J1), ("seq", 1860, 2092, J2), ("clip", 2093, 2177, c1), ("raw", 2178, 2293, RAW), ("clip", 2294, 2339, c2), ("seq", 2340, 2410, J2),
     ("seq", 2411, 2699, J3), ("clip", 2700, 2771, c3), ("clip", 2772, 2866, c4), ("raw", 2867, 3064, RAW), ("seq", 3065, 3257, J3),
     ("seq", 3258, 3269, J3), ("clip", 3270, 3335, cv1), ("clip", 3336, 3401, cv2), ("seq", 3402, 3648, J3)]
assert sum(b - a + 1 for _, a, b, _ in T) == TOTAL and all(T[i][2] + 1 == T[i + 1][1] for i in range(len(T) - 1))
ins = []; fc = []; labels = []
for i, (kind, a, b, src) in enumerate(T):
    n = b - a + 1; idx = len(ins) // 2 if False else None
for i, (kind, a, b, src) in enumerate(T):
    n = b - a + 1; k = sum(1 for _ in labels)
    if kind == "seq": ins += ["-framerate", "30", "-start_number", str(a), "-i", f"{src}/%05d.jpg"]; fc.append(f"[{len(labels)}:v]trim=end_frame={n},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[s{len(labels)}]")
    elif kind == "raw": ins += ["-i", src]; fc.append(f"[{len(labels)}:v]trim=start_frame={a}:end_frame={b + 1},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[s{len(labels)}]")
    else: ins += ["-i", src]; fc.append(f"[{len(labels)}:v]trim=end_frame={n},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[s{len(labels)}]")
    labels.append(f"[s{len(labels)}]")
ai = len(labels)
LOOK = "split[a][b];[b]gblur=sigma=16[bl];[a][bl]blend=all_mode=screen:all_opacity=0.13,eq=contrast=1.10:saturation=1.10:gamma=0.97,unsharp=5:5:0.5,noise=alls=3:allf=t"
fc.append("".join(labels) + f"concat=n={len(labels)}:v=1:a=0,{LOOK}[v]")
wav = f"{P}/audio/v3_mezcla_cruda.wav"
meas = subprocess.run(["ffmpeg", "-hide_banner", "-i", wav, "-af", "highpass=f=30,loudnorm=I=-14:TP=-2:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
m = json.loads(meas[meas.rindex("{"):meas.rindex("}") + 1])
fc.append(f"[{ai}:a]highpass=f=30,loudnorm=I=-14:TP=-2:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true[a]")
out = f"{P}/renders/ARCHIVO_NEXO_JACUZZI_DESESPERACION_V3_FINAL.mp4"
run(["ffmpeg", "-v", "error", "-y"] + ins + ["-i", wav, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-maxrate", "10M", "-bufsize", "20M", "-pix_fmt", "yuv420p", "-r", "30",
     "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", out]); print("OK", out)
