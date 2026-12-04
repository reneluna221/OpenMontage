# OpenMontage renemonster01

Edición 0.1.0 de OpenMontage para el flujo de Archivo Nexo. Incluye las herramientas nativas de OpenMontage, el tablero Backlot y la conexión local con Claude Code.

## Herramientas incluidas

Instálalas con `python -m pip install -r requirements-renemonster01.txt` en el entorno de OpenMontage. Si usas Claude Code, instala también `requirements-claude.txt` y abre `claude` desde la raíz. El diagnóstico del servidor MCP muestra el nombre de la edición y qué herramientas están disponibles.

- **`image_cutout`** crea un PNG transparente a partir de una foto local. Úsalo para separar un personaje, un objeto o el primer plano y animarlo como una capa independiente en Remotion. Usa Python 3.11 o posterior. La primera ejecución descarga aproximadamente 4.6 MB del modelo `u2netp`. El recorte se ejecuta en la CPU. Revisa manos, bordes y pelo al componer. [rembg](https://github.com/danielgatis/rembg) · [U²-Net](https://github.com/xuebinqin/U-2-Net)
- **`shot_similarity`** compara imágenes fijas usando dos huellas visuales. Acepta una lista ordenada de imágenes o el JSON de montaje de Archivo Nexo y devuelve pares, distancias y tiempos para revisión. También puedes muestrear un video con `frame_sampler` y pasar esas imágenes a la herramienta. El informe es una ayuda editorial. Un parecido depende del umbral y del encuadre. [ImageHash](https://github.com/JohannesBuchner/imagehash)

En Claude Code puedes probar este flujo con el proyecto importado.

> /openmontage hawaii-004 Busca las recreaciones de los planos en el guion. Separa una figura del fondo con `image_cutout` y revisa el PNG. Prepara una prueba corta donde figura y fondo se muevan por separado para acompañar la narración. Usa `shot_similarity` en las imágenes de la prueba y revisa los pares sugeridos. Exporta el fragmento y abre Backlot.

En la prueba de Hawái, `image_cutout` separó las figuras de una recreación familiar. Con el umbral de 8, `shot_similarity` revisó 88 imágenes fijas del montaje V3 y devolvió cero pares candidatos. Los otros 18 cortes eran de video. La prueba también detectó una copia de la misma imagen después de reducir su resolución y comprimirla de nuevo.

## Herramientas de GitHub que complementan la edición

| Herramienta | Uso en Archivo Nexo | Forma de incorporarla |
|---|---|---|
| Motion Canvas | Aprender anticipación y ritmo, hacer mapas, cronologías y secuencias explicativas con previsualización. | Taller de animación separado. Exportar una pieza y montarla en OpenMontage. [Repositorio](https://github.com/motion-canvas/motion-canvas) |
| LosslessCut | Revisar y seleccionar trozos de entrevistas, tomas de archivo y grabaciones largas. | Aplicación de escritorio para seleccionar material. Usar el corte preciso de OpenMontage cuando importe el fotograma exacto. [Repositorio](https://github.com/mifi/lossless-cut) |
| gifski | Convertir una animación corta de texto o mapa a GIF para compartir. | Ejecutable opcional que recibe la secuencia de PNG exportada con FFmpeg. Licencia AGPL-3.0 o posterior. [Repositorio](https://github.com/ImageOptim/gifski) |
| OpenTimelineIO | Intercambiar cortes, duraciones y referencias de medios con otros editores. | Exportador aparte cuando haga falta entregar el montaje editable en otro programa. Revisar la compatibilidad de efectos, capas y retiming en el editor de destino. [Repositorio](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) |
| whisper.cpp | Transcribir entrevistas y localizar frases en una computadora con recursos limitados. | Alternativa opcional para CPU. OpenMontage ya tiene `transcriber`, con marcas de tiempo y alineación opcional. [Repositorio](https://github.com/ggml-org/whisper.cpp) |

Para gráficos que permanecen en el proyecto, las piezas de React se pueden animar con Remotion y las composiciones HTML/CSS con HyperFrames y GSAP. OpenMontage también trae `scene_detect` con PySceneDetect opcional, y flujos de imágenes y video con ComfyUI para equipos con GPU. Los modelos de generación tienen condiciones de uso y requisitos de hardware propios. [Capacidades de OpenMontage](../README_es.md)

La edición conserva la licencia AGPL-3.0 y las atribuciones del proyecto. Las herramientas opcionales se instalan desde sus paquetes. Los pesos de modelos tienen condiciones propias. [Licencia del motor](../LICENSE)
