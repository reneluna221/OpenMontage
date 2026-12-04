set -e
cd /home/user/OpenMontage/projects/corea-nacion-partida/work
printf "file 'c1_video.mp4'\nfile 'c2_video.mp4'\nfile 'c3_video.mp4'\nfile 'c4_video.mp4'\n" > fin_list.txt
ffmpeg -v error -y -f concat -safe 0 -i fin_list.txt -c copy fin_video_raw.mp4
for i in 1 2 3 4; do echo "file 'audio/c$i.wav'"; done > fin_alist.txt
ffmpeg -v error -y -f concat -safe 0 -i fin_alist.txt -c copy fin_audio_raw.wav
J=$(ffmpeg -hide_banner -i fin_audio_raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$J" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -f concat -safe 0 -i fin_list.txt -i fin_audio_raw.wav -map 0:v -map 1:a \
 -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,alimiter=limit=0.89" \
 -c:v libx264 -crf 21 -preset medium -pix_fmt yuv420p -profile:v high -r 30 -c:a aac -b:a 192k -ar 48000 -movflags +faststart ../entrega/COREA_UNA_NACION_PARTIDA_1080p.mp4
ls -la ../entrega
