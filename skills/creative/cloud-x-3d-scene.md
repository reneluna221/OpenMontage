# Cloud X · escena 3D en la nube (Three.js + Chromium headless + FFmpeg)

Úsalo cuando la historia pida una **acción 3D**, un **macro** o un **cambio de escala** (maquinaria, objetos desensamblados, laboratorios, recreaciones) y no baste una foto 2.5D ni un isométrico. Guía de uso: `docs/archivo-nexo-cloud-x.md`. Ejemplo completo: `cloud-x/scenes/industrial_test/`.

1. Define los tiempos en `timeline.json` (cortes, eventos de sonido) y construye `scene.js` con `window.renderAt(t)` determinista (sin `Math.random`/`Date`).
2. Cada plano responde a lo que se explica: acción legible en primer plano → macro del punto de contacto → apertura que muestra la consecuencia.
3. Mueve piezas con IK o trayectorias por palabras clave de tiempo; sincroniza el efecto de sonido con el instante de contacto.
4. Prueba fotogramas clave (`--test`) a tamaño de celular antes del render completo.
5. Registra recursos y licencias en `cloud-x/CREDITS.md`; identifica discretamente las recreaciones.

**No es el estilo por defecto.** Three.js es una capacidad adicional: úsalo solo cuando la acción 3D, el macro o el cambio de escala lo justifiquen. La escena `industrial_test` es la referencia aprobada.
