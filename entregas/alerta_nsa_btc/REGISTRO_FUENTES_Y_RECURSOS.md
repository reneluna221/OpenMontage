# ARCHIVO NEXO · ALERTA GLOBAL 001: NSA, IA y Bitcoin — Registro de fuentes y recursos
Producción: 2026-12-05 · Perfil NEXO SHORT 1080×1920 · 30 fps · 157,667 s (duración del MP3 de narración: 157,649 s; redondeo a fotograma).

## 1. Fuentes documentales y estado de verificación
| # | Fuente | Qué respalda | Estado de acceso desde Nexo |
|---|---|---|---|
| 1 | NSA, comunicado sobre la transición inmediata a criptografía poscuántica (nsa.gov, art. 4662430) | La NSA recomendó acelerar la transición a la criptografía poscuántica | **No accesible** (Access Denied). Hecho aportado y contrastado por el usuario; se atribuye a la NSA, sin citas literales |
| 2 | OpenAI, «Joint statement on transition to post-quantum cryptography», 2 dic 2026 (openai.com) | Ocho empresas (Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle) apoyan la guía del Gobierno de EE. UU. de migrar a los algoritmos PQC del NIST y acelerar la migración | **Leída directamente** |
| 3 | CoinDesk, 4 dic 2026 (coindesk.com) | Movimiento de 3.400 BTC (≈183 M USD) de recompensas de minería antiguas | **No accesible** (HTTP 429). Hecho aportado y contrastado por el usuario; se atribuye a CoinDesk/Arkham |
| 4 | Crypto Briefing, «Arkham: 3,400 bitcoin moves after 16 years» | Información complementaria de las transferencias | No consultada (host no permitido); hecho aportado por el usuario |
| 5 | Reuters, 3 dic 2026 | Contexto del impacto de las advertencias | No consultada; **no se usó ningún dato de mercado** |
| 6 | Publicación original de Arkham en X | Origen de los datos | No comprobada (el usuario ya lo indicó) |

Hechos usados en pantalla (contrastados por el usuario): NSA recomienda acelerar la transición · ocho compañías lo respaldan (2 dic) · 3.400 BTC ≈ US$183 M al momento de las transferencias · 68 transferencias de 50 BTC · inactivas más de 16 años · transferencias 3–4 dic · no hay evidencia pública concluyente de que la IA haya vulnerado Bitcoin ni de que las advertencias causaran directamente las transferencias.
Lo que **no** se hizo: no hay direcciones, transacciones, documentos oficiales reproducidos, citas literales, logotipos ni sellos oficiales, ni datos bursátiles. El «comunicado» de la escena 2 es una representación editorial rotulada como tal.

## 2. Fragmentos de la narración: verificación aportada por el usuario (2026-12-05)
El usuario verificó los tres fragmentos con las fuentes siguientes. **Nexo no pudo abrirlas** (NSA: Access Denied; Reuters, AP y TokenPost: hosts fuera de la red permitida; CoinDesk: 429), así que se registran como verificación del usuario, no como lectura directa. El audio original no se modificó y no se añadió texto en pantalla que establezca causalidad.
| Fragmento | Respaldo indicado por el usuario |
|---|---|
| 15,6–28,7 s · empresas de IA comunicaron descubrimientos al Gobierno | Declaración conjunta ONCD, NSA y CISA, 2 dic 2026 (nsa.gov, art. 4662453) · Reuters, 2 dic 2026: «US says AI advances do not pose immediate, widespread threat to encryption» |
| 66,1–74,2 s · minería entre dic 2009 y jun 2010 | CoinDesk, 4 dic 2026 · TokenPost (tokenpost.com/news/investing/68219) |
| 118,5–126,3 s · los avances recientes no representan una amenaza inmediata y generalizada | La misma declaración gubernamental (alcance: los sistemas criptográficos a los que se refiere el comunicado) · AP News (apnews.com/article/1e6abba3256a98cad39f81ef2f42677d) |
Nota de alcance: la narración dice «los avances recientes no representan una amenaza inmediata y generalizada» sin acotar a qué sistemas; el comunicado, según el usuario, lo acota a los sistemas criptográficos que menciona. Frase completa compatible; revisión editorial opcional.
Nota de causalidad: el video no afirma que las advertencias causaran las transferencias; lo presenta como hipótesis y señala que no hay evidencia pública concluyente.
«Casi diecisiete años» (0–5,5 s y 134,7–135,7 s) frente a «más de 16 años»: compatible; en pantalla se muestra «+16 años».

## 3. Recursos visuales, sonoros y tipográficos
| Recurso | Uso | Autor / origen | Licencia |
|---|---|---|---|
| Animaciones de las 12 escenas (`nexo_scenes.py`) | Todo el video | Archivo Nexo, código propio (Pillow/NumPy) | Propia |
| Música atmosférica y efectos (`nexo_audio.py`) | Pista musical y efectos | Síntesis propia (NumPy/SciPy); sin muestras | Propia |
| Manrope Bold | Títulos | The Manrope Project Authors | SIL OFL 1.1 (`cloud-x/fonts/`) |
| Inter | Texto | The Inter Project Authors | SIL OFL 1.1 |
| Narración `narracion.mp3` (SHA-256 `2811714b…b69b8`) | Voz | Entregada por el usuario | Del usuario; sin procesar (solo la ganancia común de masterización) |
| MP4 adjunto `140244954_1796447325965118.mp4` (720×1280, 7,9 s, encoder «Google») | **No incorporado** | Metadatos: solo `encoder=Google`; sin autoría ni condiciones de licencia. Procedencia (Google Flow) y derechos comerciales **no verificables por Nexo** y no confirmados explícitamente por el usuario | Si se confirma que lo generó el usuario en Flow y su plan permite uso comercial, entra como recreación ilustrativa rotulada (requiere un render adicional, que el usuario pidió evitar) |
Herramientas: Archivo Nexo Studio 2.0, `nexo_narration.py`, `nexo_assemble.py` (FFmpeg), `nexo_qc.py`; transcripción local con faster-whisper (modelo `small`). Coste incremental: $0 MXN.

## 4. Decisiones de motor (`decision_log`)
- `render_runtime_selection` · «Motor de escenas»: FFmpeg + animación procedural propia (Pillow/NumPy). Opciones consideradas: Remotion, HyperFrames, Manim, FFmpeg. Elegido por control total de cada fotograma y por coste de render en CPU; Remotion/HyperFrames/Manim no se usaron por no aportar ventaja para estas visualizaciones.
- Red: se añadieron `www.nsa.gov`, `openai.com`, `www.coindesk.com` a la lista permitida del entorno «archivo-nexo» para verificar fuentes (aprobado por el usuario).
