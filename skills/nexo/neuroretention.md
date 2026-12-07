# Neuroretention Engine · módulo obligatorio (Studio 3.0)

Se aplica a **todo** Short y documental, antes de los beats finales y antes del render definitivo. Es un equipo de lectura (psicología de la atención, narrativa, audiencias, montaje, sonido, retención) que diseña la experiencia; no sustituye `standard.md`, `rigor.md` ni `profiles.md`: se suma a ellos. Meta: curiosidad inmediata, interés sostenido y atención recompensada, **sin engañar**.

## Principios
1. **Curiosidad con honestidad.** La brecha de información que abre el gancho debe cerrarse de verdad. Prohibido: clickbait engañoso, falsa evidencia, promesas que el video no cumple, sobreestimulación, transiciones excesivas, sensacionalismo injustificado.
2. **Cada segundo gana su lugar.** Todo plano aporta información o emoción nueva; si no, se elimina (no se tapa con efectos).
3. **Imprevisibilidad con sentido.** Varía escala, técnica, ritmo y tipo de recompensa; nunca el mismo patrón tres veces seguidas.
4. **Semántica + tiempo.** Cada recurso visual aparece cuando la voz lo nombra o lo causa (`/nexo-sync`), y representa el verbo, no el sustantivo (`beats.md`).

## 1. Diseño del arranque (se escribe antes que el resto)
Adapta las ventanas a la duración real del MP3 (`narration.json`).

| Ventana | Función | Criterio |
|---|---|---|
| **Fotograma 0** | Detener el desplazamiento | Imagen con fuerza y significado narrativo (acción, anomalía, contraste, escala). Nunca logotipo, título vacío, fondo negro ni saludo. |
| **0–1 s** | Pregunta mental inmediata | Se entiende en silencio; algo "está mal", es enorme, imposible o incompleto. |
| **0–3 s** | Curiosidad sin contexto previo | El espectador quiere saber qué/por qué/cómo; ya hay acción o evidencia. |
| **0–5 s** | Promesa auténtica + primera revelación | La promesa dice qué obtendrá; la primera recompensa llega ya (Short ≤ 5 s; documental ≤ 15 s con un primer 5 s que ya intriga). |

Sin introducciones lentas, sin logotipos iniciales, sin saludos, sin relleno de contexto. El nombre del canal, si va, entra después de la primera revelación y de forma discreta.

## 2. Estructura por microsecuencias
Unidad: **contexto → acción → consecuencia → descubrimiento**, cerrada por una **microrecompensa** (evidencia, dato, revelación o contraste visual). Objetivo de cadencia: Short una recompensa cada ≤ 4 s y secuencia ≤ 6 s; documental una cada ≤ 12 s y secuencia ≤ 20 s sin cambio de perspectiva. Cada consecuencia abre la pregunta de la siguiente (cadena causal, no lista).
Tipos de recompensa: `evidencia` · `dato` · `revelación` · `contraste` (varía entre ellos).

## 3. Sonido al servicio de la emoción
Asigna a cada secuencia **una** emoción objetivo (intriga, tensión, asombro, alivio, gravedad) y su recurso: ambiente por lugar → música atmosférica baja → foley ligado a la acción → silencio intencional antes de una revelación → un acento fuerte reservado al gancho o a la resolución. Voz = MP3 del usuario, intacta.

## 4. Resolución, CTA y cierre
La resolución **cumple la promesa del gancho** con una recompensa real (no un resumen). El CTA es orgánico: nace de la idea final (curiosidad por el siguiente tema, pregunta honesta), breve, después de la resolución, sin romper la inmersión ni pedir antes de haber dado.

## 5. Artefacto: `projects/<id>/retention.json`
Plantilla: `python3 cloud-x/tools/nexo_retention.py --template short|documentary`. Validación: `python3 cloud-x/tools/nexo_retention.py projects/<id>/retention.json [--narration projects/<id>/narration.json]`. Las alertas **orientan** el rediseño; no reemplazan la mirada del espectador. Los beats (`beats.json`) heredan de las secuencias: cada `sequence.beats` apunta a ids de beat.

## 6. Control de calidad previo al render (7 preguntas)
1. ¿El primer fotograma detendría el desplazamiento?
2. ¿Los primeros 3 s generan curiosidad sin contexto previo?
3. ¿Hay una razón clara para seguir viendo?
4. ¿Cada secuencia aporta información o emoción nueva?
5. ¿Se cumple lo prometido en el gancho?
6. ¿Hay alguna sección lenta, redundante o predecible?
7. ¿El espectador obtiene una recompensa narrativa real?

Responde cada una con evidencia (tiempo, plano, beat), no con una nota. **Si una secuencia no cumple su función, se rediseña antes del render definitivo** (`/nexo-refine` sobre copia). Informe: `Medido` (linter) · `Revisado` (preguntas 1–7 con tiempos) · `No comprobado` (p. ej. retención real: solo la analítica post-publicación la mide) · `Problemas por gravedad` · `Decisión`.

## 7. Adaptación por formato (misma metodología, distinta cadencia)
| Formato | Ajuste |
|---|---|
| **YouTube Shorts / Reels / TikTok** (1080×1920) | Ventanas 0/1/3/5 s exactas; recompensa ≤ 4 s; secuencias ≤ 6 s; el cierre puede conectar con el fotograma 0 (bucle); zona segura del perfil SHORT (Reels/TikTok: y 269–1248); sin rótulos fijos que tapen la interfaz. |
| **Documental largo** (1920×1080) | Primer 5 s ya intriga; primera revelación ≤ 15 s; recompensa ≤ 12 s; cada capítulo abre su pregunta y cierra con una revelación; reaviva la promesa al inicio de cada capítulo; varía escala y técnica entre capítulos. |

## 8. Evaluación del rendimiento real (24 h · 48 h · 7 d)
Tras publicar (lo hace el usuario; desde aquí no se sube nada) se evalúa **solo con las cifras que él aporte** de YouTube Studio/TikTok/Instagram. Registro en `projects/<id>/retention_review.md`:

| Corte | Datos | Pregunta | Acción |
|---|---|---|---|
| **24 h** | % que se queda tras 3 s, retención promedio, curva por segundo | ¿El gancho detuvo el desplazamiento? ¿dónde cae la curva? | Ubica la caída en `retention.json` (secuencia/beat) y formula una hipótesis concreta. |
| **48 h** | Curva, fuentes de tráfico, repeticiones/bucle | ¿La caída es de contenido o de público? ¿se confirma el patrón? | `/nexo-refine` solo si la plataforma lo permite; si no, aprendizaje para la próxima pieza. |
| **7 d** | Retención final, compartidos/guardados, comentarios | ¿Se cumplió la promesa y la recompensa? | Anota en `references.md`/`decisions.md` qué funcionó y qué evitar. |

Sin datos del usuario → «No comprobado»; nunca se estiman ni simulan métricas.

## Presupuesto y alcance
$0 MXN incremental: solo herramientas ya instaladas (Python, FFmpeg, narración del usuario). No hay predicción de retención ni métricas inventadas; es diseño y revisión disciplinados.
