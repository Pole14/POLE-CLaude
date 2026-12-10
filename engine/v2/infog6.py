"""Infografía animada Hacoo (26 nov 2026). Uso: python3 infog.py job.json out.mp4
El guion lleva marcas [x] delante de palabras; cada marca dispara eventos en ese instante de la voz.
"""
import sys, json, math, re, base64, subprocess, urllib.request, os, glob
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 60
D = os.path.dirname(os.path.abspath(__file__)) + '/'
F = '/home/claude/pole-claude/fonts/'
J = json.load(open(sys.argv[1])); OUT = sys.argv[2]
EMO = {os.path.basename(f)[2:-4]: Image.open(f).convert('RGBA') for f in glob.glob('/home/claude/pole-claude/engine/emo/n_*.png')}
EMO['check'] = Image.open('/home/claude/pole-claude/engine/emo/check.png').convert('RGBA')
def font(n, s): return ImageFont.truetype(F + n, s)
ANTON = lambda s: font('Anton-Regular.ttf', s)
BEBAS = lambda s: font('BebasNeue-Regular.ttf', s)
TT = lambda s: ImageFont.truetype(F + 'tiktoksans_static/tiktok-sans-latin-800-normal.ttf', s)

# ---------- voz con marcas de tiempo ----------
raw = J['script']
marks = {}; words = []
for tok in raw.split():
    while tok.startswith('['):
        m = tok[1:tok.index(']')]; marks[m] = len(words); tok = tok[tok.index(']') + 1:]
    if tok: words.append(tok)
text = ' '.join(words)
wav = D + J['id'] + '.mp3'; ali = D + J['id'] + '_ali.json'
if not os.path.exists(ali):
    k = open(os.environ['EL_KEY_FILE']).read().strip()
    body = json.dumps({"text": text, "model_id": "eleven_multilingual_v2", "voice_settings": {"stability": 0.42, "similarity_boost": 0.8, "style": 0.4, "speed": J.get('speed', 1.12)}}).encode()
    r = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{J.get('voice', 'TX3LPaxmHKxFdv7VOQHJ')}/with-timestamps", data=body, headers={'xi-api-key': k, 'Content-Type': 'application/json'})
    res = json.load(urllib.request.urlopen(r))
    open(wav, 'wb').write(base64.b64decode(res['audio_base64'])); json.dump(res['alignment'], open(ali, 'w'))
A = json.load(open(ali))
# tiempos por palabra
WT = []; i = 0; ch = A['characters']; st = A['character_start_times_seconds']; en = A['character_end_times_seconds']
for w in words:
    while i < len(ch) and ch[i] == ' ': i += 1
    s = st[i]; i += len(w); e = en[min(i - 1, len(en) - 1)]
    WT.append((s, e))
DUR = WT[-1][1] + 0.9
T = {m: (WT[i][0] if i < len(WT) else DUR) for m, i in marks.items()}

# ---------- grabación ----------
cap = cv2.VideoCapture(D + J['rec']); SF = cap.get(cv2.CAP_PROP_FPS)
SW, SH = 372, 806
FR = []; n = 0
while True:
    ok, f = cap.read()
    if not ok: break
    FR.append(cv2.cvtColor(cv2.resize(f, (SW, SH), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB))
    n += 1
def rec(ts): return Image.fromarray(FR[min(len(FR) - 1, max(0, int(ts * SF)))]).convert('RGBA')
# segmentos de móvil: [marca, src0, src1] -> lineal hasta la siguiente marca
PH = [(T[m], a, b) for m, a, b in J['phone']]
def phone_src(t):
    cur = None
    for k, (t0, a, b) in enumerate(PH):
        if t >= t0:
            t1 = PH[k + 1][0] if k + 1 < len(PH) else DUR
            u = min(1, (t - t0) / max(0.01, t1 - t0)); cur = a + (b - a) * u
    return cur

# ---------- piezas gráficas ----------
def ease_back(u):
    u = max(0, min(1, u)); c = 1.70158; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
def sticker(txt, size, bg, fg=(20, 20, 20), rot=-2.5, f=ANTON, pad=(26, 12), border=6):
    ft = f(size); bb = ft.getbbox(txt); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    w, h = tw + 2 * pad[0], th + 2 * pad[1] + 6
    im = Image.new('RGBA', (w + 30, h + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((14, 16, 14 + w, 16 + h), 10, fill=(20, 20, 20, 255))
    d.rounded_rectangle((6, 6, 6 + w, 6 + h), 10, fill=bg, outline=(20, 20, 20), width=border)
    d.text((6 + w / 2, 6 + h / 2 + 2), txt, font=ft, fill=fg, anchor='mm')
    return im.rotate(rot, expand=True, resample=Image.BICUBIC)
def hacoo_icon(s=150):
    im = Image.new('RGBA', (s + 12, s + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((8, 10, s + 8, s + 10), int(s * .24), fill=(0, 0, 0, 90))
    d.rounded_rectangle((2, 2, s, s), int(s * .24), fill=(18, 18, 18))
    d.text((s / 2 + 1, s / 2 + 1), 'Hacoo', font=TT(int(s * .22)), fill='white', anchor='mm'); return im
def badge(n, lbl, active=True):
    ft = ANTON(46); bb = ft.getbbox(lbl); tw = bb[2] - bb[0]
    im = Image.new('RGBA', (110 + tw + 40, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((4, 8, 84, 88), fill=RED if active else (200, 200, 200), outline=(20, 20, 20), width=5)
    d.text((44, 49), str(n), font=ANTON(46), fill='white', anchor='mm')
    d.rounded_rectangle((96, 18, 96 + tw + 30, 80), 8, fill=(20, 20, 20) if active else (190, 190, 190))
    d.text((96 + (tw + 30) / 2, 50), lbl, font=ft, fill='white', anchor='mm'); return im
def ticket(code, n, size=1.0):
    w, h = int(420 * size), int(150 * size); im = Image.new('RGBA', (w + 24, h + 24), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 14, w + 10, h + 14), 16, fill=(20, 20, 20))
    d.rounded_rectangle((2, 2, w, h), 16, fill=ACC2, outline=(20, 20, 20), width=5)
    for y in (2, h): d.ellipse((w * .74 - 18, y - 18, w * .74 + 18, y + 18), fill=(0, 0, 0, 0))
    for yy in range(14, h - 10, 18): d.line((w * .74, yy, w * .74, yy + 9), fill=(20, 20, 20), width=4)
    d.text((w * .37, h / 2 + 2), code[:n] + ('_' if n < len(code) else ''), font=ANTON(int(76 * size)), fill='white', anchor='mm', stroke_width=3, stroke_fill=(20, 20, 20))
    d.text((w * .87, h / 2), '%', font=ANTON(int(64 * size)), fill=(20, 20, 20), anchor='mm'); return im
def checklist(items, done, title, mark='v'):
    w, rh = 760, 96; h = 110 + rh * len(items)
    im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((12, 14, w + 12, h + 14), 18, fill=(20, 20, 20)); d.rounded_rectangle((2, 2, w, h), 18, fill='white', outline=(20, 20, 20), width=6)
    d.text((w / 2, 58), title, font=ANTON(52), fill=(20, 20, 20), anchor='mm'); d.line((40, 98, w - 40, 98), fill=(20, 20, 20), width=4)
    for k, it in enumerate(items):
        y = 120 + k * rh; d.rounded_rectangle((44, y + 10, 104, y + 70), 8, outline=(20, 20, 20), width=6, fill='white')
        if k < done and mark == 'x': d.line((52, y + 18, 96, y + 62), fill=RED, width=11); d.line((96, y + 18, 52, y + 62), fill=RED, width=11)
        elif k < done: d.line((54, y + 40, 72, y + 60, 98, y + 18), fill=GRN, width=11, joint='curve')
        d.text((130, y + 40), it, font=ANTON(48), fill=(20, 20, 20), anchor='lm')
    return im
def magnifier(s=150):
    im = Image.new('RGBA', (s * 2, s * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.line((s * .95, s * .95, s * 1.6, s * 1.6), fill=(20, 20, 20), width=int(s * .2))
    d.ellipse((s * .15, s * .15, s * 1.15, s * 1.15), fill=(190, 225, 245, 120), outline=(20, 20, 20), width=int(s * .12)); return im
def phone_img(scr):
    bw = 18; im = Image.new('RGBA', (SW + 2 * bw + 16, SH + 2 * bw + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((12, 14, SW + 2 * bw + 12, SH + 2 * bw + 14), 70, fill=(0, 0, 0, 80))
    d.rounded_rectangle((0, 0, SW + 2 * bw, SH + 2 * bw), 70, fill=(18, 18, 18))
    mk = Image.new('L', (SW, SH), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, SW - 1, SH - 1), 54, fill=255)
    im.paste(scr, (bw, bw), mk); ImageDraw.Draw(im).rounded_rectangle((bw + SW / 2 - 62, bw + 14, bw + SW / 2 + 62, bw + 46), 16, fill=(10, 10, 10)); return im


# ---------- temas: cada interactivo con su paleta (J["theme"]) ----------
THEMES = {
    'crema': dict(BGC=(242, 233, 219, 255), ACC=(255, 205, 0), ACC2=(255, 112, 24), RED=(232, 40, 45), GRN=(46, 190, 90), WMC=(200, 120, 110, 38), FLD=(246, 244, 238)),
    'azul': dict(BGC=(214, 229, 255, 255), ACC=(255, 214, 10), ACC2=(40, 110, 255), RED=(240, 50, 70), GRN=(28, 180, 100), WMC=(60, 100, 200, 34), FLD=(240, 245, 255)),
    'rosa': dict(BGC=(255, 224, 234, 255), ACC=(255, 150, 190), ACC2=(140, 70, 255), RED=(235, 35, 80), GRN=(30, 185, 110), WMC=(210, 80, 140, 34), FLD=(255, 244, 248)),
    'menta': dict(BGC=(216, 245, 230, 255), ACC=(190, 255, 70), ACC2=(0, 165, 120), RED=(235, 45, 60), GRN=(20, 170, 90), WMC=(40, 150, 110, 34), FLD=(244, 252, 247)),
    'lila': dict(BGC=(232, 226, 255, 255), ACC=(255, 220, 60), ACC2=(110, 80, 240), RED=(235, 45, 70), GRN=(30, 180, 100), WMC=(120, 90, 210, 34), FLD=(248, 246, 255)),
}
globals().update(THEMES[J.get('theme', 'crema')])
# fondo de papel con marca de agua
BG = Image.new('RGBA', (W, H), BGC)
noise = (np.random.default_rng(3).normal(0, 4, (H, W))).astype(np.int16)
BG = Image.fromarray(np.clip(np.array(BG)[:, :, :3].astype(np.int16) + noise[:, :, None], 0, 255).astype(np.uint8)).convert('RGBA')
WMH = H + 1100
wm = Image.new('RGBA', (W, WMH), (0, 0, 0, 0)); dw = ImageDraw.Draw(wm); rng = np.random.default_rng(7)
for k in range(40):
    tx = J['wm'][k % len(J['wm'])]; x, y = rng.integers(-40, W), rng.integers(0, WMH)
    tile = Image.new('RGBA', (360, 140), (0, 0, 0, 0)); ImageDraw.Draw(tile).text((180, 70), tx, font=ANTON(int(rng.integers(60, 100))), fill=WMC, anchor='mm')
    tile = tile.rotate(int(rng.integers(-25, 25)), expand=True); wm.alpha_composite(tile, (int(x - tile.width / 2), int(y - tile.height / 2)))
WM = wm

# ---------- subtítulos karaoke ----------
CH = []; cur = []
for k, w in enumerate(words):
    cur.append(k)
    if len(cur) == 3 or re.search(r'[.,:?!]$', w): CH.append(cur); cur = []
if cur: CH.append(cur)
def clean(w): return re.sub(r'[.,:!¡]', '', w).upper()
_cc = {}
def caption(chunk, active):
    key = (tuple(chunk), active)
    if key in _cc: return _cc[key]
    if J.get('style') == 'A':
        im = sticker(clean(words[active]), 118, RED, fg='white', rot=-2, pad=(30, 10), border=6); _cc[key] = im; return im
    ft = ANTON(70); parts = [clean(words[k]) for k in chunk]
    ws = [ft.getbbox(p)[2] - ft.getbbox(p)[0] + 34 for p in parts]; tot = sum(ws) + 12 * (len(ws) - 1)
    sc = min(1.0, 980 / tot); im = Image.new('RGBA', (int(tot) + 20, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 6
    for k, p, w in zip(chunk, parts, ws):
        on = (k == active); d.rounded_rectangle((x, 14, x + w, 104), 8, fill=ACC if on else (20, 20, 20), outline=(20, 20, 20), width=4)
        d.text((x + w / 2, 60), p, font=ft, fill=(20, 20, 20) if on else 'white', anchor='mm'); x += w + 12
    if sc < 1: im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
    _cc[key] = im; return im

# ---------- eventos ----------
EV = sorted([(T[e['at']], e) for e in J['events']], key=lambda x: x[0])
def pop(fr, im, cx, cy, t, t0, dur=0.32, bob=True, ph=0.0, left=None, wob=1.6):
    u = (t - t0) / dur
    if u < 0: return
    s = ease_back(u) if u < 1 else 1.0
    if bob: s *= 1 + 0.03 * math.sin(t * 4.2 + ph)
    if s <= 0.02: return
    im2 = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)
    if bob and wob: im2 = im2.rotate(wob * math.sin(t * 2.3 + ph * 1.7), expand=True, resample=Image.BILINEAR)
    dy = 7 * math.sin(t * 2.7 + ph) if bob else 0
    x = (left - (im2.width - im.width * s) / 2) if left is not None else cx - im2.width / 2
    fr.alpha_composite(im2, (int(x), int(cy - im2.height / 2 + dy)))

_sc = {}
def S(*a, **k):
    key = repr((a, sorted(k.items())))
    if key not in _sc: _sc[key] = sticker(*a, **k)
    return _sc[key]
def real_icon(sz=170):
    lg = Image.open('/home/claude/pole-claude/assets/logos/hacoo_logo.png').convert('RGBA').resize((sz, sz), Image.LANCZOS)
    mk = Image.new('L', (sz, sz), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, sz - 1, sz - 1), int(sz * .24), fill=255); lg.putalpha(mk)
    im = Image.new('RGBA', (sz + 14, sz + 14), (0, 0, 0, 0)); sh = Image.new('RGBA', (sz, sz), (0, 0, 0, 90)); sh.putalpha(mk.point(lambda v: v * 90 // 255))
    im.alpha_composite(sh, (10, 12)); im.alpha_composite(lg, (0, 0)); return im
ICON = real_icon(); MAG = magnifier()
def empty_field(lbl):
    w, h = 900, 300; im = Image.new('RGBA', (w + 24, h + 24), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((12, 14, w + 12, h + 14), 30, fill=(20, 20, 20)); d.rounded_rectangle((2, 2, w, h), 30, fill='white', outline=(20, 20, 20), width=6)
    d.text((40, 60), 'Cupón', font=ANTON(56), fill=(20, 20, 20), anchor='lm')
    d.rounded_rectangle((36, 120, 610, 230), 18, fill=(238, 238, 238)); d.text((62, 175), lbl, font=TT(34), fill=(150, 150, 150), anchor='lm')
    d.rounded_rectangle((632, 120, 870, 230), 55, fill=(240, 90, 95)); d.text((751, 175), 'SOLICITAR', font=TT(36), fill='white', anchor='mm')
    return im


def cfield_img(t, e):
    """casilla de cupón animada: tecleo letra a letra, cursor, botón que se pulsa y pasa a verde"""
    code = e['code']; chunks = e['chunks']; words = e['words']
    n = 0
    for c, w in zip(chunks, words):
        if t >= T[w]: n += min(len(c), int((t - T[w]) / 0.07) + 1)
    n = min(n, len(code))
    tp, tk = T[e['press']], T[e['ok']]
    w_, h_ = 980, 360; im = Image.new('RGBA', (w_ + 16, h_ + 16)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((16, 16, w_ + 15, h_ + 15), 34, fill=(20, 20, 20))
    d.rounded_rectangle((0, 0, w_, h_), 34, fill=(255, 255, 255), outline=(20, 20, 20), width=7)
    d.text((40, 30), e.get('title', 'CASE DU COUPON'), font=ANTON(48), fill=(20, 20, 20))
    act = t >= T[words[0]] - 0.2
    fx0, fy0, fx1, fy1 = 34, 110, 640, 250
    d.rounded_rectangle((fx0, fy0, fx1, fy1), 22, fill=FLD, outline=(ACC2 if act and t < tk else (20, 20, 20)), width=7 if act else 4)
    if n == 0:
        d.text((fx0 + 26, (fy0 + fy1) / 2), e.get('ph', 'Code promo'), font=ANTON(44), fill=(170, 165, 158), anchor='lm')
    else:
        x = fx0 + 28; F = ANTON(96)
        starts = [T[w] + 0.07 * j for c, w in zip(chunks, words) for j in range(len(c))]
        for i, ch in enumerate(code[:n]):
            age = t - starts[i]  # cada letra entra con un pequeño salto
            dy = -18 * max(0.0, 1 - age / 0.12)
            d.text((x, (fy0 + fy1) / 2 + dy), ch, font=F, fill=(20, 20, 20), anchor='lm'); x += F.getlength(ch) + 2
        if t < tp and int(t * 2.6) % 2 == 0: d.rectangle((x + 4, fy0 + 30, x + 12, fy1 - 30), fill=ACC2)
    # botón
    bx0, by0, bx1, by1 = 668, 110, 946, 250
    pr = 0.0 if t < tp else max(0.0, 1 - (t - tp) / 0.22); sq = int(10 * pr)
    ok = t >= tk; col = GRN if ok else ACC
    d.rounded_rectangle((bx0 + 8 + sq, by0 + 8 + sq, bx1 + 8 - sq, by1 + 8 - sq), 30, fill=(20, 20, 20))
    d.rounded_rectangle((bx0 + sq, by0 + sq, bx1 - sq, by1 - sq), 30, fill=col, outline=(20, 20, 20), width=6)
    txt = e.get('ok_txt', 'APPLIQUÉ') if ok else e.get('btn', 'APPLIQUER')
    d.text(((bx0 + bx1) / 2, (by0 + by1) / 2), txt, font=ANTON(44 if len(txt) < 10 else 38), fill=((255, 255, 255) if ok else (20, 20, 20)), anchor='mm')
    if ok:
        d.text((40, 300), e.get('ok_line', ''), font=ANTON(40), fill=(46, 160, 80), anchor='lm')
    return im

def burst(fr, cx, cy, t, t0):
    """rayos y confeti de papel al aplicar el cupón"""
    u = (t - t0) / 0.7
    if not (0 <= u < 1): return
    d = ImageDraw.Draw(fr); e = 1 - (1 - u) ** 3
    cols = [ACC, RED, GRN, ACC2, (20, 20, 20)]
    for k in range(18):
        a = k * (2 * math.pi / 18) + 0.3; r0 = 60 + 260 * e; r1 = r0 + 40 * (1 - u)
        x0, y0 = cx + r0 * math.cos(a), cy + r0 * math.sin(a); x1, y1 = cx + r1 * math.cos(a), cy + r1 * math.sin(a)
        d.line((x0, y0, x1, y1), fill=cols[k % 5], width=int(12 * (1 - u)) + 2)
    for k in range(26):
        a = k * 2.399; r = 80 + 420 * e * (0.6 + 0.4 * ((k * 37) % 10) / 10); gy = 260 * u * u
        x, y = cx + r * math.cos(a), cy + r * math.sin(a) + gy; s_ = 18 * (1 - u) + 4
        d.rectangle((x - s_, y - s_ / 2, x + s_, y + s_ / 2), fill=cols[k % 5])

def frame(t):
    fr = BG.copy(); off = int(t * 32) % (WMH - H); fr.alpha_composite(WM.crop((0, off, W, off + H)))
    st = {'tag': None, 'title': None, 'badges': [], 'ticket': None, 'stk': [], 'check': None, 'mag': None, 'phone': False, 'icon': None, 'end': None, 'field': None, 'cfield': None}
    for t0, e in EV:
        if t < t0: break
        ty = e['type']
        if ty == 'chapter': st['tag'] = (e['tag'], t0); st['title'] = (e['title'], e.get('col', 'yellow'), t0); st['stk'] = []; st['mag'] = None
        elif ty == 'icon': st['icon'] = t0
        elif ty == 'badge': st['badges'].append((e['n'], e['lbl'], t0))
        elif ty == 'ticket': st['ticket'] = (t0, e)
        elif ty == 'stk': st['stk'].append((e, t0))
        elif ty == 'check': st['check'] = (e, t0)
        elif ty == 'uncheck': st['check'] = None
        elif ty == 'mag': st['mag'] = (e, t0)
        elif ty == 'nomag': st['mag'] = None
        elif ty == 'phone': st['phone'] = True
        elif ty == 'nophone': st['phone'] = False
        elif ty == 'clear': st['stk'] = []; st['badges'] = []
        elif ty == 'end': st['end'] = (e, t0)
        elif ty == 'field': st['field'] = (e, t0)
        elif ty == 'nofield': st['field'] = None
        elif ty == 'cfield': st['cfield'] = (e, t0)
        elif ty == 'nocfield': st['cfield'] = None
    # barra de progreso + capítulo + cuenta atrás
    d = ImageDraw.Draw(fr); BY = 262
    for x in range(300, 930, 22): d.line((x, BY, x + 11, BY), fill=(120, 110, 100), width=5)
    px = 300 + 630 * min(1, t / DUR); d.line((300, BY, px, BY), fill=(232, 70, 40), width=7)
    d.rounded_rectangle((px - 22, BY - 14, px + 22, BY + 14), 6, fill=ACC2, outline=(20, 20, 20), width=3)
    rem = max(0, int(math.ceil(DUR - t))); d.text((990, BY), f'0:{rem:02d}', font=ANTON(40), fill=(20, 20, 20), anchor='mm')
    if st['tag']: pop(fr, S(st['tag'][0], 34, ACC, rot=0, pad=(14, 6), border=4), 160, BY, t, st['tag'][1], bob=False)
    if st['title']:
        col = {'yellow': ACC, 'red': RED, 'black': (20, 20, 20)}[st['title'][1]]
        fg = 'white' if st['title'][1] != 'yellow' else (20, 20, 20)
        lines = st['title'][0].split('|')
        for k, ln in enumerate(lines):
            if not ln: continue
            if J.get('style') == 'A': pop(fr, S(ln, 74, col, fg=fg, rot=-2 + k * 2.5), 540, 380 + k * 100, t, st['title'][2] + 0.08 * k, ph=k, wob=1.0, left=40)
            else: pop(fr, S(ln, 86, col, fg=fg, rot=-2 + k * 3), 540, 390 + k * 116, t, st['title'][2] + 0.08 * k, ph=k, wob=1.2)
    ph_on = st['phone']; PX, PY = (706, 820) if J.get('style') == 'A' else (700, 885); LX = 34
    if ph_on:
        sv = phone_src(t)
        pim = phone_img(rec(sv if sv is not None else 0.3))
        pop(fr, pim, PX, PY, t, max(e0 for e0, e in EV if e['type'] == 'phone' and e0 <= t), dur=0.35, bob=True, ph=0.5, wob=1.3)
    if J.get('style') == 'A':
        if st['icon'] is not None: pop(fr, ICON, 540, 660, t, st['icon'], left=40)
        for k, (n, lbl, t0) in enumerate(st['badges']):
            b = badge(n, lbl, True); b = b.resize((int(b.width * .66), int(b.height * .66)), Image.LANCZOS)
            pop(fr, b, 540, 605 + k * 64, t, t0, ph=k, left=232, wob=0.8)
        for e0, e in EV:
            if e['type'] == 'emo' and e0 <= t < (e.get('t1') and T[e['t1']] or DUR):
                pop(fr, EMO[e['name']].resize((e.get('s', 220),) * 2), e.get('x', 220), e.get('y', 780), t, e0, ph=4)
    else:
        if st['icon'] is not None: pop(fr, ICON, 540, 660, t, st['icon'], left=LX if ph_on else None)
        for k, (n, lbl, t0) in enumerate(st['badges']):
            pop(fr, badge(n, lbl, True), 540, 800 + k * 104, t, t0, ph=k, left=LX if ph_on else None)
    if st.get('field'):
        e, t0 = st['field']; pop(fr, empty_field(e.get('lbl', 'Introduce el código de cupón')), 540, e.get('y', 1000), t, t0, ph=1, wob=0.8)
        if e.get('mag'): pop(fr, MAG, 300 + 16 * math.cos(t * 3), e.get('y', 1000) + 20 + 10 * math.sin(t * 3), t, t0 + 0.3, ph=2, wob=0)
    if st.get('cfield'):
        e, t0 = st['cfield']; cy = e.get('y', 1000); ci = cfield_img(t, e)
        pop(fr, ci, 540, cy, t, t0, ph=1, wob=0.6)
        burst(fr, 540 + 270, cy - 20, t, T[e['ok']])
        if T[e['press']] <= t < T[e['press']] + 0.5:  # dedo/onda del toque
            u = (t - T[e['press']]) / 0.5; r = 30 + 110 * u; cx_, cy_ = 540 + 270, cy - 10
            ImageDraw.Draw(fr).ellipse((cx_ - r, cy_ - r, cx_ + r, cy_ + r), outline=(20, 20, 20, int(255 * (1 - u))), width=9)
    if st['check']:
        e, t0 = st['check']; done = sum(1 for e0, ee in EV if ee['type'] == 'tick' and t0 <= e0 <= t)
        ci = checklist(e['items'], done, e['title'], e.get('mark', 'v')); ci = ci.resize((int(ci.width * 1.22), int(ci.height * 1.22)), Image.LANCZOS)
        pop(fr, ci, 540, 1010, t, t0, ph=1, wob=1.0)
    if st['mag'] and J.get('style') == 'A':
        e, t0 = st['mag']; pop(fr, MAG, 200 + 14 * math.cos(t * 3), 860 + 10 * math.sin(t * 3), t, t0, ph=2, wob=0)
        pop(fr, S('CASILLA CUPÓN', 46, (20, 20, 20), fg='white', rot=-3, pad=(16, 8), border=4), 540, 1030, t, t0 + 0.15, ph=2, left=40)
    elif st['mag'] and ph_on:
        e, t0 = st['mag']; pop(fr, MAG, PX + e.get('dx', -150) + 18 * math.cos(t * 3), PY + e.get('dy', -330) + 12 * math.sin(t * 3), t, t0, ph=2, wob=0)
    if st['ticket']:
        t0, e = st['ticket']; n = sum(len(c) for c, tw in zip(e['chunks'], e['words']) if t >= T[tw]) if 'words' in e else len(J['code'])
        if st['end']: pass
        else:
            tk = ticket(J['code'], n, 0.8); shk = 6 * math.sin(t * 60) * max(0, 1 - (t - max([T[w] for w in e.get('words', []) if T[w] <= t] or [t0])) / 0.18)
            pop(fr, tk, 540, 1150 if ph_on else 1100, t, t0, ph=3, left=(LX + shk) if ph_on else None)
    for e, t0 in st['stk']:
        im = S(e['txt'], e.get('size', 70), {'red': RED, 'green': GRN, 'yellow': ACC, 'white': (255, 255, 255), 'black': (20, 20, 20)}[e.get('col', 'red')], fg=e.get('fg', 'white'), rot=e.get('rot', -4))
        pop(fr, im, e.get('x', 540), e.get('y', 600), t, t0, ph=e.get('y', 600) * .01, left=(LX if (ph_on and e.get('x', 540) < 400) else None), wob=2.5)
        if e.get('strike'):
            u = min(1, max(0, (t - t0 - 0.25) / 0.25)); x0 = (LX if (ph_on and e.get('x', 540) < 400) else e.get('x', 540) - im.width / 2) + 20
            ImageDraw.Draw(fr).line((x0, e.get('y', 600), x0 + (im.width - 40) * u, e.get('y', 600) - 8), fill=RED, width=10)
    if st['end']:
        e, t0 = st['end']
        pop(fr, ticket(J['code'], len(J['code']), 1.35), 540, 800, t, t0)
        pop(fr, EMO['pin'].resize((150, 150)), 850, 680, t, t0 + 0.15, ph=1)
    for e0, e in EV:
        if e['type'] == 'cfield' and 'ok' in e and 0 <= t - T[e['ok']] < 0.6:
            u = (t - T[e['ok']]) / 0.6; z = 1 + 0.06 * math.sin(math.pi * u)
            zw, zh = int(W * z), int(H * z); fr = fr.resize((zw, zh), Image.BICUBIC).crop(((zw - W) // 2, (zh - H) // 2 + int(80 * (z - 1) * 10), (zw - W) // 2 + W, (zh - H) // 2 + int(80 * (z - 1) * 10) + H))
    hits = [e0 for e0, e in EV if e['type'] in ('stk', 'badge', 'ticket', 'end', 'chapter', 'tick') and 0 <= t - e0 < 0.2]
    if hits:
        a = 9 * (1 - (t - max(hits)) / 0.2); from PIL import ImageChops
        fr = ImageChops.offset(fr, int(a * math.sin(t * 90)), int(a * math.cos(t * 77)))
    # subtítulo
    act = next((k for k, (s, e) in enumerate(WT) if s <= t < e + 0.12), None)
    if act is None: act = max([k for k, (s, e) in enumerate(WT) if s <= t] or [None]) if t < WT[-1][1] + 0.3 else None
    if act is not None:
        ch_ = next(c for c in CH if act in c); cim = caption(ch_, act)
        u = (t - WT[(act if J.get('style') == 'A' else ch_[0])][0]) / 0.14; sc = 0.82 + 0.18 * ease_back(u) if u < 1 else 1.0
        if sc != 1.0: cim = cim.resize((max(1, int(cim.width * sc)), max(1, int(cim.height * sc))), Image.BILINEAR)
        fr.alpha_composite(cim, (int(W / 2 - cim.width / 2), int(1340 - cim.height / 2)))
    return fr

p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
                      '-filter_complex', '[1:a]adelay=0|0,apad,loudnorm=I=-15:TP=-1.5[a]', '-map', '0:v', '-map', '[a]', '-shortest',
                      '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)):
    p.stdin.write(frame(i / FPS).convert('RGB').tobytes())
p.stdin.close(); p.wait(); print('ok', OUT, round(DUR, 1), 's')
