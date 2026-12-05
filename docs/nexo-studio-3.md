# Archivo Nexo Studio 3.0

Evolución **editorial y metodológica** de Studio 2.0 / Cloud X (infraestructura sin cambios; coste incremental $0 MXN; sin dependencias nuevas).

| Qué | Dónde |
|---|---|
| Contrato maestro (texto íntegro, fuente de autoridad) | `skills/nexo/contrato-studio3.md` |
| Aplicación operativa y reconciliaciones con decisiones previas | `skills/nexo/studio3.md` |
| Registro histórico: métricas, experimentos, aprendizajes | `skills/nexo/learning/` + `python3 cloud-x/tools/nexo_learn.py validate|summary|add-*` |
| QC de fotogramas fragmentados/flashes/duración = MP3 (incidente MH370) | `python3 cloud-x/qa/nexo_frames.py <mp4> --audio <mp3>` |
| Decisiones persistentes | `skills/nexo/decisions.md` (2026-12-05) |
| Comandos | los 18 `/nexo-*` terminan con un párrafo «Studio 3.0» que remite a `studio3.md` |

## Limitación declarada: biblioteca de sonido CC0 (`mp_sfx.py`)
Depende del repositorio externo fijado `anveai-motion-pack` (`cloud-x/ext/external.lock`, descarga con `bash cloud-x/ext/fetch.sh`: fetch de un commit exacto, solo lectura, sin credenciales ni ejecución de sus scripts). En la sesión de Studio 3.0 **no se descargó**: los repositorios externos quedan fuera del alcance de GitHub concedido a esa sesión (solo `archivo-nexo` y `OpenMontage`). `nexo_check.sh` lo informa como `N/D` (no disponible), no como PASS ni como FAIL. No bloquea producciones: `nexo_bootstrap.sh` intenta la descarga en sesiones con acceso y el sonido propio por síntesis (`cloud-x/audio/*.py`) sigue disponible. Para recuperar la biblioteca: ejecutar `bash cloud-x/ext/fetch.sh` donde haya acceso.

Verificación: `bash cloud-x/nexo_check.sh` (incluye comprobaciones de Studio 3.0). Lo no demostrable con datos reales (retención, CTR) queda como hipótesis hasta que el usuario aporte métricas de YouTube Studio.
