# Studio 3.0 · estándar editorial y audiovisual (aplicación operativa)

Fuente de autoridad: [`contrato-studio3.md`](contrato-studio3.md) (texto íntegro del contrato). Este archivo lo traduce a procedimiento y lo **encaja** con Studio 2.0 (`studio2.md`) y Cloud X sin reemplazarlos: el flujo doctor → narración → beats → selector → intermedios → montaje → QA → render **no cambia**; Studio 3.0 añade capas editoriales (qué se cuenta, por qué retiene, cómo se mide y qué se aprende). Los comandos `/nexo-*` lo consultan automáticamente tras `standard.md`.

## Aplicación predeterminada (obligatoria, sin invocación)
Studio 3.0 es el estándar por defecto de **todo** lo que se haga para Archivo Nexo: documentales, Shorts, tráileres, minidocumentales; investigación, selección de temas, guiones y títulos; psicología del espectador y análisis de datos; narración, retención y diseño sonoro; animaciones, imágenes y producción cinematográfica; miniaturas, CTR y conversión; correcciones, remasterizaciones y QA; publicación, métricas y aprendizaje continuo. No requiere que el usuario diga «Studio 3.0», use un comando ni reenvíe el contrato; una petición en lenguaje natural se enruta como si se hubiera invocado el `/nexo-*` correspondiente (o, si no existe, aplicando las secciones pertinentes de este archivo). Se acumula: cada decisión aprobada → `decisions.md`; cada medición/experimento/aprendizaje → `learning/`. Texto de obligatoriedad replicado en `CLAUDE.md`, `AGENTS.md`, `CODEX.md` y `AGENT_GUIDE.md` (`nexo_check.sh` lo verifica).

## 0. Reconciliación con decisiones previas (sin contradicciones silenciosas)
| Tema | Studio 3.0 dice | Cómo se aplica con lo ya vigente |
|---|---|---|
| Voz | MP3 de ElevenLabs = referencia temporal definitiva; no regenerar | Igual que `decisions.md` (2026-12-03). Alinear **cada frase** con tiempo exacto: SRT/guion del usuario primero; faster-whisper solo a demanda (está «no instalado» y **no se instala** por esta decisión). Si hay que instalarlo se pide permiso, no es obligatorio. |
| Piloto antes de un render largo | Piloto breve que demuestre gancho, sincronía, ritmo y claridad | Aplica solo a **documentales/renders largos nuevos**: **un único** piloto (gancho 0–45 s + un segmento representativo, a baja resolución, sin cadena de previews). Shorts y técnicas ya aprobadas se producen directo, como en `qc.md`. |
| SRT | Se entrega siempre | Archivo `.srt` **independiente** (también en Shorts); no implica subtítulos permanentes en pantalla (`profiles.md`). |
| Enlace de descarga | «Funcional» | El entorno no publica por su cuenta: se entrega la ruta del proyecto y el enlace que la sesión pueda generar (archivo enviado al usuario, rama de GitHub previa autorización de push). Si no se pudo generar, se declara en el reporte. Publicar en YouTube sigue siendo siempre decisión del usuario. |
| Herramientas del §1 | «Cuando estén disponibles y útiles» | Fuente de verdad = `nexo_doctor.sh`. FLUX/Depth/ANGLE/Sharp/Playwright MCP no operativos o no justificados se **declaran como límite**, no bloquean (ver `docs/nexo-studio-2.md`). El 2.5D sigue prohibido por `standard.md`. |
| Google Flow | Usar lo adjunto; no gastar créditos; etiquetar recreaciones | Igual que `flow.md`/`/nexo-assets`: lo genera el usuario, derechos confirmados por él. |
| Problemas menores de assets | No bloquean | Se sustituye por alternativa verificable (original/autorizada) y se anota en `decision_log`. Lo legal no verificable **sí** excluye el recurso (`rigor.md`). |
| Git | Sin merge a `main`, sin ramas ajenas, sin secretos | Igual que decisiones 2026-12-01; push siempre con autorización. |

## 1. Psicología del espectador y retención (principios, no garantías)
Son **hipótesis de trabajo editorial**, no resultados medidos. Está prohibido citar estudios, cifras de retención «típicas», tendencias o promesas de viralidad que no estén en `learning/` con fuente real (ver §7).
1. **Incógnita concreta**: una pregunta específica y respondible («¿por qué esta señal siguió 7 horas?»), no vaguedad («el mayor misterio de la historia»). Se formula en el brief y se paga antes del cierre.
2. **Contradicción respaldada**: dos hechos verificables que chocan (imagen vs. dato, versión oficial vs. registro). Cada contradicción apunta a su fuente en el registro.
3. **Revelación progresiva**: cada 15–30 s (Short: cada 3–6 s) el espectador recibe una pieza nueva que cambia la lectura; nunca se retiene información que el guion ya sabe solo para sostener la atención.
4. **Carga cognitiva baja**: una idea por plano; un rótulo, una cifra o un mapa por vez; jerarquía de lectura 1-2-3 y comprensión inmediata sin sonido en el gancho.
5. **Alternancia tensión → descubrimiento → calma**: planifica la curva de intensidad en el mapa de beats (`T/D/C`); tras un pico, una pausa visual o un silencio intencional.
6. **Recompensa**: lo prometido en el título/miniatura se entrega y aparece algo más (cambio de perspectiva). Cierre memorable en una frase que se pueda recordar; CTA breve y propia (suscripción/siguiente video) solo si corresponde, nunca antes de entregar valor.
7. **Honestidad**: sin clickbait engañoso, sin sobreestimulación (cortes sin función, flashes, efectos), sin ocultar deliberadamente información clave.

## 2. Gancho
- **Short**: acción/incógnita/imagen extraordinaria **en el fotograma 1**, ligada a la primera frase. Prohibido logotipo, intro, negro innecesario, presentación genérica. La portada es externa; además se integra **una composición seleccionable** como fotograma dentro del video (un plano limpio y legible, dentro de zona segura, que no perjudique el gancho: no puede ser el primer fotograma ni retrasar la acción).
- **Documental**: 0–3 s imagen/incógnita; **0–30 s cumplen la promesa del título y la miniatura** (el espectador reconoce lo que prometió el clic). Se verifica en el piloto y en `/nexo-qa`.
- Control: tabla «Gancho» en `beats` (pregunta · imagen del fotograma 1 · frase inicial · qué promesa del título cumple).

## 3. Dirección audiovisual beat a beat
Cada beat de `beats.md`/`beats.json` lleva los campos del contrato (los marcados * extienden el esquema; `nexo_select.py` y `nexo_narration.py` ignoran campos desconocidos):
`start/end` (heredados de `nexo_narration.py`) · `text` (narración exacta) · `info*` (qué aprende el espectador) · `funcion*` (emocional/psicológica: curiosidad, tensión, revelación, calma, recompensa) · `curva*` (T/D/C) · `visual*` (recurso + composición) · `accion*` (acción visible) · `transicion*` (motivada por la acción o el sonido; si no hay motivo, corte limpio) · `sonido*` (música/ambiente/SFX/silencio) · `fuente*` (procedencia y licencia; id de `REGISTRO_RECURSOS.md`) · `estatus*` (`hecho` / `inferencia` / `hipotesis` / `recreacion`).
Reglas: alternar fotografía auténtica, metraje autorizado, imagen generada (Flow), animación original, mapa, gráfico y secuencia explicativa; no encadenar fotos con zoom; priorizar causa → acción → consecuencia; sin stock que contradiga la historia; sin diapositivas, glitches, parpadeos ni transiciones gratuitas. Todo lo anterior complementa las prohibiciones permanentes de `standard.md`.

## 4. Diseño sonoro
Voz primero (sin procesar). Capas: ambiente por lugar → música atmosférica y dinámica motivada por la escena → SFX puntuales ligados a acciones → silencios intencionales. Sin whooshes repetitivos, música alta ni efectos que tapen la voz. Medir con `nexo_qc.py` (LUFS −14 ±1, pico ≤ −1 dBFS, silencios) y `nexo_assemble.py` (ducking). Balance voz/fondo: comprobar que el fondo queda ≥ 12 dB por debajo de la voz en los tramos hablados cuando la herramienta lo permita; si no se mide, se declara «No comprobado».

## 5. Miniaturas, CTR y conversión (`/nexo-thumbnail`)
- Un protagonista visual, una idea central, alto contraste, **2–4 palabras**, legible a 320×180 / 270×480, coherente con la promesa del título, tipografía compuesta (Manrope) y **nunca** texto generado por IA.
- **Short**: portada externa (1080×1920) + composición seleccionable dentro del video (ver §2).
- **Documental largo**: **tres alternativas** con hipótesis visuales distintas (p. ej. A protagonista/objeto · B contradicción/dato · C lugar/escala). Cada una registra su hipótesis en `learning/experiments.md` (id `EXP-…`) para poder compararlas después con datos reales.
- **Título/miniatura/gancho** forman un mismo paquete: el título nombra la incógnita, la miniatura la muestra, los primeros 30 s la cumplen.
- **Conversión** (suscripción/siguiente video/lista): una sola llamada por video, coherente con lo narrado, colocada después de una recompensa; se prueba como experimento, no se da por buena a priori.
- Sin datos propios no hay afirmaciones de CTR «buenos»: se compara con el histórico del canal (`learning/metrics.csv`).

## 6. Verificación, procedencia y estatus de cada afirmación
Reglas de `rigor.md` + contrato §10: tabla de afirmaciones en `projects/<id>/FACT_CHECK.md` (`afirmación · estatus (hecho/inferencia/hipótesis/recreación) · fuente · fragmento`). Una afirmación importante sin respaldo se **señala por fragmento** (tiempo y texto) en el reporte antes de cerrar; no se entrega como firme. Nunca inventar citas, documentos, pruebas ni trayectorias. Recursos: autor, URL, licencia y atribución en `REGISTRO_RECURSOS.md`; si no se puede usar legalmente, se sustituye.

## 7. Datos, experimentos y mejora continua (registro histórico)
Directorio **`skills/nexo/learning/`** (versionado en git; se consulta antes de proponer ganchos, títulos y miniaturas):
| Archivo | Contenido |
|---|---|
| `learning/metrics.csv` | Histórico de métricas **reales** por video y ventana de antigüedad (**24 h, 48 h, 7 d, 28 d**; `otra` queda fuera de los resúmenes): `format` (short/documental) y `video_duration_s` obligan a no mezclar; impresiones, CTR, vistas, **engaged views, stayed to watch %, swiped away %**, duración media, % visto (**sin tope**: un Short con repeticiones supera 100 %), retención inicial, likes, **compartidos**, **suscriptores netos** (pueden ser negativos), **suscriptores por 1 000 vistas**, **horas de reproducción y horas válidas** cuando YouTube las ofrezca. Celda vacía = no disponible. `source` obligatoria (p. ej. «YouTube Studio · export CSV») |
| `learning/experiments.md` | Experimentos: hipótesis, **una** variable, métrica y regla de decisión definidas **antes**, variantes, resultado |
| `learning/learnings.md` | Aprendizajes con nivel de evidencia: `hipótesis` → `observación` → `regla` (solo con evidencia repetida) |
Herramienta (solo biblioteca estándar de Python; sin APIs): `python3 cloud-x/tools/nexo_learn.py {add-metric|add-experiment|add-learning|validate|summary [--format short|documental] [--window 24h|48h|7d|28d]|video --video-id X}`.
Reglas: (a) **los datos los aporta el usuario** (export de YouTube Studio o captura); nada de métricas inventadas, estimadas ni «típicas»; celda vacía = desconocido. (b) Los resúmenes separan **formato, ventana de antigüedad y duración comparable**; no se mezclan mediciones de antigüedades distintas ni se infieren tendencias entre ellas (la evolución de un mismo video se lista con `video --video-id`, sin conclusiones). Con muestras pequeñas (pocos videos o pocas impresiones) las diferencias son **orientativas**; el informe lo dice y no promueve a «regla». (c) Un experimento cambia una sola variable (gancho, título, miniatura, duración de apertura, CTA) y declara qué lo invalidaría. (d) Tras cada publicación, `/nexo-publish` deja la fila pendiente y recuerda registrar 24 h / 48 h / 7 d / 28 d; `/nexo-review` y `/nexo-refine` leen `learnings.md` y `metrics.csv` antes de proponer cambios. (e) Un aprendizaje nunca contradice los hechos ni la identidad del canal: se registra la fecha y el video de origen.

## 8. Control de calidad Studio 3.0 (añade a `qc.md`, no lo sustituye)
Lista del contrato §11 como `Medido / Revisado / No comprobado`: primer fotograma y 3 primeros segundos · correspondencia audiovisual · fluidez/progresión · exactitud de cifras y textos · legibilidad móvil · fotogramas defectuosos, flashes y parpadeos · continuidad visual · mezcla · **duración exacta = MP3** (tolerancia ≤ 1 fotograma) · licencias y fuentes.
**Fotogramas fragmentados (incidente MH370)**: tras cada render final, `python3 cloud-x/qa/nexo_frames.py <mp4> [--fps 30] [--audio narracion.mp3]` compara fotogramas consecutivos **espacialmente** (malla 32×18 con FFmpeg, no solo luminancia media): anomalías transitorias que cambian y vuelven (parpadeo global o fragmentación/franja localizada, con región y % de imagen), fotogramas duplicados con movimiento alrededor (y duplicación periódica), continuidad de PTS y duración vs. MP3. Estados: `OK` · `ALERTA` · `ERROR` (ffmpeg/ffprobe falló) · `NO COMPROBADO` (datos insuficientes); nunca imprime OK si el análisis no se completó. Luego revisión visual de los cortes señalados y de los empalmes de segmentos. Es heurístico: **orienta**, no sustituye la revisión visual ni garantiza detectar todo defecto. Nunca se declara una revisión humana que no ocurrió; lo no mirado va a «No comprobado».

## 9. Entrega
MP4 (Short 1080×1920 · Documental ≥1920×1080; FPS constante; H.264/AAC faststart) · miniaturas/portada · SRT · `REGISTRO_RECURSOS.md` + `FACT_CHECK.md` · archivos editables (proyecto) · reporte de QA breve · enlace/ruta de descarga. Informe corto; sin informes redundantes.

## 10. Compuerta creativa (hace efectivo todo lo anterior)
Preflight de versión, prohibición de pipelines alternativos, lint creativo estructural, revisión visual obligatoria y separación QA técnico/creativo: [`creative-gate.md`](creative-gate.md). Componentes y producciones de referencia: [`componentes.md`](componentes.md).
