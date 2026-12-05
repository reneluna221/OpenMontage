#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
ffmpeg -v error -y -i narracion.mp3 -i audio_bed.wav -filter_complex "[0:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur=122.4,asplit=2[v][vk];[1:a]aresample=48000[bed];[bed][vk]sidechaincompress=threshold=0.015:ratio=5:attack=80:release=900:makeup=1[duck];[v][duck]amix=inputs=2:normalize=0:duration=first[m]" -map "[m]" -c:a pcm_s16le out/mix_raw.wav
I=$(ffmpeg -nostats -i out/mix_raw.wav -af ebur128=peak=true -f null - 2>&1 | grep -A12 "Summary" | grep -E "^\s+I:" | awk '{print $2}')
G=$(python3 -c "print(round(-14-($I),2))"); echo "LUFS mezcla=$I → ganancia $G dB"
ffmpeg -v error -y -i out/mix_raw.wav -af "volume=${G}dB,alimiter=limit=0.82:level=disabled" -c:a pcm_s16le out/mix_final.wav
ffmpeg -nostats -i out/mix_final.wav -af ebur128=peak=true -f null - 2>&1 | grep -A12 Summary | grep -E "I:|Peak:"
