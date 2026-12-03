# QC final · N6946_BH1_1080x1920.mp4

**Medido**
- Formato: 1080×1920, 30 fps, H.264 High (CRF 16, preset slow, ≈147 MB, ≈17,7 Mb/s) + AAC-LC 256 kb/s 48 kHz estéreo, faststart; 65,40 s; 1962 fotogramas (vídeo y audio de igual duración).
- Audio: −14,0 LUFS integrado, pico −1,5 dBFS, LRA 4,6 LU; sin silencios ≥2 s.
- `nexo_qc.py`: sin planos congelados. 5 tramos oscuros: 7,2–9,2 (estrella que se apaga), 19,0–19,6 y 24,7–25,8 (fondo de la gráfica antes de que aparezca la curva), 31,0–31,4 (corte del Hubble a la ilustración) y 43,3–44,4 (silencio del colapso). Son decisiones de ritmo; en todos hay campo estelar tenue. «46 s sin corte» = disolvencias dentro de animación continua.
- SRT: 27 cues, monotónico, líneas ≤26 caracteres, ≤21 caracteres/s (última cue alargada a la cola sin voz), termina en 64,4 s.
- Portada: 1080×1920, texto dentro de x 60–960; título y subtítulo dentro de y ≤1248 (zona multiplataforma).

**Revisado (perceptual)**
- Hojas de contactos cada 2,2 s de todo el video y fotogramas a tamaño completo de los tramos corregidos. Corregidos: subtítulo encimado con el contador (19–25 s) y leyenda del gancho pegada al título. Sin textos cortados en los fotogramas revisados.
- Cada tramo no auténtico lleva rótulo (ver `declaracion_sintetica.md`). Ninguna posición de N6946-BH1 se señala en ninguna imagen; el «antes/después» es una ilustración generada que no usa la foto de la galaxia.

**Sincronía voz–imagen (por código frente a la transcripción por palabra)**
| Evento visual | t (s) | Palabra | t (s) |
|---|---|---|---|
| La estrella termina de apagarse / «DESAPARECIÓ.» | 9,2 / 9,15 | «desapareció» | 9,18 |
| Contador «25×» arranca | 12,76 | «25» | 12,76 |
| «BRILLÓ INTENSAMENTE EN 2009» | 15,62 | «comenzó a brillar» | 15,52 |
| Contador llega a 1 000 000× | 22,3 | «millón» | 22,16 |
| Supernova esperada se apaga / «PERO NUNCA EXPLOTÓ» | 26,8 / 26,7 | «nunca» | 26,8 |
| Barrido antes→después | 33,3–33,9 | «desaparecido» | 33,68 |
| «¿AGUJERO NEGRO SIN SUPERNOVA?» | 45,35 | «agujero» | 45,46 |
| «EL MISTERIO SIGUE ABIERTO» | 52,0 | «misterio» | 51,96 |
| La luz se apaga / «UNA ESTRELLA QUE MURIÓ EN SILENCIO» | 58,3–58,9 / 58,7 | «hayan muerto» | 58,3–58,64 |
Desfase máximo ≈0,26 s (rótulo «2009»), el resto ≤0,15 s.

**Precisión científica**
- Verificado en línea: distancia de NGC 6946 (25,2 M al, NASA Science/ESA).
- No re-verificado en línea (fuentes bloqueadas): masa ≈25 M☉, >10⁶ L☉ en 2009, desaparición en luz visible, hipótesis de colapso directo, «nuevas observaciones» (fusión, brillo infrarrojo). Coinciden con la literatura citada en `fuentes_hechos.md`; el usuario debe confirmarlos.
- La curva es cualitativa y está rotulada «No son datos medidos». «Un tenue brillo infrarrojo» y «¿Una fusión de estrellas?» provienen de Adams 2017 / Basinger 2021 (no re-verificados).

**No comprobado**
- No escuché el audio (solo mediciones y la lógica de mezcla); no verifiqué la sincronía en reproducción real.
- No hay validador de texto de Chromium para este proyecto; el control de márgenes fue visual.
- No leí los artículos científicos originales.
- Licencia de la foto del LBT: ver `checklist.md`.

**Decisión:** entregar, sujeto a que el usuario confirme los hechos marcados L y la foto del LBT. Sin commit ni push.
