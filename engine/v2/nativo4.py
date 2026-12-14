"""Nativo 4 (14 dic, retención): gancho grande desde el segundo 0 sobre el resultado + subtítulos grandes apilados con palabra clave en color.
Base: Nativo 3 (14 dic): checkout real a pantalla completa con edición tipo CapCut hecha a mano.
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
tmp = '/tmp/nat4_' + J['id']; os.makedirs(tmp, exist_ok=True)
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
HK = J['hook']; INTRO = HK['dur']                 # gancho sobre el resultado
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


# ---------- texto enriquecido: *acento* (amarillo con brillo), ~tachado~, ✅ al final ----------
import re
ACC = tuple(J.get('accent', [255, 214, 10]))
def rich(text, size, maxw=880):
    chk = text.endswith('✅'); t = text.rstrip('✅ ').rstrip()
    toks = [(m[1:-1], m[0]) if m[0] in '*~' else (m, '') for m in re.findall(r'\*[^*]+\*|~[^~]+~|[^*~]+', t)]
    sz = size
    while True:
        f = ImageFont.truetype(TTF, sz); cw = int(sz * 0.92) if chk else 0
        tw = sum(f.getlength(a) for a, _ in toks) + (cw + 10 if chk else 0)
        if tw <= maxw or sz < 30: break
        sz -= 3
    pad = 40; h = int(sz * 1.3) + 2 * pad
    im = Image.new('RGBA', (int(tw) + 2 * pad, h), (0, 0, 0, 0)); glow = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(im); g = ImageDraw.Draw(glow); x = pad; y = pad; sw = max(4, sz // 10)
    for a, k in toks:
        col = ACC if k == '*' else (255, 255, 255)
        if k == '*': g.text((x, y), a, font=f, fill=ACC + (255,), stroke_width=sw + 6, stroke_fill=ACC + (255,))
        d.text((x, y), a, font=f, fill=col, stroke_width=sw, stroke_fill='black')
        if k == '~':
            bb = d.textbbox((x, y), a, font=f); my = (bb[1] + bb[3]) // 2; th = max(6, sz // 11)
            d.line((x - 4, my, x + f.getlength(a) + 4, my), fill='black', width=th + 6); d.line((x - 4, my, x + f.getlength(a) + 4, my), fill=(255, 45, 85), width=th)
        x += f.getlength(a)
    if chk: im.alpha_composite(CHK.resize((cw, cw), Image.LANCZOS), (int(x + 10), int(y + sz * 0.12)))
    glow = glow.filter(ImageFilter.GaussianBlur(14)); ga = np.array(glow); ga[:, :, 3] = (ga[:, :, 3] * 0.75).astype(np.uint8)
    out = Image.fromarray(ga); out.alpha_composite(im); return out

def pop(u):  # escala de entrada 0.7 -> 1.08 -> 1.0
    if u >= 1: return 1.0
    return 0.7 + 0.38 * ease(u / 0.6) if u < 0.6 else 1.08 - 0.08 * ease((u - 0.6) / 0.4)

def stack(lines, y0, gap):   # [[t_aparece(out), img]] -> posiciones centradas apiladas
    hs = [im.height - 80 for _, im in lines]; tot = sum(hs) + gap * (len(lines) - 1); y = y0 - tot / 2; pos = []
    for (t0, im), h in zip(lines, hs): pos.append((t0, im, y + h / 2)); y += h + gap
    return pos

# gancho
HKL = stack([(d, rich(tx, sz)) for d, tx, sz in HK['lines']], HK.get('y', 820), HK.get('gap', 4))
# subtítulos apilados (tiempos de grabación)
CAPS = []
for c in J['caps']:
    a = out_t(c['at']); b = out_t(c['until']) if 'until' in c else 999
    ls = [(out_t(lt) if lt != 'start' else a, rich(tx, c.get('size', 92))) for lt, tx in c['lines']]
    CAPS.append((a, b, stack(ls, c.get('y', 1400), c.get('gap', 0))))
SEO = rich(J['seo'], 40) if J.get('seo') else None

# ---------- cámara (keyframes en s de grabación) ----------
S = W / 1180; OY = J.get('crop_y', 150)
def to_out(x, y): return x * S, y * S - OY
FY = J.get('focus_y', H / 2)
KF = [(0.0, 1.0, W / 2, H / 2, FY)] + [(out_t(k['at']), k['z'], *to_out(k['cx'], k['cy']), k.get('fy', FY)) for k in J.get('zooms', [])]
def ease(u): u = max(0, min(1, u)); return u * u * u * (u * (u * 6 - 15) + 10)
def cam(t):
    prev = KF[0]
    for k in KF[1:]:
        if t < k[0]: break
        prev = k
    nxt = next((k for k in KF if k[0] > prev[0]), None); dur = J.get('zoom_dur', 0.55)
    if nxt and t > nxt[0] - dur:
        u = ease((t - nxt[0] + dur) / dur); return [prev[i] + (nxt[i] - prev[i]) * u for i in (1, 2, 3, 4)]
    return prev[1], prev[2], prev[3], prev[4]
BLUR = [(b['t'][0], b['t'][1], b['box']) for b in J.get('blur', [])]

# ---------- audio ----------
run('-f', 'lavfi', '-t', f'{DUR + 0.5:.2f}', '-i', 'anullsrc=r=48000:cl=stereo', tmp + '/sil.wav')
ins = ['-i', tmp + '/sil.wav']; fl = []
for k, (t0, p) in enumerate(voices):
    run('-i', p, '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '48000', '-ac', '2', f'{tmp}/v{k}.wav')
    ins += ['-i', f'{tmp}/v{k}.wav']; fl.append(f'[{k + 1}:a]adelay={int(t0 * 1000)}:all=1[d{k}]')
fl.append('[0:a]' + ''.join(f'[d{k}]' for k in range(len(voices))) + f'amix=inputs={len(voices) + 1}:normalize=0:duration=first[o]')
run(*ins, '-filter_complex', ';'.join(fl), '-map', '[o]', '-t', f'{DUR:.2f}', tmp + '/a.wav')

# ---------- vídeo ----------
class Src:   # lectura secuencial a resolución completa (sin caché JPEG ni doble reescalado)
    def __init__(s): s.c = cv2.VideoCapture(D + J['rec']); s.n = -1; s.f = None
    def get(s, rt):
        i = max(0, min(NREC - 1, int(round(rt * SFPS))))
        if i < s.n: s.c.set(cv2.CAP_PROP_POS_FRAMES, i); s.n = i - 1
        while s.n < i:
            ok, f = s.c.read(); s.n += 1
            if not ok: break
            for a, b, (x0, y0, x1, y1) in BLUR:
                if a <= s.n / SFPS <= b: f[y0:y1, x0:x1] = cv2.GaussianBlur(f[y0:y1, x0:x1], (0, 0), 28)
            s.f = f
        return s.f
SH, SM = Src(), Src()
def warp(src, z, cx, cy, fy=None):
    fy = FY if fy is None else fy   # fuente 1180x2556 -> salida 1080x1920 en un solo remuestreo
    tx = min(0, max(W - z * W, W / 2 - z * cx)); ty = min(0, max(H - z * H, fy - z * cy))
    M = np.float32([[z * S, 0, tx], [0, z * S, ty - z * OY]])
    return cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
def overlay(fr, im, cx, cy, sc=1.0, alpha=1.0):
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BICUBIC)
    a = np.array(im); al = a[:, :, 3:4] / 255.0 * alpha
    x0 = int(cx - im.width / 2); y0 = int(cy - im.height / 2)
    ys, xs = max(0, y0), max(0, x0); ye, xe = min(H, y0 + im.height), min(W, x0 + im.width)
    if ye <= ys or xe <= xs: return
    sub = a[ys - y0:ye - y0, xs - x0:xe - x0]; sal = al[ys - y0:ye - y0, xs - x0:xe - x0]
    fr[ys:ye, xs:xe] = (fr[ys:ye, xs:xe] * (1 - sal) + sub[:, :, 2::-1] * sal).astype(np.uint8)
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', tmp + '/a.wav',
                      '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-profile:v', 'high', '-b:v', '16M', '-minrate', '12M', '-maxrate', '20M', '-bufsize', '24M', '-g', '120', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', '-c:a', 'aac', '-b:a', '320k', '-shortest', OUT], stdin=subprocess.PIPE)
for n in range(int(DUR * FPS)):
    t = n / FPS
    if t < INTRO:   # gancho: resultado real en vivo, oscurecido, con título grande que entra línea a línea
        z0, cx0, cy0 = HK['open_zoom']; z = z0 + 0.03 * t / INTRO
        fr = warp(SH.get(HK['open_at'] + t), z, *to_out(cx0, cy0))
        fr = (fr * (1 - HK.get('dim', 0.5))).astype(np.uint8)
        for t0, im, y in HKL:
            if t >= t0: u = (t - t0) / 0.22; overlay(fr, im, W / 2, y, pop(u), min(1, u * 3))
        if t > INTRO - 0.1:   # corte con flash corto
            k = (t - (INTRO - 0.1)) / 0.1; fr = cv2.addWeighted(fr, 1 - k * 0.6, np.full_like(fr, 255), k * 0.6, 0)
    else:
        fr = warp(SM.get(min(RE, rec_t(t))), *cam(t))
        if t < INTRO + 0.12: k = 1 - (t - INTRO) / 0.12; fr = cv2.addWeighted(fr, 1 - k * 0.6, np.full_like(fr, 255), k * 0.6, 0)
        for a, b, pos in CAPS:
            if a <= t < b:
                for t0, im, y in pos:
                    if t >= t0: u = (t - t0) / 0.2; overlay(fr, im, W / 2, y, pop(u), min(1, u * 3))
    if SEO is not None: overlay(fr, SEO, W / 2, J.get('seo_y', 300), 1.0, 0.92)
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print('ok', OUT, round(DUR, 1))
