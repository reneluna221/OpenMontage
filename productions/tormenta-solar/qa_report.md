# Reporte QA · La tormenta solar (Archivo Nexo)

**Entrega:** `out/LA_TORMENTA_SOLAR_1080x1920.mp4` · 1080×1920 · 30 fps · H.264 yuv420p (rango limitado) · AAC 256 k · faststart · 59,324 s (= MP3). Narración SHA-256 `c7cb8e09…f27d1` (intacta; solo ganancia final).

## Medido
- `nexo_qc.py … short --lint`: formato OK · negros ≥0,3 s: 0 · planos congelados ≥2,5 s: 0 · audio −14,3 LUFS integrado, pico −1,3 dBFS, LRA 2,8 LU, silencios ≥2 s: 0.
- Duración de video 59,333 s vs. audio 59,324 s (≤1 fotograma).
- Mezcla (RMS): voz −17,7 dBFS en activo; música −33,4; ambientes −31,5; efectos −35,3 (la voz domina; música y ambiente con ducking bajo la voz).
- Recortes en cortes (tiras de 3 fotogramas en 6 empalmes): sin fotogramas fragmentados ni parpadeos involuntarios; transiciones: destello solar→telégrafo, fundido desde negro a STEREO, blanco→simulación.
## Revisado (perceptual)
- Hojas de contactos cada 2,5 s y fotogramas clave (gancho, apagón, Sol, chispas/fuego, cadena de infraestructura, CME/magnetosfera/tierra/órbita, STEREO, ENLIL, cierre, portada). Márgenes: rótulos dentro de y 140–1540 (revisión visual; no se ejecutó un validador de texto con Chromium).
- Sincronía por construcción con los tiempos de la narración (blackout 3,45 s «sin electricidad»; «El Sol» 10,86 s; «chispas» 17,3 / «incendios» 18,0 s; impacto magnético 28,4 s; «julio de 2012» 35,7–44,5 s; «trayectoria» 44,9 s; «suerte» 47,8 s; «civilización» 58,1 s).
## No comprobado
- **Audio no escuchado** (sin dispositivo de audio): equilibrio, naturalidad del ducking y nivel de efectos solo medidos, no oídos.
- Sincronía voz–imagen fina (<100 ms); tiempos de palabra de faster-whisper small son aproximados (huecos ≈1–2 s entre «1859,» y «una»).
- NOAA y USGS **no se pudieron consultar** (403 de la red); cifra de 6 M personas corroborada solo con Hydro-Québec/Astronomy.com (secundaria). 150 M km: dato estándar sin cotejar.
- Licencias NASA SVS: política leída después de la entrega (ver cloud-x/library/nasa_svs/README.md). Derechos de las dos imágenes aportadas: los confirma el usuario.
- Reproducción en Shorts/TikTok/Reels reales; recorte de interfaz móvil.
## Problemas por gravedad
1. (media) Dos imágenes aportadas (ciudad, telégrafo) tienen 768×1376 px: se amplían 1,4–1,9×; se ven suaves en pantalla grande.
2. (baja) 20,35–20,45 s: los primeros 3 fotogramas de la escena de infraestructura muestran poco contenido antes de que entren los iconos.
3. (baja) 25 s continuos sin corte duro (20,35–35,7 s): animación evolutiva (icono nuevo cada ~0,7 s; paneles tierra/órbita); el detector lo marca por falta de cortes.
4. (baja) «6,000,000 / Quebec» ilustrado con una imagen de ciudad que no es Quebec 1989 (rotulada «Imagen ilustrativa»).
5. (baja) Luces de ciudades en la Tierra del cierre son ilustrativas (generadas), no datos de satélite.
**Decisión:** entregar (corregir 1–2 si el usuario lo pide; en 1 requeriría imágenes de mayor resolución).
