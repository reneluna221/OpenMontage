# Informe QA — master (Medido / Revisado / No comprobado)
## Medido
- MP4 H.264 1920×1080 30 fps + AAC 320 kb/s, 1394.70 s (23:14.7), 781 MB, faststart. Voz 1390.665 s + 4.0 s de cierre con lema.
- Sonoridad integrada −14.0 LUFS, LRA 2.7 LU, pico real −1.0 dBFS.
- 209 planos; 0 avisos de clip corto; sin fotogramas negros no intencionales (cierre con fundido).
- `nexo_qc.py documentary`: alertas «congelado» (23) solo en gráficos explicativos que mantienen un estado mientras la voz continúa (p. ej. 1049.6 s, 8 s); alerta de ritmo de 47 s sin corte = secuencia animada de la moneda (cambia elementos cada 2–4 s).
## Revisado (hojas de contactos, 1 fotograma/10 s + fotogramas puntuales)
- Texto cortado corregido (gráfica de edades). Contraste de rótulos y miniaturas.
- Piloto aprobado reutilizado sin el texto «50 %»; la cifra aparece en la explicación del bloque 2.
## No comprobado
- Escucha humana completa (mezcla, ducking, volumen de ambientes); sincronía fina voz–imagen en cada plano.
- Marcas visibles menores en clips de Flow, parecidos con personas reales, camisetas (revisión humana).
- Cifras marcadas «P» en FACT_CHECK.md (UKGC porcentajes/periodo, Flutter 991 M, AGA, ENCODAT, OMS) contra documento primario.
- «recuperarlo perdido» (b3, 731 s): posible lapsus de la voz; se dejó intacto.
