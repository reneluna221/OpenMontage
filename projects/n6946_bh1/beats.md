# Beats · N6946-BH1 · NEXO SHORT 1080×1920 · 63,3 s (manda el MP3)

Narración transcrita (faster-whisper, `raw/words.json`). Nota: el MP3 **no incluye** el CTA pedido; va como tarjeta final (texto) sobre el silencio/cola final, sin generar voz.

E = evidencia auténtica · R = recreación/visualización (rotulada una vez: «Recreación»).

| t0–t1 | Qué oye | Qué descubre | Qué sucede | Encuadre | Herramienta | Tipo |
|---|---|---|---|---|---|---|
| 0.0–3.5 | «Los astrónomos observaron una estrella prepararse para morir.» | Hay UNA estrella señalada entre millones | Campo estelar real; retícula se cierra sobre un punto; rótulo «Una estrella desapareció» | Plano abierto → cierre al punto | Python/numpy + FFmpeg, foto E (campo) | E+R |
| 3.5–6.8 | «Esperaban una explosión gigantesca.» | La expectativa | La estrella late y se hincha; pulso rojo; ondas de choque que *no* llegan | macro de la estrella | Procedural numpy | R |
| 6.8–10.9 | «Pero, en lugar de eso, desapareció.» | El giro | Corte seco: el punto se apaga fotograma a fotograma, silencio | mismo encuadre, vacío | Procedural | R |
| 10.9–18.7 | «En 2009… 25 veces más masiva que nuestro Sol…» | Dónde y cuánto: NGC 6946 (22 M al) | Zoom desde Cygnus hasta la galaxia real Hubble; rótulos N6946-BH1, 25× masa del Sol; comparación Sol vs estrella | zoom escalonado en 3 pasos | Foto E Hubble/KPNO + mapa estelar | E |
| 15.5–24.3 | «comenzó a brillar… más de un millón de veces el Sol» | El estallido de brillo | Curva de luz animada: sube a 10⁶ L☉; el punto en la galaxia se enciende | gráfico editorial + foto | Python gráfico | R (datos) |
| 24.8–28.3 | «Pero la gran supernova… nunca fue observada.» | Falta algo | Se espera el pico; la curva cae sin explosión; rótulo «Pero nunca explotó» | gráfico + campo vacío | Procedural | R |
| 28.8–36.1 | «Cuando el telescopio Hubble volvió a fotografiar…» | Antes/después real | Telescopio Hubble (E), barrido antes/después sobre la región, el punto ya no está | cortes + comparador | foto E + procedural | E |
| 36.7–46.2 | «Su propia gravedad… colapsara directamente… agujero negro.» | La hipótesis | Recreación: estrella se contrae sobre sí misma, luz se curva, sombra negra; «¿Agujero negro sin supernova?» | centro, simétrico, inquietante | Procedural numpy (lente) | R |
| 46.7–54.1 | «nuevas observaciones… otras explicaciones. El misterio no está resuelto.» | No hay certeza | Rótulos de hipótesis (fusión estelar, fuente infrarroja débil); espectro IR | tarjetas de datos | Python gráfico | E (datos) |
| 54.6–63.3 | «Quizá algunas estrellas… ya hayan muerto… su última luz todavía viaja hacia nosotros.» | Terror cósmico | Cielo real nocturno; una estrella se apaga entre las demás; rótulo «Una estrella que murió en silencio»; CTA final | cielo → tarjeta Archivo Nexo | foto E + procedural | E+R |

## Verificación de hechos (fuentes primarias a citar)
- Progenitor ≈25 M☉, brillo ≈10⁶ L☉ ~2009, desaparición en el visible: Adams et al. 2017 (MNRAS 468, 4968), Gerke et al. 2015, Reynolds et al. 2015. Distancia a NGC 6946 ≈ 7,7 Mpc (~22–25 M de años luz).
- «Nuevas observaciones» (fuente IR débil, posible fusión estelar): Adams 2017; Basinger et al. 2021. Marcar en informe como **no re-verificado en línea** si no se puede consultar.
