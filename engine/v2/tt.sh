#!/bin/bash
# Exportación para TikTok: 1080x1920 a 30 fps, nitidez suave, H.264 High ~12 Mbps (lo que TikTok recomprime mejor)
ffmpeg -v error -y -i "$1" -vf "fps=30,unsharp=5:5:0.45:3:3:0" -c:v libx264 -preset slow -profile:v high -level 4.2 -b:v 12M -maxrate 15M -bufsize 24M -g 60 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -ar 44100 -movflags +faststart "$2"
