# Recursos generativos de Google Flow (flujo manual del usuario)

Decisión 2026-12-04: **el usuario genera** imágenes (Nano Banana) y videos (Veo) en su cuenta de Google Flow, igual que los MP3 de ElevenLabs Creator. **ChatGPT** prepara el guion, el prompt maestro universal y los prompts individuales. **Claude** no se conecta a Flow, no usa MCP/servidores/gflow-cli ni pide credenciales; recibe, analiza, valida, clasifica e incorpora, y hace toda la producción audiovisual (material auténtico, animaciones, montaje, sincronización, diseño sonoro, render). Este archivo es la fuente única de este flujo; los comandos solo lo citan. Convive con Studio 2.0 (`studio2.md`): `nexo_flow.py` (pack de prompts, opcional) y `nexo_assemble.py` siguen vigentes.

## Qué hace cada pieza
| Pieza | Rol |
|---|---|
| `cloud-x/tools/nexo_assets.py` | Recibe imágenes **y** videos: conserva nombres, caché por hash, mide, hojas de contactos, estado, procedencia, `asset_manifest.json`, `REGISTRO_RECURSOS.md`, `publish/declaracion_sintetica.md` y `flow_registry.json` |
| `flow_registry.json` | Mismo formato que `nexo_flow.py`; `nexo_assemble.py` rechaza todo clip que no esté `LISTO` (aprobado + derechos confirmados por el usuario) |
| `nexo_flow.py pack` | Solo si el usuario pide a Claude un esqueleto de prompts; normalmente los trae ChatGPT |

## Nombres (se conservan siempre tal cual)
Los define el usuario/ChatGPT. Para enlazar con los beats basta que el nombre contenga el id del beat de `beats.json` (`b3`, `B03`, `beat_3`, `escena3`) y, opcional, el capítulo (`C01`) y modelo (`veo`/`nano`): `tenochtitlan_C01_B03_veo_v2.mp4`, `flow_b3_v1.mp4` (convención de `nexo_flow.py`). Se normaliza a `b3`. Mejor aún: `prompts.csv` (`;` o `,`) con columnas `archivo;beat;modelo;prompt;identificacion`. Lo que falte se señala como alerta de procedencia.

## Recepción — `/nexo-assets`
`python3 cloud-x/tools/nexo_assets.py ingest <carpeta> --project projects/<id> --profile short|documentary [--prompts prompts.csv] [--rights-confirmed "<plan de Flow, fecha>"]`
Copia sin renombrar a `projects/<id>/assets/flow/`; lo ya recibido no se reprocesa (mismo contenido con otro nombre = uso alterno). Mide proporción/resolución vs perfil, fps, duración, decodificación, negros, congelados, audio, duplicados cercanos y color; genera hojas de contactos en `assets/flow/_review/`. Alertas de formato: no se recorta del otro formato; regenerar en 9:16/16:9.

## Derechos (los confirma el usuario, una vez por proyecto)
Condiciones oficiales ya consultadas y registradas: **`licencias_flow.md`** (no repetir la consulta salvo cambio de ToS, plan o región). La declaración del usuario sobre su plan Google AI Pro está registrada ahí.
Pregunta: «¿Tu plan de Flow permite uso comercial? Dime plan y fecha». Sin esa respuesta nada pasa a `LISTO`. Claude **no** los verifica ni los inventa. Google indica que no reclama la titularidad de lo generado; el uso comercial se rige por sus Términos.

## Revisión visual (obligatoria, la haces tú, Claude)
Mira **cada** hoja de contactos junto a la narración del beat. Checklist: correspondencia exacta con lo narrado · anatomía (manos, rostros, dientes) · texto/logos ilegibles · anacronismos y hechos contradichos · física y movimiento naturales · luz/paleta/estilo coherentes con los planos vecinos (el informe de color solo orienta) · marca de agua visible · personajes artificiales o recurso genérico.
Luego: `nexo_assets.py label <id> --project … --status approved|retouch|rejected --identificacion recreacion|conceptual|ilustrativo --beat b3 [--rights-confirmed "…"] --notes "…"`. No se aprueba sin identificación, beat ni derechos. Lo generado **nunca** es evidencia. `nexo_assets.py report --project …` muestra cobertura por beat, alertas y continuidad.

## Uso en la producción
- **Complemento, no sustituto**: material auténtico (`/nexo-real`), Manim, HyperFrames, Remotion, Three.js y animación propia siguen mandando (`standard.md`). No reemplaces una buena animación aprobada por un clip generado.
- Solo `approved` entran al montaje (`artifacts/asset_manifest.json`). Audio del clip **silenciado**: manda el MP3. Sin recortar proporciones. Las imágenes (Nano Banana) entran por Remotion/HyperFrames o se convierten a clip con FFmpeg; `nexo_assemble.py` espera video.
- Si un clip rechazado deja un hueco, **informa** y pide al usuario el archivo exacto a regenerar (nombre incluido); no lo sustituyas en silencio por una foto con zoom. Máx. 2 variantes por beat: los créditos son suyos.
- **Recreaciones**: rótulo discreto una vez («Recreación», p. ej. con `cloud-x/hf/archivo-nexo-overlays/`) cuando puedan confundirse con evidencia; lo `conceptual`/`ilustrativo` evidente no lleva aviso. Nunca como material histórico (`rigor.md`). `/nexo-publish` usa el registro y la declaración sintética.

## Límites honestos
La herramienta mide archivos; **no** juzga anatomía, hechos ni narrativa (eso es la revisión visual). No verifica derechos. Los videos de Flow llevan SynthID invisible; la marca visible depende de la región/plan del usuario.
