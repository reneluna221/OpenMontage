# QC de mezcla y sincronía — ALERTA GLOBAL 001 (medido con FFmpeg, 2026-12-05)
| Medición | Resultado |
|---|---|
| Formato | H.264 yuv420p 1080×1920 30 fps · AAC 192 kb/s · faststart · video 157,667 s / audio 157,666 s · ambos inician en 0,000 |
| Mezcla final | −14,5 LUFS integrado · pico real −1,2 dBFS · LRA 3,1 LU (perfil −14 ±1, pico ≤ −1 dBFS: cumple) |
| Voz (MP3 original) | −19,5 LUFS · pico −0,9 dBFS (antes de la ganancia común de masterización; sin EQ ni procesado) |
| Música (−13 dB) | −30,3 LUFS sin ducking · −37,5 LUFS con ducking bajo la voz (≈ 18 dB por debajo de la voz mientras habla) |
| Efectos (−9 dB) | −29,6 LUFS · pico −9,9 dBFS (≈ 9 dB bajo el pico de la voz) |
| Equilibrio | La voz domina; música y efectos quedan por debajo y la música cede bajo la voz |
| Sincronía escena↔transcripción | 25 marcas de escena comparadas con las palabras del MP3 (transcripción faster-whisper): iguales a ±0,02 s salvo 3 tarjetas de hipótesis que entran hasta 0,4 s antes de la palabra clave, al inicio de la frase; cotejo visual de fotogramas del MP4 final en 37,6 s, 56,8 s y 126,9 s |
| No comprobado | Escucha humana de la mezcla; la transcripción es automática (no hay guion original para cotejarla) |
