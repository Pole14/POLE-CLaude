"""Nativo 3 (14 dic): checkout real a pantalla completa con edición tipo CapCut hecha a mano.
- Intro SEO: barra de búsqueda que escribe la búsqueda y "toca" buscar (1,3 s) sobre el primer frame desenfocado.
- Grabación real a 60 fps, con zooms suaves por keyframes (casilla al teclear, total al aplicar, tarjeta del cupón).
- Textos estilo TikTok (blanco con contorno) que cambian por tramo, con pop al entrar.
- Voz por tramo, frase natural, sin deletrear códigos. Sin música (la pone Pol).
- Desenfoque de zonas sensibles (fotos de producto con marcas) por tramos de tiempo.
Uso: python3 nativo3.py job.json out.mp4   (tiempos del job en segundos de la GRABACIÓN)
"""
import sys, json, os, subprocess, hashlib, math, urllib.request
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)) + '/'
J = json.load(open(sys.argv[1])); OUT = sys.argv[2]
W, H, FPS = 1080, 1920, 60
FD = '/home/claude/pole-claude/fonts/'
TTF = FD + 'tiktoksans_static/tiktok-sans-latin-700-normal.ttf'
CHK = Image.open('/home/claude/pole-claude/engine/emo/check.png').convert('RGBA').resize((66, 66), Image.LANCZOS)
tmp = '/tmp/nat3_' + J['id']; os.makedirs(tmp, exist_ok=True)
run = lambda *c: subprocess.run(['ffmpeg', '-v', 'error', '-y', *c], check=True)
def adur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))
def tts(text):
    os.makedirs(D + 'vo_cache', exist_ok=True)
    p = D + 'vo_cache/' + hashlib.md5((text + J.get('voice', '') + str(J.get('vspeed', 1.06))).encode()).hexdigest() + '.mp3'
    if not os.path.exists(p):
        k = open(os.environ['EL_KEY_FILE']).read().strip()
        body = json.dumps({"text": text, "model_id": "eleven_multilingual_v2", "voice_settings": {"stability": 0.4, "similarity_boost": 0.8, "style": 0.35, "speed": J.get('vspeed', 1.06)}}).encode()
        r = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{J.get('voice', 'TX3LPaxmHKxFdv7VOQHJ')}", data=body, headers={'xi-api-key': k, 'Content-Type': 'application/json'})
        data = urllib.request.urlopen(r).read(); open(p, 'wb').write(data)
    return p

# ---------- tiempos ----------
INTRO = J.get('intro', 1.3)                      # barra de búsqueda
RS, RE = J.get('rec_in', 0.0), J.get('rec_out', 99)
cap = cv2.VideoCapture(D + J['rec']); SFPS = cap.get(5); NREC = int(cap.get(7)); RE = min(RE, NREC / SFPS)
def rec_t(t): return RS + max(0, t - INTRO)          # tiempo de salida -> tiempo de grabación
def out_t(r): return INTRO + (r - RS)                # tiempo de grabación -> salida
DUR = out_t(RE)

# ---------- voz ----------
voices = []; tl = 0.15
for v in J['voice_lines']:                        # [{at (s grabación o 'intro'), say}]
    p = tts(v['say']); t0 = 0.12 if v['at'] == 'intro' else max(out_t(v['at']), tl); voices.append((t0, p)); tl = t0 + adur(p) + 0.08
DUR = max(DUR, tl + 0.5)

# ---------- textos ----------
def text_img(lines, size):
    f0 = ImageFont.truetype(TTF, size); lh = int(size * 1.2)
    im = Image.new('RGBA', (W, lh * len(lines) + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(im); y = 8
    for ln in lines:
        chk = ln.endswith('✅'); t = ln.rstrip('✅ ').rstrip(); f = f0
        while f.getlength(t) + (76 if chk else 0) > W - 90: f = ImageFont.truetype(TTF, f.size - 3)
        tw = f.getlength(t) + (76 if chk else 0); x = (W - tw) / 2
        d.text((x, y), t, font=f, fill='white', stroke_width=max(4, size // 11), stroke_fill='black')
        if chk: im.alpha_composite(CHK, (int(x + f.getlength(t) + 10), int(y + size * 0.06)))
        y += lh
    return im
TX = [(out_t(s['at']) if s['at'] != 'intro_end' else INTRO, out_t(s['until']) if 'until' in s else DUR, text_img(s['lines'], s.get('size', 70)), s.get('y', J.get('text_y', 960))) for s in J['texts']]

# ---------- cámara (keyframes en s de grabación) ----------
S = W / 1180; OY = J.get('crop_y', 150)
def to_out(x, y): return x * S, y * S - OY
KF = [(0.0, 1.0, W / 2, H / 2)] + [(out_t(k['at']), k['z'], *to_out(k['cx'], k['cy'])) for k in J.get('zooms', [])]
def ease(u): u = max(0, min(1, u)); return u * u * u * (u * (u * 6 - 15) + 10)   # smootherstep, como las curvas de CapCut
def cam(t):
    prev = KF[0]
    for k in KF[1:]:
        if t < k[0]: break
        prev = k
    nxt = next((k for k in KF if k[0] > prev[0]), None)
    dur = J.get('zoom_dur', 0.55)
    if nxt and t > nxt[0] - dur:
        u = ease((t - nxt[0] + dur) / dur); return [prev[i] + (nxt[i] - prev[i]) * u for i in (1, 2, 3)]
    return prev[1], prev[2], prev[3]

# ---------- desenfoques (s de grabación, px de grabación) ----------
BLUR = [(b['t'][0], b['t'][1], b['box']) for b in J.get('blur', [])]

# ---------- intro: barra de búsqueda ----------
FS = ImageFont.truetype(TTF, 46); FSB = ImageFont.truetype(FD + 'tiktoksans_static/tiktok-sans-latin-600-normal.ttf', 44)
QUERY = J.get('query', 'código hacoo')
def search_bar(t):
    n = min(len(QUERY), int(max(0, t - 0.15) / (INTRO * 0.62 / len(QUERY))))
    im = Image.new('RGBA', (W, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((40, 40, W - 210, 140), 22, fill=(255, 255, 255, 245))
    cx = 70; d.ellipse((cx, 70, cx + 34, 104), outline=(120, 120, 120), width=5); d.line((cx + 30, 100, cx + 44, 114), fill=(120, 120, 120), width=5)
    txt = QUERY[:n]; d.text((130, 90), txt, font=FS, fill=(20, 20, 20), anchor='lm')
    if int(t * 3) % 2 == 0 or n < len(QUERY): x = 130 + FS.getlength(txt) + 4; d.line((x, 66, x, 114), fill=(254, 44, 85), width=4)
    press = t > INTRO * 0.82
    d.text((W - 115, 90), J.get('search_word', 'Buscar'), font=FSB, fill=(254, 44, 85) if not press else (200, 30, 60), anchor='mm')
    return im

# ---------- audio ----------
run('-f', 'lavfi', '-t', f'{DUR + 0.5:.2f}', '-i', 'anullsrc=r=48000:cl=stereo', tmp + '/sil.wav')
ins = ['-i', tmp + '/sil.wav']; fl = []
for k, (t0, p) in enumerate(voices):
    run('-i', p, '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '48000', '-ac', '2', f'{tmp}/v{k}.wav')
    ins += ['-i', f'{tmp}/v{k}.wav']; fl.append(f'[{k + 1}:a]adelay={int(t0 * 1000)}:all=1[d{k}]')
fl.append('[0:a]' + ''.join(f'[d{k}]' for k in range(len(voices))) + f'amix=inputs={len(voices) + 1}:normalize=0:duration=first[o]')
run(*ins, '-filter_complex', ';'.join(fl), '-map', '[o]', '-t', f'{DUR:.2f}', tmp + '/a.wav')

# ---------- vídeo ----------
frames = {}
def rec_frame(rt):
    i = max(0, min(NREC - 1, int(round(rt * SFPS))))
    if i not in frames:
        while len(frames) <= i:
            ok, f = cap.read(); n = len(frames)
            if not ok: frames[n] = frames[n - 1]; continue
            for a, b, (x0, y0, x1, y1) in BLUR:
                if a <= n / SFPS <= b: f[y0:y1, x0:x1] = cv2.GaussianBlur(f[y0:y1, x0:x1], (0, 0), 28)
            sc = cv2.resize(f, (W, int(f.shape[0] * W / f.shape[1])), interpolation=cv2.INTER_AREA)[OY:OY + H]
            frames[n] = cv2.imencode('.jpg', sc, [cv2.IMWRITE_JPEG_QUALITY, 96])[1]
    return cv2.imdecode(frames[i], 1)
def overlay(fr, im, cx, cy, sc=1.0, alpha=1.0):
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BICUBIC)
    a = np.array(im); al = a[:, :, 3:4] / 255.0 * alpha
    x0 = int(cx - im.width / 2); y0 = int(cy - im.height / 2)
    ys, xs = max(0, y0), max(0, x0); ye, xe = min(H, y0 + im.height), min(W, x0 + im.width)
    if ye <= ys or xe <= xs: return
    sub = a[ys - y0:ye - y0, xs - x0:xe - x0]; sal = al[ys - y0:ye - y0, xs - x0:xe - x0]
    fr[ys:ye, xs:xe] = (fr[ys:ye, xs:xe] * (1 - sal) + sub[:, :, 2::-1] * sal).astype(np.uint8)
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', tmp + '/a.wav',
                      '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '320k', '-shortest', OUT], stdin=subprocess.PIPE)
BLUR0 = None
MODE = J.get('intro_mode', 'search')
TXI = [(0, INTRO, text_img(s['lines'], s.get('size', 70)), s.get('y', 960)) for s in J.get('intro_texts', [])]
for n in range(int(DUR * FPS)):
    t = n / FPS
    if t < INTRO:
        if BLUR0 is None: BLUR0 = cv2.GaussianBlur(rec_frame(RS), (0, 0), 22)
        if MODE == 'result':                       # apertura con el resultado (grabación en vivo desde open_at) y corte al inicio
            fr = rec_frame(J['open_at'] + t).copy(); z, cx, cy = J['open_zoom'][0], *to_out(*J['open_zoom'][1:])
            z = z + 0.03 * t / INTRO
            M = np.float32([[z, 0, W / 2 - z * cx], [0, z, H / 2 - z * cy]]); M[0, 2] = min(0, max(W - z * W, M[0, 2])); M[1, 2] = min(0, max(H - z * H, M[1, 2]))
            fr = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            for a, b, im, ty in TXI:
                u = min(1, t / 0.2); overlay(fr, im, W / 2, ty, 0.85 + 0.15 * ease(u), min(1, u * 3))
            p.stdin.write(fr.tobytes()); continue
        fr = (BLUR0 * 0.62).astype(np.uint8)
        u = min(1, t / 0.18); overlay(fr, search_bar(t), W / 2, 560, 0.92 + 0.08 * u, u)
        if t > INTRO - 0.12: fr = cv2.addWeighted(fr, max(0, (INTRO - t) / 0.12), rec_frame(RS), 1 - max(0, (INTRO - t) / 0.12), 0)
    else:
        fr = rec_frame(min(RE, rec_t(t))).copy()
        z, cx, cy = cam(t)
        M = np.float32([[z, 0, W / 2 - z * cx], [0, z, H / 2 - z * cy]]); M[0, 2] = min(0, max(W - z * W, M[0, 2])); M[1, 2] = min(0, max(H - z * H, M[1, 2]))
        fr = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        for a, b, im, ty in TX:
            if a <= t < b:
                u = (t - a) / 0.2
                sc = 1.0 if u >= 1 else (0.8 + 0.28 * math.sin(min(1, u) * math.pi * 0.62) / math.sin(math.pi * 0.62)) if u < 0.62 else 1.08 - 0.08 * (u - 0.62) / 0.38
                overlay(fr, im, W / 2, ty, sc, min(1, u * 3))
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print('ok', OUT, round(DUR, 1))
