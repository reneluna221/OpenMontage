# Procedencia de los recursos de la prueba integrada (NEXO_STUDIO2_DEMO)

Fuente de los medios: paquete `HAWAII_004_PROYECTO_OPENMONTAGE.zip` del repositorio `archivo-nexo` (ver su `SOURCES_AND_LICENSES.md`, verificado por el equipo el 25-nov-2026). Esta prueba **no volvió a descargar nada** (coste incremental $0 MXN).

| Recurso | Autor / fuente | Licencia | Uso en la prueba |
|---|---|---|---|
| `waikiki-2018.mp4` (0–4,33 s) | Sgt Devin Vandesype (Canadian Forces) / DVIDS / U.S. 3rd Fleet, «Aerial video of Oʻahu», julio 2018, https://www.dvidshub.net/video/611977/aerial-video-oahu | Dominio público según DVIDS (condiciones: https://www.dvidshub.net/about/copyright); el aviso «no implica respaldo del DoW» va en créditos | Metraje de **archivo** (julio 2018, no del 13-ene-2018): rotulado como tal. Reescala/corrección de color. |
| `cafe-movil.mp4` (3,17 s) | cottonbro studio / Pexels, https://www.pexels.com/video/a-person-using-a-smartphone-to-check-their-phone-5075206/ | Licencia Pexels (uso comercial, sin atribución obligatoria) | Imagen **ilustrativa**, rotulada. Corrección de color. |
| Stems `01_ambientes`, `02_musica_original`, `03_vibracion_telefono` | Archivo Nexo, síntesis propia (`build_sound.py` del paquete) | Propia | Reutilizados; mezcla y foley nuevos en `audio_demo.py`. |
| Foley (38 clics, golpe grave) | Archivo Nexo, síntesis en `audio_demo.py` | Propia | Sincronizado con el contador. |
| Gráfico «38 minutos» | Archivo Nexo (`manim/treinta_y_ocho.py`). Horas 08:07 y 08:45 HST del 13-ene-2018 | Propia; datos: informe FCC DOC-350119A1, pp. 13-14 | Rotulado con su fuente. |
| Rótulos HyperFrames | Archivo Nexo (`hf/index.html`) | Propia | Fecha/lugar, aviso de imagen ilustrativa, fuente, lema. |
| Fuentes | Manrope (OFL, `cloud-x/fonts/`), Inter (OFL) | OFL | Tipografía de todo el montaje. |

Narración: **ninguna**. No existe locución aprobada y `ELEVENLABS_API_KEY` no está vinculada en esta instancia; no se generó voz ni se gastó cuota. La prueba es una cama sonora sin voz.
