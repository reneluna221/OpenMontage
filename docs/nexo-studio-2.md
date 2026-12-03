# Archivo Nexo Studio 2.0 · mejora de producción en la nube

Estado: **verificado el 2026-12-03 en el contenedor cloud (4 núcleos, 15 GB RAM, 58 GB de disco, sin GPU).** Coste incremental: $0 MXN (solo pip/npm/apt gratuitos; sin APIs, créditos ni suscripciones; sin generación de voz). Demostración: [`nexo-studio-2/NEXO_STUDIO2_DEMO_1920x1080.mp4`](nexo-studio-2/NEXO_STUDIO2_DEMO_1920x1080.mp4).

## Uso mínimo
```bash
bash cloud-x/nexo_doctor.sh                  # qué funciona de verdad (7 s)
/nexo-short <MP3> <tema>   ·   /nexo-documental <MP3(s)> <tema>      # invocan solos doctor → selector → herramientas → QA
```
Especializadas (también las llaman los principales): `/nexo-cinema` (composición HyperFrames/GSAP) · `/nexo-science` (Manim) · `/nexo-real` (material auténtico + PySceneDetect) · `/nexo-motion` (rótulos, mapas, cifras) · `/nexo-remaster` (mejorar sin regenerar; extiende `/nexo-refine`) · `/nexo-qa` (extiende `/nexo-review`) · `/nexo-doctor` · `/nexo-render`. Siguen vigentes `/nexo-reference`, `/nexo-refine`, `/nexo-review`, `/nexo-thumbnail`, `/nexo-publish`. Reglas compartidas en un único archivo: [`skills/nexo/studio2.md`](../skills/nexo/studio2.md). La lista de comandos de Claude Code se carga al iniciar sesión.

## Qué se añadió
| Pieza | Archivo | Función |
|---|---|---|
| Diagnóstico real | `cloud-x/nexo_doctor.sh [--json]` | Ejecuta cada herramienta (no basta con que exista la skill); salida legible o JSON |
| Selector por beat | `cloud-x/tools/nexo_select.py` + `skills/nexo/studio2.md` | Por beat: tipo, herramienta, alternativas, coste real, viabilidad cloud, banderas (recreación, material sin confirmar, intermedio vs motor principal). **Propone; no cambia el motor aprobado** |
| Análisis de escenas | `cloud-x/qa/nexo_scenes.py` | PySceneDetect (cae a ffmpeg si falta); `scenes.json` con SHA-256, método y procedencia/licencia |
| Plantilla Manim Nexo | `cloud-x/studio2/manim/treinta_y_ocho.py` | Visualización de magnitud en identidad Nexo (CPU/Cairo) |
| Mecánica HyperFrames 16:9 con alfa | `cloud-x/studio2/hf/index.html` | Ejemplo de rótulos atelier (la apariencia es de *esa* pieza; no se reutiliza) |
| Ensamblado + sonido de referencia | `cloud-x/studio2/build_demo.sh`, `audio_demo.py` | Cadena completa; foley sincronizado con la animación |
| 10 comandos | `.claude/skills/nexo-*/SKILL.md` | Frontmatter válido, `$ARGUMENTS`; `nexo_check.sh` los valida |

## Diagnóstico de herramientas (medido, `nexo_doctor.sh`)
| Estado | Herramientas |
|---|---|
| **Operativo (probado ejecutándolo)** | FFmpeg/FFprobe 6.1.1 · Node 22.23 · Chromium headless · **HyperFrames 0.10.4** (lint + render WebM con alfa) · **GSAP 3.13** · **Three.js 0.170** · **WebGL2 por software (ANGLE/SwiftShader)** · **Remotion 4.0.484** (render real de un still en 6 s con el Chromium preinstalado) · **Manim CE 0.22.1** (Cairo/CPU) · **PySceneDetect 0.7.3 + OpenCV** · Playwright 1.63 (Node) · Pillow · registro OpenMontage (`ffmpeg/remotion/hyperframes = true`) |
| **No instalado (declarado)** | faster-whisper (modelo 150–500 MB; innecesario si el MP3 llega con SRT/alineación; se instala a demanda) · Sharp (Pillow/`image_cutout` cubren el caso) · Motion Canvas (sin capacidad diferenciada) |
| **No disponible en este entorno** | FLUX y Depth Anything (GPU o API de pago; sin proveedor gratuito verificado; además el 2.5D está prohibido por el estándar) |
| **Playwright MCP** | Servidor MCP presente en la sesión, pero **no se usó ni se probó**; el Playwright de Node (usado por Cloud X y HyperFrames) sí funciona. |

Entorno: la instalación de Manim necesitó `apt-get install libcairo2-dev libpango1.0-dev pkg-config` y un venv de `uv` (`/root/.venvs/nexo-manim`): el `pip` del sistema falla con Python 3.13 por el setuptools parcheado de Debian. Los paquetes apt y el venv **no persisten** entre contenedores: `/nexo-doctor` contiene la receta. Manrope (variable) se instancia a peso 700 con fontTools y se instala en `~/.fonts` como «Manrope Nexo».

## Narración, montaje automático y Google Flow (segunda entrega)
**Narración = MP3 del usuario** (generado por él en ElevenLabs Creator). Sin API de voz, sin claves, sin consulta de cuota, sin créditos automáticos; `/nexo-doctor` no evalúa ElevenLabs. La voz se conserva: se lee, se analiza y se monta sin ecualizar ni procesar (solo ganancia común de masterización).

| Pieza | Archivo | Qué hace | Prueba real |
|---|---|---|---|
| `/nexo-sync` | `cloud-x/tools/nexo_narration.py` | Duración, SHA-256, loudness, pausas y frases con tiempos (SRT > guion alineado a pausas > faster-whisper opcional > reparto estimado marcado); asigna `start/end` a cada beat | Fixture de tonos con pausas conocidas: bloques exactos 0–1,6 / 2,3–4,6 / 5,5–6,95 s; SRT leído; caso con frases ≠ bloques marcado «estimado»; el audio no se modifica (hash idéntico) |
| Montaje automático | `cloud-x/tools/nexo_assemble.py` | EDL → MP4: planos que empiezan en cada frase, voz intacta, ducking de fondos, overlays con alfa, límites de fotograma | Cortes medidos con PySceneDetect en **2,30 y 5,50 s** = inicios de frase; 1920×1080, −13,8 LUFS |
| `/nexo-flow` | `cloud-x/tools/nexo_flow.py` | `pack`: paquete de prompts por beat; `import`: valida (orientación, resolución, cortes internos, audio descartado) y registra con hash/prompt/derechos; `status` | Clip de relleno: sin `--rights-confirmed` queda PENDIENTE y `nexo_assemble` lo rechaza; con confirmación entra y avisa «rotular recreación» |

**Google Flow (Veo)**: herramienta web que opera el usuario con sus créditos; Claude no la automatiza ni gasta créditos. Según la ayuda de Google, todas las salidas de Flow llevan una marca SynthID invisible, los créditos dependen del plan de Google AI y las generaciones habituales son clips de 4–8 s ([ayuda de Flow](https://support.google.com/flow/answer/16353333), [créditos](https://support.google.com/flow/answer/16526234)); precios y modelos cambian (verificar al usar). **No se verificó** el texto exacto de los términos de uso comercial: lo confirma el usuario para su plan y se registra en el clip. Los clips son recreaciones generativas: acento breve, rotuladas, nunca evidencia. **No se probó con clips reales de Flow** (no hay acceso desde la nube): la validación se probó con un clip de relleno.

## Pruebas realizadas (resultados reales)
| Prueba | Resultado |
|---|---|
| HyperFrames cinematográfico | 14 s, 1920×1080, WebM VP9 con alfa, **47 s** en CPU (3 trabajadores). `hyperframes lint`: 0 errores, 1 aviso informativo (densidad de pista). |
| Manim científico | «38 minutos» (08:07→08:45): 6,5 s, 1920×1080 30 fps, **≈6 s** de render. Se corrigieron en revisión visual: texto fuera de cuadro, etiqueta «08:45» cortada, texto apelmazado. |
| PySceneDetect | Sobre la demo (corte conocido): **3 planos exactos 0–4,33 / 4,33–7,50 / 7,50–14,00**. Sobre el piloto Costco (59 s): 2 planos (animación continua; los cortes no aplican). |
| Integrada (14,0 s) | Metraje real DVIDS + imagen ilustrativa Pexels + Manim + rótulos HyperFrames + cama sonora. Ensamblado ≈19 s. |
| QC medido | 1920×1080 · 30 fps · H.264/AAC · faststart · **−13,8 LUFS** (objetivo −14 ±1) · pico −1,2 dBFS · 0 planos congelados. |
| Sincronía (medida en audio) | Inicio de vibración **7,498 s** vs corte de imagen 7,500 s; golpe grave **12,301 s** vs llegada a 08:45 en 12,300 s; silencio narrativo de −52,7 dB entre 7,30 y 7,50 s. |

**Limitaciones declaradas de la prueba.** (1) *Sin narración*: la prueba original es una cama sonora (no había MP3 del usuario aún), por eso es un demostrador técnico y no un corte documental; la narración de producción siempre será el MP3 que entregue el usuario. (2) El ensamblado de la demo se hizo con FFmpeg como arnés de prueba; **no corrió un pipeline de OpenMontage ni eligió runtime** (en producción el runtime lo aprueba el usuario y estas piezas entran como intermedios). (3) El audio no fue escuchado por una persona; se midió y se verificó su sincronía por análisis de señal. (4) El aviso «NEGRO 7,5–8,6 s» de `nexo_qc.py` es un falso positivo: es el fondo carbón mientras el dial se dibuja (verificado en fotogramas). (5) El texto «Oʻahu» muestra la ʻokina con el glifo de Manrope; revisar tipográficamente en producción. (6) Textos empalmados/márgenes: revisados a ojo en fotogramas, no con `validate_text`.

## Evaluación de repositorios externos
| Repositorio | Decisión | Fundamento (panel del repositorio; los archivos LICENSE no se leyeron) |
|---|---|---|
| **HyperFrames** (heygen-com) | **Integrado** (ya nativo en OpenMontage; CLI fijada 0.10.4, Apache-2.0) | Probado con render real |
| **Manim Community** | **Integrado** (MIT) | Probado con render real |
| **PySceneDetect** | **Integrado** (BSD-3) | Probado; envoltura `nexo_scenes.py` |
| **Motion Canvas** (MIT) | **No integrado** | Sin capacidad que HyperFrames/Manim/Remotion no cubran |
| **FireRed OpenStoryline** (Apache-2.0) | **Solo principios**; no instalado | Agente LangChain/MCP con claves de LLM y transiciones AIGC de pago. Aplicado: cortes sobre pulso/silencio, estilos reutilizables como skills |
| **Video-Use** (MIT) | **Solo principios**; no instalado | Su transcripción depende de un servicio de pago (no se instala); la narración de Nexo es el MP3 del usuario. Aplicado: transcripción primero, candidatos de corte en silencios, QA «renderizar y mirar el empalme» |

## Registro de dependencias y licencias
| Componente | Versión | Licencia | Instalación / ámbito |
|---|---|---|---|
| Manim CE | 0.22.1 | MIT | venv `uv` (no versionado) |
| ManimPango / pycairo | 0.7.1 / 1.29.2 | MIT / LGPL-2.1 o MPL-1.1 | dependencias de Manim; libcairo2/libpango del sistema |
| scenedetect | 0.7.3 | BSD-3-Clause | `pip` |
| opencv-python-headless | 5.1.0.95 | Apache-2.0 | `pip` |
| hyperframes (CLI) | 0.10.4 | Apache-2.0 | `npx` (pin) |
| gsap | 3.13.0 | «Standard no-charge» de GreenSock/Webflow (efectiva 30-abr-2025): **uso comercial permitido**, incluidos los plugins antes de pago; solo prohíbe usarlo en herramientas de animación visual sin código que compitan con Webflow. **Nexo produce videos, no ese tipo de herramienta → compatible.** Verificación parcial: ver «Verificación de licencias» | `cloud-x/package.json` |
| three | 0.170.0 | MIT | `cloud-x/package.json` |
| playwright | 1.63.0 | Apache-2.0 | `cloud-x/package.json` |
| remotion | 4.0.484 | Licencia de Remotion (texto oficial leído en su repositorio, © 2026): gratuita, incluso comercial, para **individuos, empresas con fines de lucro de hasta 3 empleados y organizaciones sin fines de lucro**; Company License de pago para organizaciones mayores | `remotion-composer/` |
| FFmpeg | 6.1.1 (build GPL) | GPL/LGPL | sistema |
| Manrope, Inter | — | OFL | `cloud-x/fonts/` |
| Medios de la prueba | — | ver [`cloud-x/studio2/PROCEDENCIA.md`](../cloud-x/studio2/PROCEDENCIA.md) | no versionados salvo el MP4 final |

### Verificación de licencias (2026-12-03)
- **Remotion — verificado en el texto oficial** (`LICENSE.md` del repositorio de Remotion; las páginas remotion.dev/remotion.pro no resuelven desde el entorno). Nexo puede usarlo gratis mientras sea **un individuo o una empresa con fines de lucro de hasta 3 empleados**; si el equipo supera 3 empleados, o se constituye una organización mayor, hace falta Company License. El texto avisa de que **la licencia cambiará en Remotion 5.0**: revisar antes de actualizar de versión. Prohíbe copiar/modificar Remotion para vender o sublicenciar una derivada propia (Nexo no lo hace).
- **GSAP — verificación parcial**: `gsap.com` no resuelve desde el entorno y ni el paquete npm ni el repositorio incluyen el texto (solo remiten a `gsap.com/standard-license`). Lo que consta, por el resumen de una búsqueda web sobre esa página (no leí la página): uso comercial gratuito, incluidos SplitText/MorphSVG y demás plugins; única prohibición: herramientas de animación visual sin código que compitan con las funciones de Webflow. **Pendiente de una lectura humana de `https://gsap.com/standard-license`** (2 minutos). No es asesoría legal.
- Ambas licencias cubren **usar** las bibliotecas para producir videos; no alteran los derechos de los medios (ver `PROCEDENCIA.md` y `rigor.md`).

## Recuperación automática en sesiones nuevas
Lo que **persiste** (en Git, al fusionar): comandos `.claude/skills/nexo-*`, `skills/nexo/*`, herramientas `cloud-x/tools/*`, `cloud-x/qa/*`, plantillas `cloud-x/studio2/*`, decisiones y este documento. Lo que **no persiste** entre contenedores: paquetes apt, el venv de Manim, la fuente «Manrope Nexo», PySceneDetect, `node_modules`, integraciones descargadas. Se recuperan con **`bash cloud-x/nexo_bootstrap.sh`** (idempotente, gratuito, sin credenciales, nunca falla; `--check` solo informa) y se verifican con `bash cloud-x/nexo_doctor.sh`. Para que corra solo al crear el contenedor, el entorno `archivo-nexo` puede llamarlo como script de preparación (ver estado en el PR). Limitación: la rama de instalación del script se escribió con los comandos que sí se ejecutaron en esta sesión, pero **no se ejercitó de punta a punta** (solo `--check` y el fragmento de la fuente); el primer uso en un contenedor nuevo es su prueba real. Mientras no esté en `main`, la sesión debe tener el repositorio en la rama del PR.

## Cómo reproducir la demo
```bash
bash cloud-x/studio2/fetch_media.sh ../archivo-nexo/HAWAII_004_PROYECTO_OPENMONTAGE.zip
MANIM=/root/.venvs/nexo-manim/bin/manim bash cloud-x/studio2/build_demo.sh      # → cloud-x/studio2/out/NEXO_STUDIO2_DEMO_1920x1080.mp4
bash cloud-x/nexo_check.sh --doctor
```
