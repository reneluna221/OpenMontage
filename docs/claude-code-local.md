# OpenMontage en Claude Code

Claude Code abre este repositorio local y llama a las herramientas nativas de OpenMontage mediante MCP. El servidor usa la entrada y salida del proceso local. FFmpeg, Remotion y HyperFrames ejecutan el procesamiento en tu ordenador según las dependencias disponibles y la composición elegida. Backlot muestra las herramientas y los resultados del proyecto desde el mismo checkout.

## Activar el motor

Desde la raíz del repositorio, usa tu entorno de Python de OpenMontage. En un checkout nuevo puedes crearlo con `python -m venv .venv` y activarlo con `source .venv/bin/activate` en macOS o Linux, o con `.\.venv\Scripts\Activate.ps1` en Windows PowerShell. Usa `python3` o `py -3` para crear el entorno si ese es el nombre del ejecutable en tu sistema.

En el entorno activo, instala las dependencias necesarias y abre Claude Code.

```sh
python -m pip install -r requirements.txt -r requirements-claude.txt
npm ci --prefix remotion-composer
claude
```

Si el motor ya funciona en ese checkout, basta con instalar `requirements-claude.txt` y abrir `claude`.

En la edición renemonster01, instala `requirements-renemonster01.txt` en el mismo entorno para activar el recorte de fondos y la detección de imágenes parecidas. [Herramientas y ejemplos](renemonster01.md)

En la primera apertura, acepta el servidor `openmontage` de este proyecto y comprueba que esté conectado con `/mcp`. Claude ejecuta el `python` de la terminal. Puedes definir `OPENMONTAGE_PYTHON` con la ruta del intérprete si tu sistema usa `python3` o si abres Claude sin activar el entorno virtual.

## Usar OpenMontage desde el chat

Escribe `/openmontage` seguido del proyecto y la tarea. Puedes pedirle que liste los motores, siga una etapa de producción, prepare un borrador o inspeccione puntos concretos de un video. Los comandos existentes, incluido `/backlot`, funcionan desde el mismo checkout.

| Herramienta MCP | Para qué sirve |
|---|---|
| `openmontage_doctor` | Examina herramientas, motores y catálogo de pipelines. |
| `openmontage_project` | Lee la ficha del proyecto, etapas, checkpoints, artefactos y renders. |
| `openmontage_render_project` | Invoca `video_compose` con `artifacts/edit_decisions.json` y una mezcla opcional. Guarda el MP4 bajo `projects/<id>/renders/`. |
| `video_compose` | Expone el esquema del motor para composiciones, montaje, títulos y codificación. |
| `audio_mixer`, `scene_detect`, `frame_sampler` | Mezclan pistas, detectan cortes y extraen fotogramas con las herramientas nativas. |
| `visual_qa` | Verifica metadatos y niveles de audio. Al solicitar una revisión visual devuelve hasta seis miniaturas a Claude. |

Claude Code usa el servicio de Anthropic para sus respuestas y puede recibir las miniaturas solicitadas para su revisión. Las herramientas MCP de esta integración no llaman a proveedores de generación. Los recursos remotos de una composición y las dependencias que falten en una primera ejecución pueden requerir internet.

## Abrir Archivo Nexo 004

Importa `hawaii-004` desde el repositorio de Archivo Nexo con el comando `local/run_local.py openmontage` de su [guía de instalación](https://github.com/reneluna221/archivo-nexo/blob/hawaii-004-claude-local/README_CLAUDE_LOCAL.md). Una vez dentro de OpenMontage puedes pegar este ejemplo en Claude Code.

> /openmontage hawaii-004 Reexporta el piloto de 18 segundos con `video_compose` y la composición `HawaiiPilot`. Usa la mezcla `assets/audio/05_mezcla_revision.wav` y un archivo nuevo llamado `HAWAII_004_PILOTO_LOCAL.mp4`. Comprueba la duración y el audio. Extrae imágenes de los segundos 2, 9, 13 y 16 y comprueba el aviso en pantalla. Abre el tablero de Backlot cuando termine.

Si ya tienes animaciones, componentes o metraje en el ordenador, dale a Claude la ruta local. Para permitirle abrir una carpeta externa puedes usar `/add-dir` en Claude Code. Puede revisar las dependencias e incorporar los componentes necesarios bajo `projects/<id>/`, donde conserva sus importaciones al renderizar. Mantén originales y credenciales en tu disco.

[Configuración de MCP en Claude Code](https://code.claude.com/docs/en/mcp)
