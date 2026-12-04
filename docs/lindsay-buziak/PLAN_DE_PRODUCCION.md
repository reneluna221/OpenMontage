# Plan de producción — EXPEDIENTE 08-2682 · LOS CLIENTES QUE NUNCA EXISTIERON
Perfil NEXO DOCUMENTARY · 1920×1080 · 30 fps · −14 LUFS ±1. Narración real: 4 MP3 (255,0 + 257,8 + 280,7 + 359,6 s = 1 153,1 s) + 3 pausas de 1,5 s → **19:18 (1 157,6 s)**, dentro de 18–22 min. Los bloques se montan en el orden bloque1 → 02 → 03 → 04.

## Capítulos y tiempos reales (provisionales; ±1,5 s al renderizar)
| Cap. | Inicio | Frase de arranque (audio) | Bloque |
|---|---|---|---|
| Prólogo · Una visita sin regreso | 0:00 | «Una casa nueva, una joven agente inmobiliaria…» | 1 (0–49 s) |
| I · Antes del crimen | 0:49 | «Nació el 2 de noviembre de 1983…» | 1 (49–118 s) |
| II · Los compradores | 1:58 | «Y entonces, a comienzos de febrero de 2008, llegó aquella llamada» | 1 (118–255 s) |
| III · El último sábado | 4:16 | «Sábado 2 de febrero de 2008…» | 2 (0–237 s) |
| IV · Dos desconocidos | 8:13 | «Y entonces comenzó a surgir una de las preguntas más desconcertantes…» | 2 (237–258 s) + 3 (0–106 s) |
| V · El rastro digital | 10:21 | «Los investigadores tenían otra evidencia. Mucho menos visible.» | 3 (106–280 s) |
| VI · Una investigación contaminada | 13:18 | «Con el paso de los años…» | 4 (0–182 s) |
| VII · El FBI y la evidencia | 16:20 | «El 31 de enero de 2021…» | 4 (182–266 s) |
| Epílogo · La respuesta pendiente | 17:44 | «En noviembre de 2025…» | 4 (266–360 s) |

## Plan de variedad (técnica, escala y escenario distintos al capítulo anterior)
| Cap. | Técnica principal | Escala/escenario | Evidencia real | Recreación |
|---|---|---|---|---|
| Prólogo | Flow CASA (salón vacío) + titular tipográfico; silencio antes del nombre | Interior amplio | Agenda (destello) | Flow 02 |
| I | Mesa de trabajo: fotos auténticas **solo con permiso** como objetos (sobre superficie, revelado, movimiento de mesa), línea de vida 1983→2006 | Mesa/íntimo; cálido | Retratos (pendientes de permiso y confirmación de identidad) | — |
| II | Escritorio 2008: BlackBerry, agenda con anotaciones a mano que se resaltan, ficha «Million dollar» compuesta | Macro de escritorio | **Agenda (piloto)** | Flow 01 |
| III | Cronología horaria 14:00→18:11 como línea que avanza sobre mapa vectorial de Saanich/De Sousa Place; salpicadero (Flow 03) | Plano general (mapa) ↔ macro (teléfono) | Interior de la casa | Flow 02/03 |
| IV | Sala de lectura de pruebas: boceto original **sin tocar** junto a la recreación de Crime Stoppers; rótulos «retrato compuesto ≠ identificación» | Papel/mesa; sobrio | Boceto 2009, Crime Stoppers | — |
| V | Diagramas: línea de tiempo de llamadas, torre/zona aproximada, «qué demuestra / qué no» (3 columnas) | Esquemático, preciso | Ninguna ficticia | Flow 04 |
| VI | Evolución mediática: archivo de titulares y años (rótulos propios; sin reproducir pantallazos protegidos), «hipótesis · evidencia · testimonio · hecho probado» | Hemeroteca/tipografía | Citas de Capital Daily con crédito | — |
| VII | Laboratorio **conceptual** (Flow 04 + diagrama de revisión de evidencia genérico, sin resultados) | Macro forense ↔ panorama | Comunicado SPD (cita textual) | Flow 04 |
| Epílogo | Vuelta a la luz cálida de Cap. I, casa vacía al anochecer, plano final con tarjeta Nexo | Humano, silencioso | Retrato (con permiso) | Flow 02 |

Ningún entorno >20 s sin cambio de perspectiva. Sin collage, sin 2.5D/isométrico por defecto.

## Herramientas y motor (decisión pendiente de aprobación)
Estado medido: **Remotion sin `node_modules`; `cloud-x` sin `npm ci` ejecutado; HyperFrames no resoluble con `npx --no-install`**. El piloto se renderizó con **Python (PIL/numpy) + FFmpeg**, sin instalar nada (≈2 min para 17,6 s en 1 núcleo ⇒ ≈2,2 h-núcleo para 19 min; ≈35–45 min con 4 núcleos en bloques).
| Opción | Mejor para este caso | Contra |
|---|---|---|
| A. Python+FFmpeg por capítulos (usado en el piloto) | Control total de la composición, sin dependencias, probado | Más código a medida por capítulo |
| B. Remotion (+`npm ci`) | Plantillas reutilizables de texto/mapas | Instalación y riesgo de «look de plantilla» |
| C. HyperFrames (overlays con alfa) | Rótulos y diagramas limpios | No resolvible hoy; requiere instalación |
**Recomendación:** A como base + HyperFrames solo si el usuario autoriza instalarlo. Cada cambio se registrará en `decision_log`.

## Sonido por capítulo
Voz dominante; bed tonal sintetizado muy bajo que sube lentamente (sin risers prolongados); ambientes por lugar (sala, calle nevada, casa vacía, laboratorio); vibración de BlackBerry en llamadas; papel/bolígrafo como foley; silencio de 1–2 s en la revelación (Cap. IV al mostrar el boceto; Cap. V «una pista, no una respuesta»; Cap. VII «no han divulgado un resultado»). Sin whooshes ni sobresaltos. Master −14 LUFS. Música: la biblioteca CC0 no está descargada en esta sesión; se sintetiza la base en código ($0).

## Plano a plano — Cap. II (resuelto en el piloto) y reglas para el resto
Beats por capítulo en el formato de `skills/nexo/beats.md` se redactan al aprobar el piloto, con las palabras del SRT; cada beat identifica evidencia / recreación / diagrama.

## Riesgos conocidos
1. Derechos de las imágenes no verificados → publicación condicionada.
2. Tomas de TV y retratos sensibles: política de dignidad (sin camilla nítida).
3. Flow en 720p: reescalado a 1080p con nitidez ligera; los clips duran 8 s: se reutilizan con recortes distintos y nunca como «prueba».
4. Textos de rótulos: validar con navegador real antes del render final (`validate_text`).
