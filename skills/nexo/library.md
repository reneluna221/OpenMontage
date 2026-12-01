# Biblioteca creativa reutilizable

Principios: no programar cada recurso desde cero; no descargar bibliotecas completas; incorporar solo con utilidad real y verificable; registrar fuente, versión y licencia (`cloud-x/CREDITS.md`, `ext/external.lock`).

## Disponible hoy
- **Escena aprobada** `cloud-x/scenes/industrial_test/` (nave, brazo con IK, pallet, escáner, caja, cámara macro→conjunto, post-proceso): base de maquinaria/ensamble. Extraer piezas a `cloud-x/lib/` **cuando una producción real las reutilice**, no antes.
- **Superposiciones de marca** `cloud-x/hf/archivo-nexo-overlays/` (rótulo de dato, título cinético, tarjeta final; alfa).
- **Sonidos CC0** (356, ANVEAI) con `cloud-x/audio/mp_sfx.py`; síntesis propia en `cloud-x/audio/*.py`.
- **Activos 3D CC0** de Idea-to-3D (ciudad, coches, personajes Kenney, RobotExpressive, kit espacial); modelos Khronos revisados (CC0/CC-BY); Poly Haven (HDRI, texturas, modelos).
- **Plantillas de escena:** Idea-to-3D (personajes/ciudad/cámara dirigida), Cinematic 3D Video (reveal/turntable/fly-through), What If Video Kit (fenómenos).
- **Animación 2D y puppets** del repo (`ink-theater`, pipelines `animation`/`character-animation`).
- Tipografías Manrope e Inter (OFL) en `cloud-x/fonts/`.

## Por construir progresivamente (cuando una producción lo pida)
Personajes y movimientos propios (esperando recursos Quaternius del usuario) · escenarios históricos y contemporáneos · habitaciones/oficinas/laboratorios · vehículos y objetos tecnológicos · animaciones científicas · transformaciones y transiciones reutilizables · música cinematográfica propia.

## Cómo incorporar un recurso
1. Necesidad concreta de un beat. 2. Licencia verificada (compatible con monetización). 3. Descarga selectiva (un archivo o carpeta, nunca el repositorio entero). 4. Registro de fuente/versión/licencia. 5. Si se reutiliza en una segunda producción, promoverlo a `cloud-x/lib/` con nota de uso.
