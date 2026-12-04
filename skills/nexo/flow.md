# Recursos generativos de Google Flow (flujo manual del usuario)

Decisión 2026-12-04: **el usuario genera** imágenes (Nano Banana) y videos (Veo) en su cuenta de Google Flow con los prompts que prepara ChatGPT, igual que los MP3 de ElevenLabs. Claude **no** se conecta a Flow, no usa MCP/servidores/gflow-cli ni pide credenciales. Claude recibe, analiza, valida, clasifica e incorpora. Este archivo es la fuente única: los comandos solo lo citan.

## Qué le pides al usuario (por beat)
Tras `beats.md`, entrega una **tabla de pedido** para que ChatGPT redacte los prompts. Solo los beats donde lo generativo aporta algo que el material auténtico no puede dar (recreaciones realistas de escenarios históricos, fenómenos naturales o espaciales, movimiento y luz cinematográficos). Máx. 2 variantes por beat (los créditos son del usuario).

| beat | qué debe verse (acción, verbo) | tipo | formato | duración | nombre de archivo esperado | identificación |
|---|---|---|---|---|---|---|

Formato: 9:16 en SHORT, 16:9 en DOCUMENTARY (nunca recortar del otro). Video: clips cortos (≈4–8 s). Imagen para i2v: genérala primero y úsala como fotograma inicial en Flow.

## Convención de nombres (se conservan siempre tal cual)
`<proyecto>_C<cap>_B<beat>_<tipo>-<modelo>_v<n>.<ext>` → `tenochtitlan_C01_B03_veo_v2.mp4`, `luna_B07_nano_v1.png`. El nombre enlaza archivo ↔ beat (`B03`) ↔ capítulo (`C01`) ↔ modelo (`veo`/`nano`). Opcional pero recomendado: `prompts.csv` (separador `;` o `,`) con columnas `archivo;beat;modelo;prompt;identificacion` (`identificacion`: `recreacion` | `conceptual` | `ilustrativo`). Sin esos datos, la herramienta marca alertas de procedencia.

## Recepción (automática) — `/nexo-assets`
`python3 cloud-x/tools/nexo_assets.py ingest <carpeta> --project projects/<id> --profile short|documentary [--prompts prompts.csv]`
- Copia sin renombrar a `projects/<id>/assets/flow/`, calcula SHA-256 (**caché**: lo ya recibido no se reprocesa; el mismo contenido con otro nombre queda como uso alterno).
- Mide: resolución/proporción vs perfil, fps, duración, decodificación, negros, congelados, audio, duplicados cercanos, color.
- Genera hojas de contactos en `assets/flow/_review/` y el estado en `assets/flow/flow_import.json`.
- Deriva `artifacts/asset_manifest.json` (esquema OpenMontage, solo **aprobados**), la sección «Flow» de `REGISTRO_RECURSOS.md` y `publish/declaracion_sintetica.md`.

## Revisión visual (obligatoria, la haces tú, Claude)
Mira **cada** hoja de contactos y la narración del beat. Checklist: correspondencia exacta con lo narrado · anatomía (manos, rostros, dientes, extremidades) · texto/letras ilegibles o logos · anacronismos y hechos contradichos · física y movimiento naturales · luz/paleta/estilo coherentes con los planos vecinos (continuidad; el informe de color solo orienta) · marca de agua visible · personajes artificiales o recurso genérico.
Después: `nexo_assets.py label <id> --project … --status approved|retouch|rejected --identificacion recreacion|conceptual|ilustrativo --beat B## --notes "…"`. No se aprueba sin identificación ni beat. Lo generado **nunca** se clasifica como evidencia.

## Uso en la producción
- **Complemento, no sustituto**: material auténtico, HyperFrames, Manim, Remotion, Three.js y animación propia siguen mandando (`standard.md`). No cambies una buena animación aprobada por un clip generado.
- Solo `approved` entran al montaje (lee `artifacts/asset_manifest.json`). Audio del clip **silenciado** (`-an`): manda el MP3. Sin recortar proporciones; no estires. Si un clip rechazado deja un hueco, **informa**: no lo sustituyas en silencio por una foto con zoom.
- **Recreaciones**: rótulo discreto una vez («Recreación», p. ej. con `cloud-x/hf/archivo-nexo-overlays/`) cuando puedan confundirse con evidencia; `conceptual`/`ilustrativo` evidentes no llevan aviso. Nunca presentarlas como material histórico (`rigor.md`).
- Registro y declaración sintética salen de la herramienta; `/nexo-publish` los usa.

## Límites honestos
La herramienta mide archivos; **no** juzga anatomía, hechos ni narrativa (eso es la revisión visual). No verifica derechos comerciales: Google indica que no reclama la titularidad de lo generado, pero el uso comercial se rige por sus Términos (el usuario es el titular de la cuenta). Los videos de Flow llevan SynthID invisible; la marca visible depende de la región/plan del usuario.
