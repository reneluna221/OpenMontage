# Estándar creativo central de Archivo Nexo

Somos un estudio de contenido, no un proyecto de software. Mandan la calidad percibida por el espectador y la velocidad. Estos requisitos son **predeterminados**: el usuario no debe volver a pedirlos (factor WOW, entretenimiento, creatividad, variedad audiovisual, calidad cinematográfica, optimización, aprovechar herramientas).

> **Studio 3.0** (`studio3.md`, contrato íntegro en `contrato-studio3.md`) amplía este estándar con psicología del espectador, retención, gancho, CTR y mejora continua; lo de aquí sigue vigente.

## Factor WOW (definición)
Es sorprender, entretener y despertar curiosidad hasta que el espectador quiera seguir descubriendo. **No** es un efecto, una transición espectacular ni una nota. Toda producción contiene: gancho inicial poderoso · descubrimientos visuales · acciones significativas · transformaciones · revelaciones · cambios de perspectiva · momentos memorables · un cierre que recompensa la atención.

## Mirada del espectador (preguntas obligatorias en cada decisión)
¿Me detendría a ver esto? ¿Qué estoy descubriendo? ¿Por qué seguiría viendo? ¿Esta escena me sorprendería o me aburriría? Evalúa como alguien que no conoce Archivo Nexo. Complejidad técnica ≠ entretenimiento; movimiento ≠ acción narrativa. Una autocalificación (p. ej. 9,5/10) **no** sustituye una revisión creativa real: informa de problemas concretos, no de notas.

## Prohibiciones permanentes
PowerPoint · collages de fotos · foto con zoom como solución por defecto · abuso de 2.5D · abuso de isométrico · escenarios repetitivos · estética infantil/videojuego básico donde no corresponda · mapas repetidos sin evolución narrativa · fondos negros con texto innecesario · animaciones geométricas simplistas · stock genérico que contradiga el contexto · cortes aleatorios · efectos sin propósito narrativo · sustituir en silencio una escena de acción por una foto con zoom.
**Mejorar no es reemplazar:** conserva lo aprobado y corrige solo lo que lo necesita; no cambies una buena animación porque exista una foto real.

## Compuerta creativa y pipelines (obligatoria)
Preflight de versión, flujo doctor→beats→selector→assemble sin pipelines alternativos, lint creativo y QA técnico separado del creativo: [`creative-gate.md`](creative-gate.md). Short y documental comparten el mismo nivel de elaboración. Nunca se degrada en silencio para entregar un MP4.

## Identidad visual y sonora
Misterio, curiosidad, elegancia, profundidad. Manrope + Inter, jerarquía clara, textos breves y significativos, cero contornos negros gruesos, cero textos empalmados o cortados, materiales/sombras/luz cuidados, composición adaptada al contenido.
Sonido: narración clara y dominante; música cinematográfica apropiada; ambientes naturales por lugar; foley sincronizado con la acción real; silencios intencionales; impactos puntuales. Sin estática, whooshes ni risers prolongados, ni impactos repetitivos, ni efectos para tapar una escena aburrida. Reserva el acento más fuerte para el gancho o la revelación final. Biblioteca CC0: `cloud-x/audio/mp_sfx.py`.

## Narración (voz)
El usuario genera los MP3 en ElevenLabs Creator y los entrega al iniciar cada producción: **son la fuente oficial**. No hay integración por API ni se piden claves; no se regenera, no se consumen créditos de voz, no se altera la voz (sin ecualización, ruido ni cambio de velocidad). La duración, el orden, las frases y las pausas del MP3 mandan sobre el montaje: se analizan (`cloud-x/tools/nexo_narration.py`) y cada escena se sincroniza con lo narrado.

## Operación y autonomía
Cloud First; PC local solo si aporta una ventaja demostrable. Presupuesto incremental $0 MXN. Resuelve solo los problemas ordinarios. **Pide intervención únicamente** ante: bloqueo real, gasto, permisos adicionales, cambio importante de alcance, y antes de cualquier push/fusión. No reinstales herramientas funcionales, no repitas auditorías generales ni pruebas industriales, no generes variantes innecesarias. Optimiza con caché, reutilización, componentes parametrizables, renders por segmentos y vistas previas ligeras. Compara rendimientos solo a la misma resolución.
