# Rigor documental, licencias y divulgación

- **Hechos y cifras:** verifica contra la fuente primaria antes de entregar; anota la fuente en el registro. Lo no verificado se marca como tal en el informe (y no se presenta como dato firme).
- **Licencias compatibles con monetización:** CC0, dominio público, CC BY (con crédito), CC BY-SA (con crédito; los derivados de la propia imagen heredan la licencia), propias/sintetizadas. **Excluir** NC, EULA restrictivos y recursos sin licencia verificable. Pexels/Pixabay solo con licencia verificada a mano (sus sitios bloquean clientes automáticos).
- **Registro de recursos** por proyecto (`REGISTRO_RECURSOS.md`): recurso · uso · autor · fuente/URL · fecha · licencia. Herramientas: `cloud-x/out/sfx_used.json`, `cloud-x/out/polyhaven_used.json`, `cloud-x/CREDITS.md`.
- **Recreaciones:** no se presentan como material histórico. Identifica **discretamente** (una vez, breve, p. ej. «Recreación») las recreaciones realistas que puedan confundirse con evidencia; **no** pongas avisos repetidos de «IA» en animaciones claramente conceptuales. Las fotos de otro lugar/época se rotulan por lo que son (p. ej. «Pekín · 1984»).
- **Contenido sintético:** prepara la declaración de la plataforma cuando proceda (descripción de qué es animación/recreación generada por código) en `publish/declaracion_sintetica.md`.
- **Voz:** solo los MP3 que entrega el usuario. No configurar APIs de voz ni regenerar sin autorización.
- **Publicación:** nunca automática. Siempre queda a decisión del usuario (`/nexo-publish` prepara el paquete, no sube nada).
- **Referencias de otros creadores:** se estudian principios (acción, ritmo, cámara, montaje); no se copian recursos, historias ni identidad.
- **Recursos generativos de Flow:** procedencia obligatoria (modelo, prompt, beat, fecha) en `REGISTRO_RECURSOS.md` y `publish/declaracion_sintetica.md` (los genera `nexo_assets.py`). Nunca evidencia; identificación `recreacion`/`conceptual`/`ilustrativo`. Derechos comerciales: titularidad y uso según los Términos de Google, que revisa el usuario (no verificado por Nexo). Detalle en `flow.md`.
