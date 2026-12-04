#!/usr/bin/env bash
# Extrae los medios fuente de la prueba (metraje real con procedencia + stems de audio propios) del paquete Hawái 004 del repositorio archivo-nexo.
# uso: bash fetch_media.sh /ruta/a/HAWAII_004_PROYECTO_OPENMONTAGE.zip
set -euo pipefail; cd "$(dirname "$0")"; mkdir -p media; t=$(mktemp -d); unzip -oq "$1" -d "$t"
cp "$t"/hawaii-004/public/{waikiki-2018,cafe-movil}.mp4 media/; cp "$t"/hawaii-004/assets/audio/0{1_ambientes,2_musica_original,3_vibracion_telefono}.wav media/; rm -rf "$t"; ls media
