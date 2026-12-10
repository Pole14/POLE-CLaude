"""Interactivo con la grabación REAL (10 dic 2026). Uso: python3 infog7.py job.json out.mp4
El tecleo del código, el botón y el total salen de nuestra grabación (recortada a la casilla + totales).
Cada job elige 'style' (noche, limpio, amarillo, papel): fondo, tipografía, subtítulos y tarjetas distintos.
Marcas del guion: [tk] empieza a teclear, [t6] toca solicitar, [res] total nuevo, [t9] cierre.
"""
import sys, json, math, re, base64, subprocess, urllib.request, os
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 60
D = os.path.dirname(os.path.abspath(__file__)) + '/'
FD = '/home/claude/pole-claude/fonts/'
EMD = '/home/claude/pole-claude/engine/emo/'
J = json.load(open(sys.argv[1])); OUT = sys.argv[2]
def fnt(n, s): return ImageFont.truetype(FD + n, s)
TT = lambda s: fnt('tiktoksans_static/tiktok-sans-latin-800-normal.ttf', s)

STY = {
    'noche':    dict(bg=(14, 14, 20), txt=(255, 255, 255), acc=(255, 214, 10), sub=(160, 160, 175), title=lambda s: TT(s), serif=lambda s: fnt('InstrumentSerif-Italic.ttf', int(s * 1.15)), card='glow', red=(255, 59, 59)),
    'limpio':   dict(bg=(246, 246, 248), txt=(17, 17, 17), acc=(235, 38, 45), sub=(120, 120, 128), title=lambda s: fnt('Montserrat-900.ttf', s), serif=None, card='soft', red=(235, 38, 45)),
    'amarillo': dict(bg=(255, 212, 0), txt=(12, 12, 12), acc=(255, 255, 255), sub=(60, 50, 0), title=lambda s: fnt('ArchivoBlack-Regular.ttf', s), serif=None, card='hard', red=(230, 30, 40)),
    'papel':    dict(bg=(242, 233, 219), txt=(20, 20, 20), acc=(255, 112, 24), sub=(110, 100, 90), title=lambda s: fnt('Anton-Regular.ttf', int(s * 1.15)), serif=None, card='hard', red=(232, 40, 45)),
}[J.get('style', 'noche')]
TXT, ACC, RED = STY['txt'], STY['acc'], STY['red']

# ---------- voz ----------
marks = {}; words = []
for tok in J['script'].split():
    while tok.startswith('['):
        m = tok[1:tok.index(']')]; marks[m] = len(words); tok = tok[tok.index(']') + 1:]
    if tok: words.append(tok)
wav = D + J['id'] + '.mp3'; ali = D + J['id'] + '_ali.json'
if not os.path.exists(ali):
    k = open(os.environ['EL_KEY_FILE']).read().strip()
    body = json.dumps({"text": ' '.join(words), "model_id": "eleven_multilingual_v2", "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.35, "speed": J.get('speed', 1.08)}}).encode()
    r = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{J.get('voice', 'TX3LPaxmHKxFdv7VOQHJ')}/with-timestamps", data=body, headers={'xi-api-key': k, 'Content-Type': 'application/json'})
    res = json.load(urllib.request.urlopen(r))
    open(wav, 'wb').write(base64.b64decode(res['audio_base64'])); json.dump(res['alignment'], open(ali, 'w'))
A = json.load(open(ali)); WT = []; i = 0
ch, st, en = A['characters'], A['character_start_times_seconds'], A['character_end_times_seconds']
for w in words:
    while i < len(ch) and ch[i] == ' ': i += 1
    s = st[i]; i += len(w); WT.append((s, en[min(i - 1, len(en) - 1)]))
DUR = WT[-1][1] + 1.0
T = {m: (WT[i][0] if i < len(WT) else DUR) for m, i in marks.items()}
T0 = 0.0

# ---------- grabación real: recorte casilla + totales ----------
REC = J.get('rec', 'se25.mp4')
CY0, CY1 = J.get('crop', [600, 1230])           # en píxeles de la grabación (1180x2556); deja fuera la dirección
CWD = 1000; SC = CWD / 1180; CHD = int((CY1 - CY0) * SC)
# mapa voz -> grabación: hasta tk quieto en 'still'; tk..t6 tecleo; t6..res toque; res.. total nuevo
MAP = J.get('map', {'still': 0.5, 'type': [1.6, 5.9], 'tap': [6.5, 7.15], 'after': [7.45, 7.9]})
def src_t(t):
    if t < T['tk']: return MAP['still']
    if t < T['t6']: a, b = MAP['type']; u = (t - T['tk']) / max(.05, T['t6'] - T['tk']); return a + (b - a) * min(1, u)
    if t < T['res']: a, b = MAP['tap']; u = (t - T['t6']) / max(.05, T['res'] - T['t6']); return a + (b - a) * min(1, u)
    a, b = MAP['after']; return min(b, a + (t - T['res']))
need = sorted({int(src_t(k / FPS) * 60) for k in range(int(DUR * FPS))})
cap = cv2.VideoCapture(D + REC); CACHE = {}; idx = 0; want = set(need)
while True:
    ok, f = cap.read()
    if not ok or idx > need[-1]: break
    if idx in want:
        c = cv2.resize(f[CY0:CY1], (CWD, CHD), interpolation=cv2.INTER_AREA)
        CACHE[idx] = cv2.imencode('.png', c)[1]
    idx += 1
_last = [None, None]
def rec_img(ts):
    k = int(ts * 60)
    while k not in CACHE and k > 0: k -= 1
    if _last[0] != k: _last[0] = k; _last[1] = Image.fromarray(cv2.cvtColor(cv2.imdecode(CACHE[k], 1), cv2.COLOR_BGR2RGB)).convert('RGBA')
    return _last[1]
# zonas dentro del recorte (coordenadas de la grabación)
def box(x0, y0, x1, y1): return (x0 * SC, (y0 - CY0) * SC, x1 * SC, (y1 - CY0) * SC)
FIELD = box(*J.get('field', [44, 622, 1150, 762])); BTN = box(*J.get('btn', [750, 638, 1120, 732])); TOTAL = box(*J.get('total', [44, 1118, 1150, 1206]))

# ---------- utilidades ----------
def eo(u): u = max(0, min(1, u)); return 1 - (1 - u) ** 3
def eb(u):
    u = max(0, min(1, u)); c = 1.70158; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
def emo(n, s): return Image.open(EMD + ('n_' + n if not n.startswith(('b', 'check', 'tap')) else n) + '.png').convert('RGBA').resize((s, s), Image.LANCZOS)
def paste_c(fr, im, cx, cy, sc=1.0, alpha=1.0):
    if sc <= 0.01 or alpha <= 0.01: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BICUBIC)
    if alpha < 1: a = im.split()[3].point(lambda v: int(v * alpha)); im = im.copy(); im.putalpha(a)
    fr.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
def shadowed(im, kind, rad=34):
    pad = 70; out = Image.new('RGBA', (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), rad, fill=255)
    if kind == 'glow':
        g = Image.new('RGBA', out.size, (0, 0, 0, 0)); ImageDraw.Draw(g).rounded_rectangle((pad - 6, pad - 6, pad + im.width + 6, pad + im.height + 6), rad + 6, fill=ACC + (110,))
        out.alpha_composite(g.filter(ImageFilter.GaussianBlur(28)))
    elif kind == 'soft':
        g = Image.new('RGBA', out.size, (0, 0, 0, 0)); ImageDraw.Draw(g).rounded_rectangle((pad, pad + 18, pad + im.width, pad + im.height + 18), rad, fill=(0, 0, 0, 70))
        out.alpha_composite(g.filter(ImageFilter.GaussianBlur(26)))
    else:
        ImageDraw.Draw(out).rounded_rectangle((pad + 14, pad + 16, pad + im.width + 14, pad + im.height + 16), rad, fill=(12, 12, 12))
    out.paste(im, (pad, pad), m)
    if kind == 'hard': ImageDraw.Draw(out).rounded_rectangle((pad, pad, pad + im.width - 1, pad + im.height - 1), rad, outline=(12, 12, 12), width=7)
    return out
def pill(txt, size, bg, fg, font=None):
    ft = font or STY['title'](size); bb = ft.getbbox(txt); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    im = Image.new('RGBA', (tw + 2 * int(size * .45), th + 2 * int(size * .32)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width - 1, im.height - 1), int(im.height * .28), fill=bg)
    d.text((im.width / 2, im.height / 2), txt, font=ft, fill=fg, anchor='mm'); return shadowed(im, STY['card'] if STY['card'] != 'glow' else 'soft', int(im.height * .28))
def text_line(txt, size, col, font, glow=False):
    bb = font.getbbox(txt); im = Image.new('RGBA', (bb[2] - bb[0] + 80, bb[3] + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); d.text((40 - bb[0], 30), txt, font=font, fill=col)
    if glow:
        g = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text((40 - bb[0], 30), txt, font=font, fill=col + (200,))
        g = g.filter(ImageFilter.GaussianBlur(14)); g.alpha_composite(im); im = g
    return im

# ---------- fondo ----------
BG = Image.new('RGBA', (W, H), STY['bg'] + (255,))
if J.get('style', 'noche') == 'noche':
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((-200, 700, 1280, 1700), fill=ACC + (34,)); BG.alpha_composite(g.filter(ImageFilter.GaussianBlur(160)))
    d = ImageDraw.Draw(BG)
    for x in range(0, W, 90): d.line((x, 0, x, H), fill=(255, 255, 255, 8))
    for y in range(0, H, 90): d.line((0, y, W, y), fill=(255, 255, 255, 8))
elif J.get('style') == 'amarillo':
    d = ImageDraw.Draw(BG)
    for k in range(-H, W, 60): d.line((k, 0, k + H, H), fill=(255, 225, 60), width=22)
elif J.get('style') == 'papel':
    n = np.random.default_rng(3).normal(0, 4, (H, W)).astype(np.int16)
    BG = Image.fromarray(np.clip(np.array(BG)[:, :, :3].astype(np.int16) + n[:, :, None], 0, 255).astype(np.uint8)).convert('RGBA')
else:
    d = ImageDraw.Draw(BG)
    for y in range(0, H, 46):
        for x in range(23 * ((y // 46) % 2), W, 46): d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(222, 222, 228))

# ---------- gancho (líneas del título) ----------
HOOK = []
for k, ln in enumerate(J['hook']):        # cada línea: [texto, tamaño, 'n'|'a'|'s'] normal / acento / serif-o-pequeña
    txt, size, kind = ln
    if kind == 's' and STY['serif']: f = STY['serif'](size); col = ACC
    elif kind == 's': f = STY['title'](size); col = STY['sub']
    else: f = STY['title'](size); col = ACC if kind == 'a' else TXT
    if J.get('style') == 'papel' and kind != 's':
        HOOK.append(pill(txt, size, ACC if kind == 'a' else (20, 20, 20), (20, 20, 20) if kind == 'a' else (255, 255, 255), fnt('Anton-Regular.ttf', size)))
    elif J.get('style') == 'amarillo' and kind == 'a':
        HOOK.append(pill(txt, size, (12, 12, 12), (255, 212, 0)))
    else:
        HOOK.append(text_line(txt, size, col, f, glow=(kind == 'a' and J.get('style', 'noche') == 'noche')))

# ---------- tarjeta con la grabación ----------
def card(t):
    im = rec_img(src_t(t)).copy(); d = ImageDraw.Draw(im)
    if T['tk'] - 0.15 <= t < T['res'] + 0.1:
        a = min(1, (t - T['tk'] + 0.15) / 0.2); x0, y0, x1, y1 = FIELD
        d.rounded_rectangle((x0 - 6, y0 - 6, x1 + 6, y1 + 6), 18, outline=RED + (int(255 * a),), width=8)
    if t >= T['res'] + 0.05:
        u = eo((t - T['res'] - 0.05) / 0.25); x0, y0, x1, y1 = TOTAL; cx = (x0 + x1) / 2
        d.rounded_rectangle((cx - (cx - x0 + 8) * u, y0 - 8, cx + (x1 - cx + 8) * u, y1 + 8), 16, outline=RED, width=8)
    if T['t6'] <= t < T['t6'] + 0.55:
        u = (t - T['t6']) / 0.55; x0, y0, x1, y1 = BTN; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; r = 20 + 90 * u
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 255, 255, int(230 * (1 - u))), width=8)
        d.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), fill=(255, 255, 255, int(170 * (1 - u))))
    return shadowed(im, STY['card'], 30)
TAP = emo('tap_hand', 170)

# ---------- subtítulos (blancos/negros sin caja, palabra clave en acento) ----------
KEY = set(k.upper() for k in J.get('keys', []))
CH = []; cur = []
for k, w in enumerate(words):
    cur.append(k)
    if len(cur) == 3 or re.search(r'[.,:?!…]$', w): CH.append(cur); cur = []
if cur: CH.append(cur)
CF = TT(74); _cc = {}
def clean(w): return re.sub(r'[.,:!¡?¿…]', '', w).upper()
def caption(chunk, upto):
    key = (tuple(chunk), upto)
    if key in _cc: return _cc[key]
    parts = [clean(words[k]) for k in chunk if k <= upto]; sp = 22
    ws = [CF.getlength(p) for p in parts]; tot = sum(ws) + sp * (len(ws) - 1)
    im = Image.new('RGBA', (int(tot) + 80, 150), (0, 0, 0, 0)); x = 40
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(im); dl = ImageDraw.Draw(lay)
    for p, w_ in zip(parts, ws):
        hot = p in KEY or any(c.isdigit() for c in p)
        col = ACC if hot else TXT
        if J.get('style') == 'amarillo' and hot: col = (255, 255, 255)
        stroke = (0, 0, 0) if J.get('style', 'noche') in ('noche', 'amarillo') and col == (255, 255, 255) else None
        d.text((x, 75), p, font=CF, fill=col, anchor='lm', stroke_width=5 if stroke else 0, stroke_fill=stroke)
        if hot and J.get('style', 'noche') == 'noche': dl.text((x, 75), p, font=CF, fill=col + (220,), anchor='lm')
        x += w_ + sp
    lay = lay.filter(ImageFilter.GaussianBlur(12)); lay.alpha_composite(im); im = lay
    if im.width > 1000: im = im.resize((1000, int(im.height * 1000 / im.width)), Image.LANCZOS)
    _cc[key] = im; return im

# ---------- final ----------
def code_block():
    code = J['code']; f = STY['title'](150) if J.get('style') != 'papel' else fnt('Anton-Regular.ttf', 170)
    bb = f.getbbox(code); w = max(700, bb[2] - bb[0] + 160); h = 300
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    bg = (255, 255, 255) if J.get('style') in ('noche', 'amarillo') else (17, 17, 17)
    fg = (17, 17, 17) if bg == (255, 255, 255) else (255, 255, 255)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 40, fill=bg)
    for x in range(30, w - 30, 34): d.line((x, 62, x + 16, 62), fill=(200, 200, 200) if bg == (255, 255, 255) else (90, 90, 90), width=4)
    d.text((w / 2, 34), J.get('code_lbl', 'CÓDIGO'), font=TT(34), fill=(150, 150, 150), anchor='mm')
    d.text((w / 2, 180), code, font=f, fill=fg, anchor='mm')
    return shadowed(im, STY['card'], 40)
CODE = code_block(); PIN = emo('pin', 140)
SAVE = [text_line(l, 58, TXT, STY['title'](58)) for l in J.get('save', 'GUÁRDALO PARA|TU PRÓXIMO PEDIDO').split('|')]
SEO = text_line(J.get('seo', 'cupón descuento hacoo diciembre 2026'), 30, STY['sub'], TT(30))
STK = [(T[s['at']], s) for s in J.get('stk', [])]
_sk = {}
def stk_img(s):
    k = s['txt']
    if k not in _sk:
        bg = {'green': (30, 180, 95), 'red': RED, 'acc': ACC, 'dark': (17, 17, 17)}[s.get('col', 'green')]
        fg = (17, 17, 17) if s.get('col') == 'acc' and J.get('style') != 'limpio' else (255, 255, 255)
        _sk[k] = pill(s['txt'], s.get('size', 84), bg, fg).rotate(s.get('rot', -3), expand=True, resample=Image.BICUBIC)
    return _sk[k]

def frame(t):
    fr = BG.copy(); end = t >= T['t9']; te = T['t9']
    # gancho arriba
    hy = J.get('hook_y', 330); y = hy
    for k, im in enumerate(HOOK):
        u = eo((t - 0.06 * k) / 0.35)
        out = eo((t - te) / 0.3) if end else 0
        a = u * (1 - out)
        if a > 0: paste_c(fr, im, W / 2, y + im.height / 2 + 40 * (1 - u), 1.0, a)
        y += im.height - J.get('hook_gap', 22)
    # tarjeta real
    cy = J.get('card_y', 1090)
    if not end or t < te + 0.35:
        u = eb((t - 0.15) / 0.45); out = eo((t - te) / 0.3) if end else 0
        z = 1 + 0.05 * math.sin(math.pi * min(1, max(0, (t - T['res']) / 0.5))) if t >= T['res'] else 1
        paste_c(fr, card(t), W / 2, cy + 60 * (1 - u) + 120 * out, (0.92 + 0.08 * u) * z, min(1, u * 1.4) * (1 - out))
        if T['t6'] - 0.45 <= t < T['t6'] + 0.35:   # mano que toca
            u2 = eo((t - T['t6'] + 0.45) / 0.4); x0, y0, x1, y1 = BTN; ox = W / 2 - CWD / 2; oy = cy - CHD / 2
            paste_c(fr, TAP, ox + (x0 + x1) / 2 + 40 + 90 * (1 - u2), oy + y1 + 40 + 120 * (1 - u2), 1.0, min(1, u2 * 2))
    # pegatinas
    for t0, s in STK:
        if t0 <= t and (not end or s.get('keep')) and not (s.get('until') and t >= T[s['until']]):
            u = (t - t0) / 0.32; sc = eb(u) if u < 1 else 1 + 0.015 * math.sin((t - t0) * 5)
            paste_c(fr, stk_img(s), s.get('x', 540), s.get('y', 1420), sc)
    # cierre
    if end:
        u = eb((t - te - 0.1) / 0.4); paste_c(fr, CODE, W / 2, 820, u)
        paste_c(fr, PIN, W / 2 + CODE.width / 2 - 120, 700, eb((t - te - 0.3) / 0.35))
        u3 = eo((t - te - 0.35) / 0.35)
        for k, sv in enumerate(SAVE): paste_c(fr, sv, W / 2, 1080 + k * 80 + 30 * (1 - u3), 1, u3)
    paste_c(fr, SEO, W / 2, 1830, 1, 0.9)
    # subtítulo
    act = max([k for k, (s, e) in enumerate(WT) if s <= t] or [None]) if t < WT[-1][1] + 0.4 else None
    if act is not None:
        chn = next(c for c in CH if act in c); im = caption(chn, act)
        u = (t - WT[chn[0]][0]) / 0.12; sc = 0.9 + 0.1 * eb(u) if u < 1 else 1
        paste_c(fr, im, W / 2, J.get('cap_y', 1560), sc)
    return fr

if J.get('song'):   # música de fondo estable (nunca se baja con la voz)
    sl = J.get('song_lufs', -26); ss = J.get('song_ss', 0)
    AIN = ['-i', wav, '-i', J['song']]
    AFC = (f"[1:a]apad,loudnorm=I=-15:TP=-2[v];[2:a]atrim={ss}:{ss + DUR:.2f},asetpts=PTS-STARTPTS,loudnorm=I={sl}:TP=-6,"
           f"afade=t=in:d=0.15,afade=t=out:st={DUR - 0.6:.2f}:d=0.6[m];[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]")
else:
    AIN = ['-i', wav]; AFC = '[1:a]apad,loudnorm=I=-15:TP=-1.5[a]'
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-'] + AIN +
                     ['-filter_complex', AFC, '-map', '0:v', '-map', '[a]', '-shortest',
                      '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
ONLY = os.environ.get('STILLS')
if ONLY:
    for tt in [float(x) for x in ONLY.split(',')]: frame(tt).convert('RGB').save(f'/tmp/{J["id"]}_{tt:.1f}.jpg')
    p.kill(); sys.exit()
SCN = sorted(set([0.0] + [T[k] for k in T]))
def cam(t):   # cámara siempre en movimiento suave + golpe pequeño en cada marca
    t0 = max([x for x in SCN if x <= t] or [0]); t1 = min([x for x in SCN if x > t] or [DUR]); u = (t - t0) / max(.1, t1 - t0)
    k = SCN.index(t0)
    pk = 1 + 0.03 * max(0, 1 - (t - t0) / 0.25) * (1 if k else 0)
    return (1.0 + 0.04 * u) * pk, 12 * math.sin(t * 0.7) * (1 if k % 2 else -1), 9 * math.cos(t * 0.55)
for i in range(int(DUR * FPS)):
    t = i / FPS; a = np.array(frame(t).convert('RGB')); s_, dx, dy = cam(t)
    M = np.float32([[s_, 0, (1 - s_) * W / 2 + dx], [0, s_, (1 - s_) * H / 2 + dy]])
    p.stdin.write(cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).tobytes())
p.stdin.close(); p.wait(); print('ok', OUT, round(DUR, 1), 's')
