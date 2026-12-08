cd /home/user/OpenMontage/projects/imperio-apuestas/work/full
/root/.venvs/nexo-manim/bin/python runparts.py > parts2b.log 2>&1
ffmpeg -v error -y -f concat -safe 0 -i parts2/all.txt -i audio/master_audio_v2.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 18 -maxrate 7000k -bufsize 14000k -pix_fmt yuv420p -threads 2 -c:a aac -b:a 320k -movflags +faststart -shortest /home/user/OpenMontage/projects/imperio-apuestas/entregables/EL_NEGOCIO_QUE_SIEMPRE_GANA_MASTER_V2.mp4 > mux_master.log 2>&1 &
ffmpeg -v error -y -f concat -safe 0 -i parts2/all.txt -i audio/master_audio_v2.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 22 -maxrate 2600k -bufsize 5200k -pix_fmt yuv420p -threads 2 -c:a aac -b:a 192k -movflags +faststart -shortest /home/user/OpenMontage/projects/imperio-apuestas/entregables/EL_NEGOCIO_QUE_SIEMPRE_GANA_V2_1080p_descarga.mp4 > mux_dl.log 2>&1
wait
echo DONE > finish2.done
