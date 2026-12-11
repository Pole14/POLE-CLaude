"""Formato NATIVO (11 dic): como los que funcionan a la competencia. Grabación real a pantalla completa,
un solo texto estilo TikTok en el centro, recuadro rojo en la casilla y luego en el total. Nada de diseño.
Uso: python3 nativo.py job.json out.mp4
job: rec, lines [l1, l2, ...] (la última puede llevar ✅ al final), text_y, field_box, total_box (en px de la
grabación 1180x2556), t_field [a,b], t_total [a,b], song, song_lufs, speed
"""
import sys, json, subprocess, os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)) + '/'
J = json.load(open(sys.argv[1])); OUT = sys.argv[2]
W, H = 1080, 1920; S = W / 1180; OY = J.get('crop_y', 140)
FD = '/home/claude/pole-claude/fonts/'
f = ImageFont.truetype(FD + 'tiktoksans_static/tiktok-sans-latin-700-normal.ttf', J.get('size', 66))
CHK = Image.open('/home/claude/pole-claude/engine/emo/check.png').convert('RGBA').resize((70, 70), Image.LANCZOS)
tmp = '/tmp/nat_' + J['id']; os.makedirs(tmp, exist_ok=True)
# texto (blanco con contorno negro, como el editor de TikTok)
im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); y = J.get('text_y', 1230)
for k, ln in enumerate(J['lines']):
    chk = ln.endswith('✅'); t = ln.rstrip('✅ ').rstrip()
    tw = f.getlength(t) + (80 if chk else 0); x = (W - tw) / 2
    d.text((x, y), t, font=f, fill='white', stroke_width=7, stroke_fill='black')
    if chk: im.alpha_composite(CHK, (int(x + f.getlength(t) + 10), int(y + 2)))
    y += int(f.size * 1.18)
im.save(tmp + '/txt.png')
def rect(b, name):
    r = Image.new('RGBA', (W, H), (0, 0, 0, 0)); x0, y0, x1, y1 = b
    ImageDraw.Draw(r).rounded_rectangle((x0 * S - 6, y0 * S - OY - 6, x1 * S + 6, y1 * S - OY + 6), 22, outline=(255, 30, 30), width=9)
    r.save(tmp + '/' + name)
rect(J['field_box'], 'f.png'); rect(J['total_box'], 't.png')
sp = J.get('speed', 1.0); a, b = J['t_field']; c, e = J['t_total']
vf = (f"[0:v]setpts=PTS/{sp},scale={W}:-2:flags=lanczos,crop={W}:{H}:0:{OY},fps=60[v0];"
      f"[v0][2:v]overlay=enable='between(t,{a},{b})'[v1];[v1][3:v]overlay=enable='between(t,{c},{e})'[v2];"
      f"[v2][4:v]overlay=enable='gte(t,0)'[v]")
song = J.get('song')
dur = min(J.get('len', 99), float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', D + J['rec']])) - J.get('ss', 0)) / sp
cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(J.get('ss', 0)), '-t', str(J.get('len', 99)), '-i', D + J['rec'], '-ss', str(J.get('song_ss', 0)), '-i', D + '../../music/' + song,
       '-loop', '1', '-i', tmp + '/f.png', '-loop', '1', '-i', tmp + '/t.png', '-loop', '1', '-i', tmp + '/txt.png',
       '-filter_complex', vf + f";[1:a]loudnorm=I={J.get('song_lufs', -20)}:TP=-1.5,afade=t=out:st={dur - 0.6}:d=0.6[a]",
       '-map', '[v]', '-map', '[a]', '-t', f'{dur:.2f}', '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-pix_fmt', 'yuv420p',
       '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', OUT]
subprocess.run(cmd, check=True); print('ok', OUT, round(dur, 1))
