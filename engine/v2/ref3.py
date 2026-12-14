"""CLON 1:1 del vídeo de 21K (3 cupones: los 3 se rellenan, prueba en un móvil). Derivado de lista3.
Formato GANADOR "3 cupones de Hacoo" (21K visitas / 693 guardados en @codigos_hacoo_, dic 2026).
Uso: python3 lista3.py job.json out.mp4
Fases: título grande + 3 huecos vacíos -> [gd] se encoge y sale GUÁRDALO -> [i1][i2][i3] se rellenan
-> [pr] PRUEBA con nuestra grabación real (recorte casilla+totales; [tk] teclea, [t6] solicitar, [res] total) -> [t9] cierre.
"""
import sys, json, math, re, base64, subprocess, urllib.request, os
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 60
D = os.path.dirname(os.path.abspath(__file__)) + '/'
FD = '/home/claude/pole-claude/fonts/'
J = json.load(open(sys.argv[1])); OUT = sys.argv[2]
TT = lambda s, w=800: ImageFont.truetype(FD + f'tiktoksans_static/tiktok-sans-latin-{w}-normal.ttf', s)
BG = (243, 240, 235); INK = (18, 18, 18); RED = (232, 40, 38); GREY = (205, 200, 192); MID = (130, 126, 120)

# ---------- voz ----------
marks = {}; words = []
for tok in J['script'].split():
    while tok.startswith('['):
        m = tok[1:tok.index(']')]; marks[m] = len(words); tok = tok[tok.index(']') + 1:]
    if tok: words.append(tok)
wav = D + J['id'] + '.mp3'; ali = D + J['id'] + '_ali.json'
if not os.path.exists(ali):
    k = open(os.environ['EL_KEY_FILE']).read().strip()
    body = json.dumps({"text": ' '.join(words), "model_id": "eleven_multilingual_v2", "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.35, "speed": J.get('speed', 1.1)}}).encode()
    r = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{J.get('voice', 'TX3LPaxmHKxFdv7VOQHJ')}/with-timestamps", data=body, headers={'xi-api-key': k, 'Content-Type': 'application/json'})
    res = json.load(urllib.request.urlopen(r))
    open(wav, 'wb').write(base64.b64decode(res['audio_base64'])); json.dump(res['alignment'], open(ali, 'w'))
A = json.load(open(ali)); WT = []; i = 0
ch, st, en = A['characters'], A['character_start_times_seconds'], A['character_end_times_seconds']
for w in words:
    while i < len(ch) and ch[i] == ' ': i += 1
    s = st[i]; i += len(w); WT.append((s, en[min(i - 1, len(en) - 1)]))
DUR = WT[-1][1] + J.get("tail", 2.2)
T = {m: (WT[i][0] if i < len(WT) else DUR) for m, i in marks.items()}
NOPROOF = bool(J.get('noproof'))
if NOPROOF:
    for k_ in ('pr', 'tk', 't6', 'res'): T.setdefault(k_, T['t9'])

# ---------- grabación real ----------
CY0, CY1 = J.get('crop', [600, 1230]); CWD = J.get('cwd', 980); SC = CWD / 1180; CHD = int((CY1 - CY0) * SC)
MAP = J.get('map', {'still': 0.5, 'type': [1.6, 5.9], 'tap': [6.5, 7.15], 'after': [7.45, 7.9]})
def src_t(t):
    if t < T['tk']: return MAP['still']
    if t < T['t6']: a, b = MAP['type']; return a + (b - a) * min(1, (t - T['tk']) / max(.05, T['t6'] - T['tk']))
    if t < T['res']: a, b = MAP['tap']; return a + (b - a) * min(1, (t - T['t6']) / max(.05, T['res'] - T['t6']))
    a, b = MAP['after']; return min(b, a + (t - T['res']))
need = [0] if NOPROOF else sorted({int(src_t(k / FPS) * 60) for k in range(int(T['pr'] * FPS) - 30, int(DUR * FPS))})
cap = cv2.VideoCapture(D + J['rec']); CACHE = {}; idx = 0; want = set(need)
while True:
    ok, f = cap.read()
    if not ok or idx > need[-1]: break
    if idx in want: CACHE[idx] = cv2.imencode('.png', cv2.resize(f[CY0:CY1], (CWD, CHD), interpolation=cv2.INTER_AREA))[1]
    idx += 1
_last = [None, None]
def rec_img(ts):
    k = int(ts * 60)
    while k not in CACHE and k > 0: k -= 1
    if _last[0] != k: _last[0] = k; _last[1] = Image.fromarray(cv2.cvtColor(cv2.imdecode(CACHE[k], 1), cv2.COLOR_BGR2RGB)).convert('RGBA')
    return _last[1]
def box(x0, y0, x1, y1): return (x0 * SC, (y0 - CY0) * SC, x1 * SC, (y1 - CY0) * SC)
FIELD = box(*J.get('field', [44, 622, 1150, 762])); BTN = box(*J.get('btn', [750, 638, 1120, 732])); TOTAL = box(*J.get('total', [44, 1118, 1150, 1206]))

# ---------- utilidades ----------
def eo(u): u = max(0, min(1, u)); return 1 - (1 - u) ** 3
def eb(u):
    u = max(0, min(1, u)); c = 1.4; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
def lerp(a, b, u): return a + (b - a) * u
def paste(fr, im, x, y, sc=1.0, alpha=1.0, anchor='c'):
    if sc <= 0.01 or alpha <= 0.01: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BICUBIC)
    if alpha < 1: im = im.copy(); im.putalpha(im.split()[3].point(lambda v: int(v * alpha)))
    px = x - im.width / 2 if anchor == 'c' else x
    fr.alpha_composite(im, (int(px), int(y - im.height / 2)))
def txt(s, size, col, w=800):
    f = TT(size, w); bb = f.getbbox(s); im = Image.new('RGBA', (bb[2] + 20, bb[3] + 20), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), s, font=f, fill=col); return im
def pill(s, size, bg, fg):
    f = TT(size); bb = f.getbbox(s); im = Image.new('RGBA', (bb[2] - bb[0] + int(size * 1.1), int(size * 1.75)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, im.width - 1, im.height - 1), im.height // 2, fill=bg)
    d.text((im.width / 2, im.height / 2), s, font=f, fill=fg, anchor='mm'); return im
def dashed(d, x0, y0, x1, y1, col, w=5, dash=26, gap=16, sides='tblr'):
    for (a, b, c, e) in [((x0, y0), (x1, y0), 'h', 't'), ((x0, y1), (x1, y1), 'h', 'b'), ((x0, y0), (x0, y1), 'v', 'l'), ((x1, y0), (x1, y1), 'v', 'r')]:
        if e not in sides: continue
        if c == 'h':
            for x in range(int(a[0]), int(b[0]), dash + gap): d.line((x, a[1], min(x + dash, b[0]), a[1]), fill=col, width=w)
        else:
            for y in range(int(a[1]), int(b[1]), dash + gap): d.line((a[0], y, a[0], min(y + dash, b[1])), fill=col, width=w)

# ---------- piezas ----------
TL = J['title']  # [línea1, línea2, línea_roja]
TITLE = Image.new('RGBA', (1000, 470), (0, 0, 0, 0)); dt = ImageDraw.Draw(TITLE)
def fit(s, size, maxw):
    while TT(size).getlength(s) > maxw: size -= 2
    return size
s1 = fit(TL[0], 150, 960); s2 = fit(TL[1], 150, 960); s3 = fit(TL[2], 100, 960)
dt.text((0, 0), TL[0], font=TT(s1), fill=INK); dt.text((0, 150), TL[1], font=TT(s2), fill=INK); dt.text((0, 306), TL[2], font=TT(s3), fill=RED)
TITLE = TITLE.crop(TITLE.getbbox())
SLOT_W, SLOT_H = 940, 250
def slot_empty(n):
    im = Image.new('RGBA', (SLOT_W, SLOT_H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((50, SLOT_H / 2), f'0{n}', font=TT(120), fill=GREY, anchor='lm'); d.text((SLOT_W - 50, SLOT_H / 2), '?', font=TT(110), fill=GREY, anchor='rm'); return im
def slot_card(n, it, active):
    im = Image.new('RGBA', (SLOT_W + 20, SLOT_H + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((8, 12, SLOT_W + 8, SLOT_H - 8), 22, fill=(0, 0, 0, 22))
    d.rounded_rectangle((0, 0, SLOT_W, SLOT_H - 20), 22, fill=(255, 255, 255), outline=INK if active else (225, 221, 214), width=5)
    d.text((44, (SLOT_H - 20) / 2), f'0{n}', font=TT(100), fill=RED if active else GREY, anchor='lm')
    d.text((230, 34), it[0], font=TT(76), fill=INK if active else (90, 88, 84))
    for k, ln in enumerate(it[1:3]): d.text((232, 126 + k * 40), ln, font=TT(34, 600), fill=(90, 88, 84) if active else (170, 166, 160))
    return im
ITEMS = J['items']
SAVE_PILL = pill(J.get('save', 'GUÁRDALO'), 40, RED, (255, 255, 255))
PRUEBA = pill(J.get('prueba', 'PRUEBA · ' + ITEMS[0][0]), 40, INK, (255, 255, 255))
TOTP = pill(J['total_pill'], 64, RED, (255, 255, 255))
NOF = pill(J.get('nof', 'NO TE HACEN FALTA'), 58, RED, (255, 255, 255)).rotate(-4, expand=True, resample=Image.BICUBIC)
MDP = pill(J.get('md_pill', '¿NO TE FUNCIONA? ESCRÍBEME POR MD'), 42, INK, (255, 255, 255))
CHECK = Image.open('/home/claude/pole-claude/engine/emo/check.png').convert('RGBA').resize((74, 74), Image.LANCZOS)
def req_card(n):
    rows = J['reqs']; h = 150 + 150 * len(rows)
    im = Image.new('RGBA', (SLOT_W + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((8, 12, SLOT_W + 8, h + 10), 26, fill=(0, 0, 0, 22))
    d.rounded_rectangle((0, 0, SLOT_W, h), 26, fill=(255, 255, 255), outline=INK, width=5)
    d.text((50, 50), J.get('req_title', 'REQUISITOS'), font=TT(64), fill=INK); d.text((SLOT_W - 50, 62), ITEMS[0][0], font=TT(40), fill=RED, anchor='ra')
    for k, r in enumerate(rows):
        y = 160 + 150 * k
        if k < n:
            im.alpha_composite(CHECK, (50, y + 8))
            for j, ln in enumerate(r.split('|')): d.text((150, y + j * 52), ln, font=TT(44, 700), fill=INK)
        else: dashed(d, 50, y + 30, SLOT_W - 50, y + 31, GREY, w=4, sides='t')
    return im
END1 = txt(J.get('save', 'GUÁRDALO'), 150 if len(J.get('save', 'GUÁRDALO')) < 10 else 120, INK); END2 = txt(J.get('end2', 'para Navidad'), 64, MID, 700)
ENDP = [pill(ITEMS[0][0], 72, RED, (255, 255, 255)), pill(J.get('end_md', '¿dudas? escríbeme por MD'), 40, INK, (255, 255, 255))]
SEO = txt(J.get('seo', 'cupón descuento hacoo diciembre 2026'), 28, (160, 156, 150), 600)
def card(t):
    im = rec_img(src_t(t)).copy(); d = ImageDraw.Draw(im)
    if T['tk'] - 0.15 <= t < T['res'] + 0.1:
        x0, y0, x1, y1 = FIELD; d.rounded_rectangle((x0 - 6, y0 - 6, x1 + 6, y1 + 6), 18, outline=RED, width=8)
    if t >= T['res'] + 0.05:
        u = eo((t - T['res'] - 0.05) / 0.25); x0, y0, x1, y1 = TOTAL; cx = (x0 + x1) / 2
        d.rounded_rectangle((cx - (cx - x0 + 8) * u, y0 - 8, cx + (x1 - cx + 8) * u, y1 + 8), 16, outline=RED, width=8)
    if T['t6'] <= t < T['t6'] + 0.5:
        u = (t - T['t6']) / 0.5; x0, y0, x1, y1 = BTN; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; r = 20 + 90 * u
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(20, 20, 20, int(200 * (1 - u))), width=8)
    out = Image.new('RGBA', (im.width + 40, im.height + 40), (0, 0, 0, 0)); do = ImageDraw.Draw(out)
    do.rounded_rectangle((14, 20, im.width + 26, im.height + 30), 30, fill=(0, 0, 0, 40)); out = out.filter(ImageFilter.GaussianBlur(10))
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 28, fill=255)
    out.paste(im, (20, 20), m); ImageDraw.Draw(out).rounded_rectangle((20, 20, 20 + im.width - 1, 20 + im.height - 1), 28, outline=INK, width=5)
    return out

# ---------- subtítulos: frase en minúscula normal, negro, palabra clave en rojo ----------
KEY = set(k.lower() for k in J.get('keys', []))
CH = []; cur = []
for k, w in enumerate(words):
    cur.append(k)
    if len(cur) == 4 or re.search(r'[.,:?!]$', w): CH.append(cur); cur = []
if cur: CH.append(cur)
CF = TT(60); _cc = {}
def caption(chunk, upto):
    key = (tuple(chunk), upto)
    if key in _cc: return _cc[key]
    parts = [words[k] for k in chunk if k <= upto]
    ws = [CF.getlength(p) for p in parts]; sp = 18; tot = sum(ws) + sp * (len(ws) - 1)
    im = Image.new('RGBA', (int(tot) + 20, 100), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 10
    for p, w_ in zip(parts, ws):
        bare = re.sub(r'[.,:!¡?¿]', '', p).lower()
        hot = bare in KEY or any(c.isdigit() for c in bare)
        d.text((x, 50), p, font=CF, fill=RED if hot else INK, anchor='lm'); x += w_ + sp
    if im.width > 1000: im = im.resize((1000, int(im.height * 1000 / im.width)), Image.LANCZOS)
    _cc[key] = im; return im

CODEP = pill(J.get('code', ITEMS[0][0]), 56, INK, (255, 255, 255)); SOLP = pill(J.get('sol', 'SOLICITAR'), 52, INK, (255, 255, 255))
ENDP = [pill(f'0{k + 1} {it[0]}', 56, RED if k == 0 else INK, (255, 255, 255)) for k, it in enumerate(ITEMS)]
def phone(t):
    im = rec_img(src_t(t)).copy(); d = ImageDraw.Draw(im)
    if T['tk'] - 0.15 <= t < T['res'] + 0.1:
        x0, y0, x1, y1 = FIELD; d.rounded_rectangle((x0 - 4, y0 - 4, x1 + 4, y1 + 4), 10, outline=RED, width=5)
    if T['res'] + 0.05 <= t:
        x0, y0, x1, y1 = TOTAL; d.rounded_rectangle((x0 - 4, y0 - 4, x1 + 4, y1 + 4), 10, outline=RED, width=5)
    bz = 18; out = Image.new('RGBA', (im.width + 2 * bz + 30, im.height + 2 * bz + 30), (0, 0, 0, 0)); do = ImageDraw.Draw(out)
    do.rounded_rectangle((12, 18, im.width + 2 * bz + 12, im.height + 2 * bz + 18), 70, fill=(0, 0, 0, 45)); out = out.filter(ImageFilter.GaussianBlur(12))
    do = ImageDraw.Draw(out); do.rounded_rectangle((0, 0, im.width + 2 * bz, im.height + 2 * bz), 70, fill=(18, 18, 18))
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 54, fill=255)
    out.paste(im, (bz, bz), m); return out
def frame(t):
    fr = Image.new('RGBA', (W, H), BG + (255,)); d = ImageDraw.Draw(fr)
    d.line((60, 300, 1020, 300), fill=(60, 60, 60), width=3)
    gd, pr, t9 = T['gd'], T['pr'], T['t9']; IT = [T['i1'], T['i2'], T['i3']]
    if t < t9:
        u = eo((t - gd) / 0.45); sc = lerp(1.0, 0.36, u)
        ti = TITLE.resize((int(TITLE.width * sc), int(TITLE.height * sc)), Image.LANCZOS)
        hdr_out = eo((t - pr) / 0.3)
        paste(fr, ti, 70, lerp(340, 330, u) + ti.height / 2, 1, (1 - hdr_out) * eo(t / 0.25), anchor='l')
        if t >= gd: paste(fr, SAVE_PILL, 870, 340, eb((t - gd) / 0.35) * (1 - hdr_out))
        if t >= pr: paste(fr, PRUEBA, W / 2, 340, eb((t - pr - 0.1) / 0.35))
        ytop = lerp(860, 520, u)
        if t < pr + 0.35:
            fade = 1 - eo((t - pr) / 0.35)
            for n in range(3):
                y = ytop + n * (SLOT_H + 26); x = 70
                if t >= IT[n]:
                    act = n == 2 or t < IT[n + 1]
                    sc2 = eb((t - IT[n]) / 0.35); paste(fr, slot_card(n + 1, ITEMS[n], act), x + SLOT_W / 2, y + SLOT_H / 2, 0.85 + 0.15 * sc2, min(1, sc2 * 1.5) * fade)
                else:
                    im_ = Image.new('RGBA', (SLOT_W + 10, SLOT_H + 10), (0, 0, 0, 0)); di = ImageDraw.Draw(im_)
                    dashed(di, 0, 0, SLOT_W, SLOT_H, GREY, sides='tlr' if n < 2 else 'tblr'); im_.alpha_composite(slot_empty(n + 1), (0, 0))
                    paste(fr, im_, x, y + SLOT_H / 2, 1, fade, anchor='l')
        if t >= pr and not NOPROOF:
            u3 = eb((t - pr - 0.1) / 0.45); ph = phone(t)
            paste(fr, ph, W / 2, 400 + ph.height / 2 + 200 * (1 - u3), 1, min(1, u3 * 1.4))
            py = 400 + ph.height - 150
            if T['tk'] <= t < T['t6']: paste(fr, CODEP, W / 2, py, eb((t - T['tk']) / 0.3))
            elif T['t6'] <= t < T['res']: paste(fr, SOLP, W / 2, py, eb((t - T['t6']) / 0.3))
            elif t >= T['res']: paste(fr, TOTP, W / 2, py, eb((t - T['res']) / 0.35))
    else:
        u = eb((t - t9) / 0.4); paste(fr, END1, W / 2, 700, u)
        paste(fr, END2, W / 2, 830, 1, eo((t - t9 - 0.15) / 0.3))
        for k, p in enumerate(ENDP): paste(fr, p, W / 2, 990 + k * 130, eb((t - t9 - 0.3 - 0.15 * k) / 0.35))
    paste(fr, SEO, W / 2, 1850, 1, 0.9)
    act = max([k for k, (s, e) in enumerate(WT) if s <= t] or [None]) if t < WT[-1][1] + 0.4 else None
    if act is not None:
        chn = next(c for c in CH if act in c); im = caption(chn, act); paste(fr, im, W / 2, 1640)
    return fr

ONLY = os.environ.get('STILLS')
if ONLY:
    for tt in [float(x) for x in ONLY.split(',')]: frame(tt).convert('RGB').save(f'/tmp/{J["id"]}_{tt:.1f}.jpg')
    print(json.dumps({k: round(v, 2) for k, v in T.items()}), round(DUR, 1)); sys.exit()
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
SCN = sorted(v for k, v in T.items() if k in ('h', 'gd', 'i1', 'i2', 'i3', 'pr', 'res', 't9'))
def cam(t):
    t0 = max([x for x in SCN if x <= t] or [0]); t1 = min([x for x in SCN if x > t] or [DUR]); u = (t - t0) / max(.1, t1 - t0)
    k = SCN.index(t0) if t0 in SCN else 0
    pk = 1 + 0.035 * max(0, 1 - (t - t0) / 0.25) * (1 if k else 0)        # pequeño golpe al cambiar de escena
    s_ = (1.0 + 0.045 * u) * pk; dx = 14 * math.sin(t * 0.7) * (1 if k % 2 else -1); dy = 10 * math.cos(t * 0.55)
    return s_, dx, dy
for i in range(int(DUR * FPS)):
    t = i / FPS; a = np.array(frame(t).convert('RGB')); s_, dx, dy = (1, 0, 0) if J.get('nocam', True) else cam(t)
    M = np.float32([[s_, 0, (1 - s_) * W / 2 + dx], [0, s_, (1 - s_) * H / 2 + dy]])
    a = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    p.stdin.write(a.tobytes())
p.stdin.close(); p.wait(); print('ok', OUT, round(DUR, 1), 's')
