# REGISTRO DE RECURSOS · La tormenta solar (Archivo Nexo)

Fecha de registro: 2026-12-06. Clasificación: **A** = material auténtico · **S** = simulación científica · **R** = recreación/ilustración · **P** = propio (código).

## Imagen y video
| Recurso | Clase | Uso (t) | Autor / crédito | Fuente | Licencia / estado |
|---|---|---|---|---|---|
| Erupción solar 7-jun-2011, SDO AIA 304 Å («Massive Solar Eruption Close-up», SVS 10801) — `10801_June_7_Blast_H264_1280x720_30.mov`, tramo ≈84–89 s, recorte vertical | A | 8.7–11.55 | NASA/Goddard Space Flight Center (SDO) | https://svs.gsfc.nasa.gov/10801/ | Material NASA SVS: sin restricciones indicadas en la ficha; política general NASA (sin copyright, se solicita crédito). Política leída el 2026-12-06 (nasa.gov/nasa-brand-center/images-and-media): sin copyright en EE. UU. en general; reconocer a NASA como fuente. |
| STEREO-A EUVI 195 Å, 23-jul-2012 (SVS 4177) `STEREOAEUVI195A_HD1080.mp4`, recortado 1080×980 | A | 35.7–44.5 | NASA's Scientific Visualization Studio / Tom Bridgman; datos STEREO | https://svs.gsfc.nasa.gov/4177/ | igual que arriba |
| STEREO-A EUVI 304 Å, 23-jul-2012 (SVS 4177) `STEREOAEUVI304A_HD1080.mp4`, disco recortado | A | 49.6–59.3 | NASA SVS / Tom Bridgman | https://svs.gsfc.nasa.gov/4177/ | igual |
| «The Big CME that Missed Earth» — simulación ENLIL, `2012July_2AU.1080x1080.mp4` (SVS 4167), 7.2–12.0 s | S | 44.5–49.6 | NASA SVS, Space Weather Research Center (SWRC/CCMC), Tom Bridgman | https://svs.gsfc.nasa.gov/4167/ | igual. **Es una simulación, rotulada como tal.** |
| SDO 304 Å, imagen fija 4K (SVS 10801) `304_4k_Sun_Still.jpg` | A | 24.6–31 (borde solar del esquema) | NASA/GSFC | https://svs.gsfc.nasa.gov/10801/ | igual |
| Textura de la Tierra `earth_noClouds.0330.jpg` (SVS 3615; Blue Marble Next Generation, R. Stöckli/NASA Earth Observatory; dirección de arte G. Shirah) | A (textura) | 49.6–59.3 y portada | NASA/GSFC SVS | https://svs.gsfc.nasa.gov/3615/ | igual. Las **luces de ciudades son generadas por código (ilustrativas)**, no datos reales. |
| Ciudad nevada nocturna (imagen aportada por el usuario) | R | 0–11.5 | Aportada por el usuario | `assets/img/ciudad_nevada.jpg` | Derechos: los confirma el usuario. Rotulada «Imagen ilustrativa». Probablemente generativa (Flow/Nano Banana): ver declaración sintética. |
| Estación telegráfica 1859 (imagen aportada, rotada 90°) | R | 11.55–20.35 | Aportada por el usuario | `assets/img/telegrafo_1859.jpg` | Derechos: los confirma el usuario. Rotulada «Recreación». Nunca presentada como fotografía histórica. |
| Animaciones: cifra 6,000,000, contador, iconos, esquema CME/magnetosfera, panel de red eléctrica, apagón por oleadas, chispas, fuego | P | todo | Archivo Nexo (código: Remotion, numpy, OpenCV) | `remotion/src`, `build/*.py` | Propias |
| Tipografías Manrope (700) e Inter | — | rótulos | Manrope: M. Sharanda; Inter: R. Rasmus Andersson | `cloud-x/fonts/` | SIL OFL 1.1 |

## Sonido
| Recurso | Uso | Licencia |
|---|---|---|
| Narración `narracion.mp3` | voz | MP3 del usuario (ElevenLabs Creator), sin procesar; solo ganancia final de masterización |
| ANVEAI/motion-pack: `snd.elec.zap_off`, `snd.hit.cinema`, `snd.hw.hum_loop`, `snd.elec.arc`, `snd.elec.crackle_loop`, `snd.amb.fire_crackle`, `snd.hit.deep_impact`, `snd.sparkle.shimmer`, `snd.trailer.boom_hit` | foley eléctrico, acentos | CC0 1.0 (commit 33f36b3) |
| Ambiente urbano, pads/música, clics de telégrafo, pings, barridos | síntesis propia (`build/audio.py`) | Propia |

## Datos citados en pantalla y su verificación
| Dato | Fuente | Estado |
|---|---|---|
| 6 millones de personas sin electricidad, Quebec, marzo 1989 | Hydro-Québec (https://hydroquebec.com/learning/notions-de-base/tempete-mars-1989.html: apagón del 13-mar-1989, >9 h); cifra «6 millones» vista en Astronomy.com (https://www.astronomy.com/today-in-the-history-of-astronomy/march-13-1989-quebec-goes-dark/); NASA confirma el apagón de Quebec en marzo de 1989 | cifra **corroborada por una fuente secundaria**; NOAA no accesible desde el entorno |
| 150,000,000 km (distancia media Tierra–Sol, ≈149.6 M km) | dato astronómico estándar | no cotejado con fuente primaria en esta sesión |
| 1859: líneas telegráficas chispearon e incendiaron oficinas | NASA «Near Miss: The Solar Superstorm of July 2012» https://science.nasa.gov/science-research/planetary-science/23jul_superstorm/ | verificado (leído) |
| 2012: la CME fue «al menos tan fuerte como Carrington; la única diferencia es que no nos alcanzó» (D. Baker) | misma página NASA | verificado (leído) |
| STEREO-A recibió el impacto; el video cubre el día 23-jul-2012; la CME no estaba dirigida a la Tierra | SVS 4177 y 4167 (descripciones leídas) | verificado |
| Transformadores de varias toneladas pueden tardar años en repararse; bombas de agua dependen de electricidad | NASA «Near Miss» (leída) | verificado |
| «1–3 días» de viaje de una CME: **no se muestra** (se eliminó del guion visual) | — | — |
| NOAA (nesdis.noaa.gov) y USGS (pubs.usgs.gov/fs20243036) | bloqueados por la red del entorno (HTTP 403) | **no consultadas** |

Atribución en descripción sugerida: «Imágenes y simulaciones: NASA/GSFC Scientific Visualization Studio, SDO, STEREO, SWRC/CCMC. Sonidos: ANVEAI motion-pack (CC0).»
