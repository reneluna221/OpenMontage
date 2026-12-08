# Registro histórico de métricas, experimentos y aprendizajes

Ver `skills/nexo/studio3.md` §7. Los datos los aporta el usuario (export de YouTube Studio o captura); este directorio nunca contiene cifras inventadas ni «típicas». Vacío al crearse: se llena con producciones reales.
Ventanas comparables: **24 h · 48 h · 7 d · 28 d**. Cada fila declara `format` (short/documental), `window` y, si se conoce, `video_duration_s`; los resúmenes separan por formato, ventana y duración y no mezclan antigüedades.
`avg_pct_viewed` no tiene tope (repeticiones en Shorts); `subs_net` y `subs_per_1000_views` admiten negativos; el resto de porcentajes va de 0 a 100; vacío = dato no disponible (nunca 0 por defecto).
Comandos: `python3 cloud-x/tools/nexo_learn.py validate` · `summary [--format F] [--window W]` · `video --video-id X` · `add-metric` · `add-experiment` · `add-learning`.
