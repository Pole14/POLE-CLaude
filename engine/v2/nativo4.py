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
HOLDS = []   # [(t grabación, s de pausa)] para que la voz y el texto vayan con la imagen
def out_t(r): return INTRO + (r - RS) + sum(d for hr, d in HOLDS if hr <= r)
def rec_t(t):
    if t < INTRO: return RS
    cum = 0.0
    for hr, d in sorted(HOLDS):
        hs = INTRO + (hr - RS) + cum
        if t < hs: return RS + (t - INTRO) - cum
        if t < hs + d: return hr
        cum += d
    return RS + (t - INTRO) - cum
DUR = out_t(RE)

# ---------- voz ----------
voices = []; tl = 0.15
for v in J['voice_lines']:                        # [{at (s grabación o 'intro'), say}]
    p = tts(v['say'])
    if v['at'] == 'intro': t0 = 0.12
    elif v['at'] == 'outro': t0 = max(out_t(RE) + 0.1, tl)
    else:
        t0 = out_t(v['at'])
        if t0 < tl - 0.02 and J.get('sync', True): HOLDS.append((v['at'], tl - t0)); t0 = out_t(v['at'])
        t0 = max(t0, tl)
    voices.append((t0, p)); tl = t0 + adur(p) + 0.08
if HOLDS: print('pausas', [(round(a, 2), round(b, 2)) for a, b in HOLDS])
DUR = out_t(RE); T_OUT = out_t(RE); OUTRO = J.get('outro')
DUR = max(DUR + (OUTRO['dur'] if OUTRO else 0), tl + 0.5)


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


# ---------- estilos de texto (15 dic: variedad viral) ----------
FDIR = '/home/claude/pole-claude/fonts/'
STYLE = J.get('style', 'stroke')
BOXC = {'box_white': ((255, 255, 255, 255), (0, 0, 0), (254, 44, 85)), 'box_black': ((0, 0, 0, 215), (255, 255, 255), (255, 214, 10)),
        'box_red': ((254, 44, 85, 255), (255, 255, 255), (255, 230, 0)), 'box_yellow': ((255, 214, 10, 255), (0, 0, 0), (230, 0, 60)),
        'box_cyan': ((37, 244, 238, 255), (0, 0, 0), (230, 0, 60)), 'box_green': ((61, 220, 110, 255), (0, 0, 0), (255, 255, 255))}
SFONT = {'box_red': FDIR + 'tiktoksans_static/tiktok-sans-latin-800-normal.ttf', 'box_yellow': FDIR + 'tiktoksans_static/tiktok-sans-latin-800-normal.ttf', 'box_cyan': FDIR + 'tiktoksans_static/tiktok-sans-latin-800-normal.ttf', 'box_green': FDIR + 'tiktoksans_static/tiktok-sans-latin-800-normal.ttf', 'box_white': FDIR + 'tiktoksans_static/tiktok-sans-latin-700-normal.ttf', 'box_black': FDIR + 'tiktoksans_static/tiktok-sans-latin-700-normal.ttf',
         'hormozi': FDIR + 'tiktoksans_static/tiktok-sans-latin-800-normal.ttf', 'serif': FDIR + 'InstrumentSerif-Italic.ttf', 'comic': FDIR + 'LuckiestGuy-Regular.ttf', 'comic_w': FDIR + 'LuckiestGuy-Regular.ttf', 'comic_g': FDIR + 'LuckiestGuy-Regular.ttf', 'comic_y': FDIR + 'LuckiestGuy-Regular.ttf'}
def styled(text, size, style=None, maxw=900):
    style = style or STYLE
    if style == 'stroke': return rich(text, size, maxw)
    chk = text.endswith('✅'); t = text.rstrip('✅ ').rstrip()
    if style == 'hormozi' or style.startswith('comic'): t = t.upper()
    toks = [(m[1:-1], m[0]) if m[0] in '*~' else (m, '') for m in re.findall(r'\*[^*]+\*|~[^~]+~|[^*~]+', t)]
    sz = int(size * (1.25 if style == 'serif' else 1.0)); box = style.startswith('box')
    while True:
        f = ImageFont.truetype(SFONT[style], sz); cw = int(sz * 0.85) if chk else 0
        tw = sum(f.getlength(a) for a, _ in toks) + (cw + 12 if chk else 0); padx = int(sz * 0.38) if box else 0
        if tw + 2 * padx <= maxw or sz < 30: break
        sz -= 3
    pad = 40; asc, desc = f.getmetrics(); th = asc + desc; h = th + 2 * pad + (int(sz * 0.3) if box else 0)
    im = Image.new('RGBA', (int(tw) + 2 * pad + 2 * padx, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x = pad + padx; y = pad + (int(sz * 0.15) if box else 0)
    if box:
        bg, base, acc = BOXC[style]
        if style != 'box_black': ImageDraw.Draw(im).rounded_rectangle((pad + 4, pad + 10, im.width - pad + 4, im.height - pad + 10), radius=int(sz * 0.28), fill=(0, 0, 0, 110)); im = im.filter(ImageFilter.GaussianBlur(10)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((pad, pad, im.width - pad, im.height - pad), radius=int(sz * 0.28), fill=bg)
    elif style == 'hormozi': base = (255, 255, 255); acc = ACC
    elif style == 'serif': base = (255, 255, 255); acc = (255, 236, 160)
    elif style == 'comic_w': base = (255, 255, 255); acc = (255, 221, 0)
    elif style == 'comic_g': base = (72, 222, 98); acc = (255, 255, 255)
    else: base = (255, 221, 0); acc = (255, 255, 255)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    for a, k in toks:
        col = acc if k == '*' else base
        if style == 'hormozi':
            sd.text((x + 6, y + 8), a, font=f, fill=(0, 0, 0, 200)); d.text((x, y), a, font=f, fill=col, stroke_width=max(5, sz // 9), stroke_fill='black')
        elif style.startswith('comic'):
            sd.text((x + 7, y + 9), a, font=f, fill=(0, 0, 0, 230), stroke_width=max(5, sz // 9), stroke_fill=(0, 0, 0, 230)); d.text((x, y), a, font=f, fill=col, stroke_width=max(5, sz // 9), stroke_fill='black')
        elif style == 'serif':
            sd.text((x, y + 3), a, font=f, fill=(0, 0, 0, 255), stroke_width=max(8, sz // 5), stroke_fill=(0, 0, 0, 255)); d.text((x, y), a, font=f, fill=col)
        else: d.text((x, y), a, font=f, fill=col)
        if k == '~':
            bb = d.textbbox((x, y), a, font=f); my = (bb[1] + bb[3]) // 2; lw = max(6, sz // 11)
            d.line((x - 4, my, x + f.getlength(a) + 4, my), fill=(254, 44, 85), width=lw)
        x += f.getlength(a)
    if chk: im.alpha_composite(CHK.resize((cw, cw), Image.LANCZOS), (int(x + 12), int(y + (th - cw) / 2)))
    sh = sh.filter(ImageFilter.GaussianBlur(16 if style == 'serif' else 3))
    if style == 'serif': a_ = np.array(sh); a_[:, :, 3] = np.clip(a_[:, :, 3].astype(int) * 2.2, 0, 235).astype(np.uint8); sh = Image.fromarray(a_)
    sh.alpha_composite(im); return sh

def notes_card(lines, w=900):   # nota del iPhone
    F = lambda s, wt=700: ImageFont.truetype(FDIR + f'tiktoksans_static/tiktok-sans-latin-{wt}-normal.ttf', s)
    rows = []
    for _, tx, sz in lines:
        clean = re.sub(r'[*~]', '', tx).rstrip('✅ ').rstrip(); rows.append((clean, max(56, int(sz * 0.72)), tx.endswith('✅')))
    hh = 120 + sum(int(r[1] * 1.35) for r in rows) + 60
    im = Image.new('RGBA', (w + 80, hh + 80), (0, 0, 0, 0)); sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((44, 50, w + 44, hh + 46), 36, fill=(0, 0, 0, 140)); sh = sh.filter(ImageFilter.GaussianBlur(14))
    d = ImageDraw.Draw(sh); d.rounded_rectangle((40, 40, w + 40, hh + 40), 36, fill=(255, 255, 255, 255))
    d.text((80, 62), '‹ Notas', font=F(46, 600), fill=(226, 166, 10))
    y = 160
    for i, (tx, sz, ck) in enumerate(rows):
        f = F(sz, 800 if i == 0 else 600); d.text((80, y), tx, font=f, fill=(20, 20, 20))
        if ck: sh.alpha_composite(CHK.resize((int(sz * 0.9), int(sz * 0.9)), Image.LANCZOS), (int(80 + f.getlength(tx) + 12), int(y + sz * 0.12)))
        y += int(sz * 1.35)
    return sh

def band_img(lines):   # banda blanca arriba tipo post
    F = lambda s: ImageFont.truetype(FDIR + 'tiktoksans_static/tiktok-sans-latin-700-normal.ttf', s)
    txt = [re.sub(r'[*~]', '', tx) for _, tx, _ in lines]; sz = 74
    while max(F(sz).getlength(t) for t in txt) > W - 120 and sz > 30: sz -= 2
    hh = 190 + int(sz * 1.3) * len(txt)
    im = Image.new('RGBA', (W, hh), (255, 255, 255, 255)); d = ImageDraw.Draw(im); y = 150
    for t in txt:
        ck = t.endswith('✅'); t2 = t.rstrip('✅ ').rstrip(); d.text((W / 2, y), t2, font=F(sz), fill=(15, 15, 15), anchor='mt')
        if ck: im.alpha_composite(CHK.resize((sz, sz), Image.LANCZOS), (int(W / 2 + F(sz).getlength(t2) / 2 + 10), int(y + 4)))
        y += int(sz * 1.3)
    return im

def pop(u):  # escala de entrada 0.7 -> 1.08 -> 1.0
    if u >= 1: return 1.0
    return 0.7 + 0.38 * ease(u / 0.6) if u < 0.6 else 1.08 - 0.08 * ease((u - 0.6) / 0.4)

def stack(lines, y0, gap):   # [[t_aparece(out), img]] -> posiciones centradas apiladas
    hs = [im.height - 80 for _, im in lines]; tot = sum(hs) + gap * (len(lines) - 1); y = y0 - tot / 2; pos = []
    for (t0, im), h in zip(lines, hs): pos.append((t0, im, y + h / 2)); y += h + gap
    return pos

# gancho
HMODE = HK.get('mode', 'lines')
if HMODE == 'notes': HKL = [(0.0, notes_card(HK['lines']), HK.get('y', 900))]
elif HMODE == 'band': BAND = band_img(HK['lines']); HKL = []
elif HMODE == 'toggle': HKL = []
else: HKL = stack([(l[0], styled(l[1], l[2], l[3] if len(l) > 3 else HK.get('style'))) for l in HK['lines']], HK.get('y', 820), HK.get('gap', 4))
if HMODE != 'band': BAND = None
# subtítulos apilados (tiempos de grabación)
CAPS = []
for c in J['caps']:
    a = out_t(c['at']); b = out_t(c['until']) if 'until' in c else 999
    ls = [(out_t(lt) if lt != 'start' else a, styled(l[1], l[3] if len(l) > 3 else c.get('size', 92), l[2] if len(l) > 2 else c.get('style'))) for l in c['lines'] for lt in [l[0]]]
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
                if a <= s.n / SFPS <= b:
                    ring = np.concatenate([f[y0:y0+6, x0:x1].reshape(-1, 3), f[y1-6:y1, x0:x1].reshape(-1, 3)])
                    f[y0:y1, x0:x1] = np.median(ring, axis=0).astype(np.uint8)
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

# ---------- formato "interruptor" (refs 16 dic): nieve, interruptor sin/con código, foco, elipse, mano, cierre con ticket ----------
RNG = np.random.default_rng(7)
FLK = [(RNG.uniform(0, W), RNG.uniform(0, H), RNG.uniform(60, 170), RNG.uniform(2, 6), RNG.uniform(0, 6.28)) for _ in range(150)]
def snow(fr, t):
    for x0, y0, sp, r, ph in FLK:
        y = (y0 + sp * t) % H; x = (x0 + 18 * np.sin(t * 1.3 + ph)) % W
        cv2.circle(fr, (int(x), int(y)), int(r), (255, 255, 255), -1, cv2.LINE_AA)
def bg_still(rt, dim):
    f = warp(Src().get(rt), 1.0, W / 2, H / 2); f = cv2.GaussianBlur(f, (0, 0), 18); return (f * (1 - dim)).astype(np.uint8)
RED = (254, 44, 85)
def toggle_img(u):   # u 0 = apagado, 1 = encendido
    w, h = 300, 160; im = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = tuple(int(a + (b - a) * u) for a, b in zip((95, 95, 100), RED))
    d.rounded_rectangle((20, 20, 20 + w, 20 + h), h // 2, fill=c + (255,))
    kx = 20 + 12 + (w - h) * u; d.ellipse((kx, 32, kx + h - 24, 20 + h - 12), fill=(255, 255, 255, 255)); return im
def ticket_img(code):
    F = ImageFont.truetype(FDIR + 'tiktoksans_static/tiktok-sans-latin-800-normal.ttf', 120); f2 = ImageFont.truetype(FDIR + 'tiktoksans_static/tiktok-sans-latin-800-normal.ttf', 34)
    tw = int(F.getlength(code)); w, h = tw + 120, 220; im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 10, 10 + w, 10 + h), 34, fill=(18, 18, 22, 240))
    for x in range(30, w - 10, 34): d.line((10 + x, 14, 10 + x + 18, 14), fill=RED, width=6); d.line((10 + x, 6 + h, 10 + x + 18, 6 + h), fill=RED, width=6)
    for y in range(30, h - 10, 34): d.line((14, 10 + y, 14, 10 + y + 18), fill=RED, width=6); d.line((6 + w, 10 + y, 6 + w, 10 + y + 18), fill=RED, width=6)
    d.text((10 + w / 2, 52), 'CÓDIGO' if J.get('lang', 'es') == 'es' else 'CODE', font=f2, fill=RED, anchor='mm'); d.text((10 + w / 2, 140), code, font=F, fill='white', anchor='mm'); return im
HAND = Image.open(os.path.join(D, '..', 'emo', 'tap_hand.png')).convert('RGBA') if os.path.exists(os.path.join(D, '..', 'emo', 'tap_hand.png')) else None
TG = None
COVER = None
if HMODE == 'toggle':
    TBG = bg_still(HK.get('bg_at', RS), HK.get('dim', 0.55))
    TOFF = styled(HK['title_off'], 96, 'hormozi'); TON = styled(HK['title_on'], 96, 'hormozi')
    PB = styled(HK['before'], 200, 'hormozi'); PA = styled('*' + HK['after'] + '*', 200, 'hormozi'); CODE = styled(HK['code'], 92, 'hormozi')
    EXTRA = [(d_, styled(tx, sz, 'hormozi')) for d_, tx, sz in HK.get('extra', [])]
    TG = True
    COVER = None
    if HK.get('cover'):   # portada: logo de Hacoo arriba + fotos de producto abajo, visibles desde el fotograma 0
        def ccard(path, w, h, bw=10):
            im = Image.open(path).convert('RGB'); sc = max(w / im.width, h / im.height); im = im.resize((int(im.width * sc) + 1, int(im.height * sc) + 1), Image.LANCZOS)
            x = (im.width - w) // 2; y = (im.height - h) // 2; im = im.crop((x, y, x + w, y + h))
            o = Image.new('RGBA', (w + 2 * bw + 12, h + 2 * bw + 22), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
            d.rounded_rectangle((6, 16, w + 2 * bw + 6, h + 2 * bw + 16), 30, fill=(8, 18, 50, 255))
            d.rounded_rectangle((6, 6, w + 2 * bw + 6, h + 2 * bw + 6), 30, fill=(16, 34, 92, 255))
            d.rounded_rectangle((11, 11, w + 2 * bw + 1, h + 2 * bw + 1), 26, fill=(255, 255, 255, 255))
            m = Image.new('L', (w, h)); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 20, fill=255)
            o.paste(im, (6 + bw, 6 + bw), m); return o
        CV = D + 'cover/'
        COVER = (ccard(CV + 'hacoo_logo.png', 190, 190), [ccard(CV + f, 190, 270) for f in ('p1.jpg', 'p2.jpg', 'p3.jpg')])
if OUTRO:
    OBG = bg_still(OUTRO.get('bg_at', RE), 0.55); OTK = ticket_img(OUTRO['code'])
    OL = [(d_, styled(tx, sz, 'hormozi')) for d_, tx, sz in OUTRO.get('lines', [])]
MARKS = J.get('marks', [])
def to_scr(x, y, z, cx, cy, fy):
    tx = min(0, max(W - z * W, W / 2 - z * cx)); ty = min(0, max(H - z * H, fy - z * cy))
    return z * S * x + tx, z * S * y + ty - z * OY, z * S
def draw_marks(fr, t):
    rt = rec_t(t); z, cx, cy, fy = cam(t)
    for m in MARKS:
        a, b = m['t']
        if not (a <= rt < b): continue
        u = (rt - a)
        if m['kind'] == 'spot':
            x0, y0, s_ = to_scr(m['box'][0], m['box'][1], z, cx, cy, fy); x1, y1, _ = to_scr(m['box'][2], m['box'][3], z, cx, cy, fy)
            k = min(1, u / 0.25); dark = (fr * (1 - 0.6 * k)).astype(np.uint8)
            ys, ye, xs, xe = max(0, int(y0)), min(H, int(y1)), max(0, int(x0)), min(W, int(x1))
            dark[ys:ye, xs:xe] = fr[ys:ye, xs:xe]; fr[:] = dark
        elif m['kind'] == 'ellipse':
            x0, y0, _ = to_scr(m['box'][0], m['box'][1], z, cx, cy, fy); x1, y1, _ = to_scr(m['box'][2], m['box'][3], z, cx, cy, fy)
            ang = int(360 * min(1, u / 0.35)); c = (int((x0 + x1) / 2), int((y0 + y1) / 2)); ax = (int((x1 - x0) / 2 + 26), int((y1 - y0) / 2 + 22))
            cv2.ellipse(fr, c, ax, 0, -90, -90 + ang, (85, 44, 254), 9, cv2.LINE_AA)
        elif m['kind'] == 'rect':   # rectángulo rojo que se dibuja en 0,3 s
            x0, y0, _ = to_scr(m['box'][0], m['box'][1], z, cx, cy, fy); x1, y1, _ = to_scr(m['box'][2], m['box'][3], z, cx, cy, fy)
            x0, x1 = max(8, x0), min(W - 8, x1); k = min(1, u / 0.3)
            pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]; per = 2 * ((x1 - x0) + (y1 - y0)); left = per * k; path = [pts[0]]
            for p0, p1 in zip(pts, pts[1:]):
                L = max(1e-3, abs(p1[0] - p0[0]) + abs(p1[1] - p0[1]))
                if left >= L: path.append(p1); left -= L
                else: path.append((p0[0] + (p1[0] - p0[0]) * left / L, p0[1] + (p1[1] - p0[1]) * left / L)); break
            cv2.polylines(fr, [np.int32(path)], False, (40, 30, 235), 10, cv2.LINE_AA)
        elif m['kind'] == 'hand' and HAND is not None:
            x, y, _ = to_scr(m['pos'][0], m['pos'][1], z, cx, cy, fy); sc = 1.0 - 0.18 * max(0, np.sin(min(1, u / 0.5) * np.pi))
            hd = HAND.resize((170, 170), Image.LANCZOS); overlay(fr, hd, x + 60, y + 70, sc, min(1, u * 5))

p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', tmp + '/a.wav',
                      '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-profile:v', 'high', '-b:v', '16M', '-minrate', '12M', '-maxrate', '20M', '-bufsize', '24M', '-g', '120', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', '-c:a', 'aac', '-b:a', '320k', '-shortest', OUT], stdin=subprocess.PIPE)
for n in range(int(DUR * FPS)):
    t = n / FPS
    if t < INTRO and TG:   # interruptor sin código -> con código sobre fondo desenfocado con nieve
        fr = TBG.copy(); snow(fr, t); sw = HK.get('t_sw', 2.3); u = min(1, max(0, (t - sw) / 0.28)); u = ease(u)
        y0 = HK.get('y', 560)
        p0 = lambda x: 0.75 + 0.25 * pop(min(1, max(0, x)))
        if COVER:
            overlay(fr, COVER[0], W / 2, 300, p0(t / 0.3))
            for i, (cx, rot) in enumerate([(300, 6), (540, 0), (780, -6)]):
                ci = COVER[1][i].rotate(rot, resample=Image.BICUBIC, expand=True); overlay(fr, ci, cx, 1265 + (0 if i == 1 else 20), p0((t - 0.08 * i) / 0.3))
        overlay(fr, TON if t >= sw else TOFF, W / 2, y0, (p0(t / 0.25) if COVER else pop(min(1, t / 0.25))) if t < sw else pop(min(1, (t - sw) / 0.2)))
        overlay(fr, toggle_img(u), W / 2, y0 + 170, 1.0 + 0.08 * np.sin(u * np.pi))
        if 0.5 <= t < sw + 0.05: overlay(fr, PB, W / 2, y0 + 360, pop(min(1, (t - 0.5) / 0.22)))
        if t >= sw + 0.12: overlay(fr, PA, W / 2, y0 + 360, pop(min(1, (t - sw - 0.12) / 0.22)))
        if t >= sw + 0.45: overlay(fr, CODE, W / 2, y0 + 490, pop(min(1, (t - sw - 0.45) / 0.22)))
        for d_, im in EXTRA:
            if t >= sw + d_: overlay(fr, im, W / 2, y0 + 600 + 100 * EXTRA.index((d_, im)), pop(min(1, (t - sw - d_) / 0.22)))
        if t > INTRO - 0.1: k = (t - (INTRO - 0.1)) / 0.1; fr = cv2.addWeighted(fr, 1 - k * 0.6, np.full_like(fr, 255), k * 0.6, 0)
    elif OUTRO and t >= T_OUT:   # cierre: ticket con el código + llamada a la acción, con nieve
        to = t - T_OUT; fr = OBG.copy(); snow(fr, t)
        overlay(fr, OTK, W / 2, OUTRO.get('y', 700), pop(min(1, to / 0.25)))
        for i, (d_, im) in enumerate(OL):
            if to >= d_: overlay(fr, im, W / 2, OUTRO.get('y', 700) + 190 + 95 * i, pop(min(1, (to - d_) / 0.22)))
    elif t < INTRO:   # gancho: resultado real en vivo, oscurecido, con título grande que entra línea a línea
        z0, cx0, cy0 = HK['open_zoom']; z = z0 + 0.03 * t / INTRO
        fr = warp(SH.get(HK['open_at'] + t), z, *to_out(cx0, cy0))
        fr = (fr * (1 - HK.get('dim', 0.5))).astype(np.uint8)
        for t0, im, y in HKL:
            if t >= t0: u = (t - t0) / 0.22; overlay(fr, im, W / 2, y, pop(u), min(1, u * 3))
        if HK.get('flash', True) and t > INTRO - 0.1:   # corte con flash corto
            k = (t - (INTRO - 0.1)) / 0.1; fr = cv2.addWeighted(fr, 1 - k * 0.6, np.full_like(fr, 255), k * 0.6, 0)
    else:
        fr = warp(SM.get(min(RE, rec_t(t))), *cam(t))
        if HK.get('flash', True) and t < INTRO + 0.12: k = 1 - (t - INTRO) / 0.12; fr = cv2.addWeighted(fr, 1 - k * 0.6, np.full_like(fr, 255), k * 0.6, 0)
        draw_marks(fr, t)
        for a, b, pos in CAPS:
            if a <= t < b:
                for t0, im, y in pos:
                    if t >= t0: u = (t - t0) / 0.2; overlay(fr, im, W / 2, y, pop(u), min(1, u * 3))
    if SEO is not None: overlay(fr, SEO, W / 2, 440 if (TG and COVER and t < INTRO) else J.get('seo_y', 300), 1.0, 0.92)
    if BAND is not None: overlay(fr, BAND, W / 2, BAND.height / 2)
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print('ok', OUT, round(DUR, 1))
