#!/bin/bash
# Codificación final para subir a TikTok con la máxima calidad: 1080x1920, H.264 High, 60 fps, ~16 Mbps, AAC 320k 48 kHz, BT.709, faststart.
# Uso: ./enc.sh entrada.mp4 salida.mp4
ffmpeg -v error -y -i "$1" -vf "scale=1080:1920:flags=lanczos,format=yuv420p" -r 60 \
  -c:v libx264 -preset slow -profile:v high -level:v 4.2 -b:v 16M -minrate 12M -maxrate 20M -bufsize 24M -g 120 -keyint_min 60 -sc_threshold 0 \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -c:a aac -b:a 320k -ar 48000 -ac 2 -movflags +faststart "$2"
