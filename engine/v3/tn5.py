import math
"""Calco de oficio del vídeo top de Pol (29 nov 2026). Edición "nativa de TikTok":
- grabación a velocidad real con cortes secos (sin zoom, sin deriva, sin rebotes);
- texto TikTok Classic (TikTok Sans var: opsz 36, wdth 85, wght 650, contorno negro 9 px, interlineado apretado);
- gancho fijo desde el fotograma 0, la última línea pequeña entra con máquina de escribir;
- pegatinas a mano: flecha roja, círculo fino + "here" (Caveat), que saltan por corte de la casilla al botón;
- código grande 🎁XXX🎁 con máquina de escribir; texto final con animación "spin" con desenfoque; checks verdes que entran deslizando.
Uso: python3 tn.py job.json [--still]
"""
import sys, math, subprocess, glob, os, json, urllib.request
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 60
J = json.load(open(sys.argv[1])); D = os.path.dirname(os.path.abspath(sys.argv[1])) + '/'
ED = '/home/claude/pole-claude/engine/emo/'; FD = '/home/claude/pole-claude/fonts/'
EMO = {os.path.basename(f)[2:-4]: Image.open(f).convert('RGBA') for f in glob.glob(ED + 'n_*.png')}
EMO['check'] = Image.open(ED + 'check.png').convert('RGBA')
RED = (234, 20, 30)

# ---------- texto TikTok Classic ----------
_F = {}
CLASSIC = J.get('font') == 'classic'
def font(size):
    if size not in _F:
        if CLASSIC: f = ImageFont.truetype(FD + 'figtree_var.ttf', size); f.set_variation_by_axes([600])
        else: f = ImageFont.truetype(FD + 'tiktoksans_var.ttf', size); f.set_variation_by_axes([36, 92, 560, 0])
        _F[size] = f
    return _F[size]
COL = {'white': (255, 255, 255), 'yellow': (255, 255, 255), 'green': (62, 220, 100), 'red': (240, 40, 50)}
def tline(s, size, col='white', stroke=None):
    """una línea; |emo:x| = emoji de Pol. Devuelve RGBA recortada."""
    import re
    st = stroke or (max(4, round(size * (0.075 if size >= 140 else 0.06))) if CLASSIC else max(4, round(size / 19)))
    f = font(size); parts = [p for p in re.split(r'(\|emo:\w+\|)', s) if p]
    x = 0; items = []
    for p in parts:
        m = re.fullmatch(r'\|emo:(\w+)\|', p)
        if m: items.append(('e', m.group(1), x)); x += size * 1.02
        else:
            for ch in p: items.append(('t', ch, x)); x += f.getlength(ch) + size * (-0.031 if CLASSIC else 0.018)
    asc, desc = f.getmetrics(); pad = st + 6
    im = Image.new('RGBA', (int(x + 2 * pad), int(asc + desc + 2 * pad))); d = ImageDraw.Draw(im)
    for k, v, ox in items:
        if k == 't': d.text((pad + ox, pad), v, font=f, fill=(0, 0, 0, 255), stroke_width=st, stroke_fill=(0, 0, 0, 255))
    for k, v, ox in items:
        if k == 't': d.text((pad + ox, pad), v, font=f, fill=COL[col] + (255,))
        else:
            e = EMO[v].resize((int(size * 0.98), int(size * 0.98)), Image.LANCZOS); im.alpha_composite(e, (int(pad + ox), int(pad + asc - size * 0.86)))
    bb = im.getbbox(); im = im.crop((bb[0], 0, bb[2], im.height)) if bb else im
    if CLASSIC: im = im.resize((max(1, round(im.width * 0.96)), im.height), Image.LANCZOS)
    return im
_T = {}
def T(s, size, col='white'):
    k = (s, size, col)
    if k not in _T:
        if '|y|' in s:
            parts = s.split(' '); ims = [tline(p.replace('|y|', ''), size, 'yellow' if p.startswith('|y|') else col) for p in parts]
            sp = int(size * 0.28); h = max(i.height for i in ims); out = Image.new('RGBA', (sum(i.width for i in ims) + sp * (len(ims) - 1), h)); x = 0
            for i in ims: out.alpha_composite(i, (x, h - i.height)); x += i.width + sp
            _T[k] = out
        else: _T[k] = tline(s, size, col)
    return _T[k]
def _eb(u):
    u = max(0.0, min(1.0, u)); c = 1.7; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
def place(fr, im, cx, cy, sc=1.0, rot=0.0):
    """pega im centrado en (cx, cy) con escala/giro en coma flotante (sin saltos de píxel)"""
    a = math.radians(rot); ca, sa = math.cos(a) / sc, math.sin(a) / sc
    w2, h2 = im.width / 2, im.height / 2
    # inversa: destino -> origen
    m = (ca, sa, w2 - ca * cx - sa * cy, -sa, ca, h2 + sa * cx - ca * cy)
    lay = im.transform((W, H), Image.AFFINE, m, resample=Image.BICUBIC)
    fr.alpha_composite(lay)
def block(lines, cx, top, fr, gap=0.97, t=None):
    """texto quieto; solo la línea entre paréntesis se balancea suave"""
    y = top
    for k, (s_, size, col, n) in enumerate(lines):
        im = T(s_, size, col); bb = im.getchannel('A').getbbox(); h = bb[3] - bb[1]
        if t is not None and s_.startswith('('):
            place(fr, im, cx, y - bb[1] + im.height / 2, 1 + 0.035 * math.sin(t * 3.0), 2.5 * math.sin(t * 2.2))
        else: fr.alpha_composite(im, (int(cx - im.width / 2), int(y - bb[1])))
        y += h + size * 0.05
    return y

# ---------- pegatinas ----------
CAV = ImageFont.truetype(FD + 'Caveat-Bold.ttf', J.get('here_size', 82))
def circle_img(w, h, seed):
    rng = np.random.RandomState(seed); pad = 20
    im = Image.new('RGBA', (int(w + 2 * pad), int(h + 2 * pad))); d = ImageDraw.Draw(im)
    cx, cy, rx, ry = im.width / 2, im.height / 2, w / 2, h / 2; nz = rng.uniform(-1, 1, 4)
    pts = []
    for k in range(121):
        a = -2.2 + (2 * math.pi + 0.35) * k / 120
        r = 1 + 0.03 * (nz[0] * math.sin(a + nz[1]) + nz[2] * math.sin(2 * a + nz[3])) + 0.06 * k / 120
        pts.append((cx + rx * r * math.cos(a), cy + ry * r * math.sin(a)))
    d.line(pts, fill=RED + (255,), width=7, joint='curve'); return im
def here_img(word):
    im = Image.new('RGBA', (400, 160)); d = ImageDraw.Draw(im); d.text((10, 10), word, font=CAV, fill=RED + (255,))
    im = im.crop(im.getbbox()); return im.rotate(6, resample=Image.BICUBIC, expand=True)
def arrow_img(L=270):
    hw, hh, sw = 46, 70, 15; w = 2 * hw + 20; im = Image.new('RGBA', (w, L + 20)); d = ImageDraw.Draw(im); cx = w / 2
    poly = [(cx, 6), (cx + hw, 6 + hh), (cx + sw, 6 + hh - 8), (cx + sw - 2, L), (cx - sw + 2, L), (cx - sw, 6 + hh - 8), (cx - hw, 6 + hh)]
    sh = Image.new('RGBA', im.size); ImageDraw.Draw(sh).polygon([(x + 5, y + 6) for x, y in poly], fill=(0, 0, 0, 90))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3)))
    d.polygon(poly, fill=(225, 18, 28, 255), outline=(150, 0, 8, 255), width=4)
    return im
ARROW = arrow_img(J.get('arrow_len', 270))
HANDI = Image.open(ED + 'tap_hand.png').convert('RGBA')
HERE = here_img(J.get('here', 'here'))
CHK = EMO['check'].resize((J.get('chk_size', 170),) * 2, Image.LANCZOS).rotate(-14, resample=Image.BICUBIC, expand=True)

def stickers(fr, box, seed):
    x0, y0, x1, y1 = box
    c = circle_img(x1 - x0, y1 - y0 + 20, seed); fr.alpha_composite(c, (int(x0 - 20), int(y0 - 30)))
    fr.alpha_composite(HERE, (int(x0 - 8), int(y0 - 30 - HERE.height + 14)))
def arrow(fr, x, ytip):
    fr.alpha_composite(ARROW, (int(x - ARROW.width / 2), int(ytip)))

def spin_in(fr, im, cx, cy, t, t0, dur=0.55):
    u = (t - t0) / dur
    if u <= 0: return
    if u >= 1: fr.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2))); return
    acc = None; n = 6
    for k in range(n):  # desenfoque de movimiento: media de sub-fotogramas
        v = max(0.0, u - 0.018 * k); e = 1 - (1 - v) ** 3
        s = 0.45 + 0.55 * e; rot = -110 * (1 - e)
        im2 = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR).rotate(rot, resample=Image.BILINEAR, expand=True)
        lay = Image.new('RGBA', (W, H)); lay.alpha_composite(im2, (int(cx - im2.width / 2), int(cy - im2.height / 2)))
        a = np.asarray(lay).astype(np.float32); acc = a if acc is None else acc + a
    fr.alpha_composite(Image.fromarray((acc / n).astype(np.uint8)))
def slide_in(fr, im, cx, cy, t, t0, dur=0.22):
    u = (t - t0) / dur
    if u <= 0: return
    e = 1 - (1 - min(1, u)) ** 3; dx, dy = 90 * (1 - e), -50 * (1 - e)
    if u < 1:
        im = im.copy(); a = im.getchannel('A').point(lambda p: int(p * min(1, 0.3 + e))); im.putalpha(a)
        im = im.filter(ImageFilter.GaussianBlur(4 * (1 - e)))
    fr.alpha_composite(im, (int(cx - im.width / 2 + dx), int(cy - im.height / 2 + dy)))

# ---------- grabación: tramos a velocidad real + congelado final ----------
Y0 = 110
cap = cv2.VideoCapture(J['rec']); SF = cap.get(cv2.CAP_PROP_FPS); frames = []; i = 0
while True:
    ok, f = cap.read()
    if not ok: break
    if True:
        f = cv2.resize(f, (W, int(f.shape[0] * W / f.shape[1])), interpolation=cv2.INTER_AREA)
        frames.append(cv2.imencode('.png', f[Y0:Y0 + H], [cv2.IMWRITE_PNG_COMPRESSION, 1])[1])
    i += 1
CUTS = J['cuts']  # [[src0, src1], ...] a 1x
SMOOTHJ = J.get('smooth_jumps', False); JUMPS = []; JN = max(1, int(SF * 0.18))
if SMOOTHJ:
    _p = None
    for _i in range(len(frames)):
        _g = cv2.resize(cv2.imdecode(frames[_i], cv2.IMREAD_GRAYSCALE), (72, 128)).astype(float)
        if _p is not None and abs(_g - _p).mean() > 25: JUMPS.append(_i)
        _p = _g
TL = []; t = 0
for a, b in CUTS: TL.append((t, t + (b - a), a)); t += b - a
PRE = J.get('pre', 0.0)
TOT = PRE + t + J.get('hold', 0)
def src_t(t):
    t = max(0.0, t - PRE)
    for o0, o1, a in TL:
        if o0 <= t < o1: return a + (t - o0)
    return CUTS[-1][1] - 0.02
def src(t):
    idx = min(len(frames) - 1, max(0, int(t * SF)))
    f = cv2.imdecode(frames[idx], cv2.IMREAD_COLOR)
    if SMOOTHJ:  # cambios bruscos de la propia grabación (pop-ups, oscurecidos) -> fundido corto
        for j in JUMPS:
            if j <= idx < j + JN:
                a = cv2.imdecode(frames[j - 1], cv2.IMREAD_COLOR); w = (idx - j + 1) / JN
                f = cv2.addWeighted(a, 1 - w, f, w, 0); break
    if f.shape[0] < H: f = cv2.copyMakeBorder(f, 0, H - f.shape[0], 0, 0, cv2.BORDER_CONSTANT, value=(245, 245, 245))
    return Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB)).convert('RGBA')

E = {k: v + PRE for k, v in J['ev'].items()}; E['code_off'] = E['popup']
J['checks'] = [[x, y, c + PRE] for x, y, c in J['checks']]
import base64, re as _re
KEY = open(os.environ['EL_KEY_FILE']).read().strip()
import hashlib
VJ = D + J['id'] + '_' + hashlib.md5((J['say'] + str(J.get('speed', 1.1))).encode()).hexdigest()[:8] + '_tts.json'
if not os.path.exists(VJ):
    body = json.dumps({"text": J['say'], "model_id": "eleven_multilingual_v2", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "style": 0.3, "speed": J.get('speed', 1.1)}}).encode()
    r = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/TX3LPaxmHKxFdv7VOQHJ/with-timestamps?output_format=mp3_44100_128", data=body, headers={'xi-api-key': KEY, 'Content-Type': 'application/json'})
    open(VJ, 'w').write(urllib.request.urlopen(r).read().decode())
TJ = json.load(open(VJ)); open(D + J['id'] + '_voz.mp3', 'wb').write(base64.b64decode(TJ['audio_base64']))
al = TJ['alignment']; chars, st0, st1 = al['characters'], al['character_start_times_seconds'], al['character_end_times_seconds']
VOFF = J.get('voff', 0.05)
words = []; cur = ''; ws = None
for c, a, b in zip(chars, st0, st1):
    if c.isspace():
        if cur: words.append([cur, ws, b]); cur = ''
    else:
        if not cur: ws = a
        cur += c; we = b
if cur: words.append([cur, ws, we])
for w in words: w[1] += VOFF; w[2] += VOFF
TOT = max(TOT, words[-1][2] + 0.9)  # que la voz nunca se corte
# sustituciones: secuencia hablada -> texto en pantalla (p. ej. "hacoo ciento ochenta" -> "HACOO180")
def norm(x): return _re.sub(r'[^\wáéíóúñüç%€]', '', x.lower())
toks = []; i = 0
while i < len(words):
    hit = False
    for sp, disp in J.get('disp', []):
        n = len(sp.split())
        if [norm(w[0]) for w in words[i:i + n]] == [norm(x) for x in sp.split()]:
            tail = _re.search(r'[^\w%€]*$', words[i + n - 1][0]).group(); toks.append([disp + tail, words[i][1], words[i + n - 1][2], True]); i += n; hit = True; break
    if not hit: toks.append([words[i][0], words[i][1], words[i][2], False]); i += 1
code_t = next((t0 for w, t0, t1, isc in toks if isc and J['code'] in w), None)
if code_t is not None: E['code_in'] = max(code_t, E['hook_off'])
# trozos de 2-3 palabras, se cortan en puntuación
CAPS = []; buf = []
for k, (w, a, b, isc) in enumerate(toks):
    buf.append((w, a, b, isc))
    end = w[-1] in '.,:?!' or len(buf) == 3 or isc or (k + 1 < len(toks) and toks[k + 1][3])
    if end:
        txtc = ' '.join(('|y|' if x[3] else '') + x[0].rstrip('.,:') for x in buf)
        CAPS.append([buf[0][1], buf[-1][2], txtc]); buf = []
if buf: CAPS.append([buf[0][1], buf[-1][2], ' '.join(x[0] for x in buf)])
for k in range(len(CAPS) - 1): CAPS[k][1] = CAPS[k + 1][0]
CAPS[-1][1] += 0.4
print('caps', [(round(a, 2), c) for a, b, c in CAPS]); print('code_in', E['code_in'])
CODE = J['code']

# ---------- intros distintas (30 nov) ----------
def _ease(u): u = max(0.0, min(1.0, u)); return 1 - (1 - u) ** 3
def money(v, cur='€'): return f"£{v:.2f}" if cur == '£' else (f"{v:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.') + cur)
def voucher(lines, w=900, h=520, bg=(255, 255, 255), dash=(232, 30, 40)):
    im = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=40, fill=bg + (255,))
    for x in range(30, w - 30, 34): d.line([(x, 22), (x + 18, 22)], fill=dash + (255,), width=6); d.line([(x, h - 22), (x + 18, h - 22)], fill=dash + (255,), width=6)
    for y in range(30, h - 30, 34): d.line([(22, y), (22, y + 18)], fill=dash + (255,), width=6); d.line([(w - 22, y), (w - 22, y + 18)], fill=dash + (255,), width=6)
    y = 70
    for s_, size, col in lines:
        t_ = TB(s_, size, col); im.alpha_composite(t_, ((w - t_.width) // 2, y)); y += t_.height + 10
    return im
def TB(s_, size, col):  # texto sin contorno (sobre fondo liso)
    f = font(size); w = int(sum(f.getlength(c) + size * 0.018 for c in s_)) + 20; a, b = f.getmetrics()
    im = Image.new('RGBA', (w, a + b + 10)); d = ImageDraw.Draw(im); x = 10
    for c in s_: d.text((x, 4), c, font=f, fill=col + (255,)); x += f.getlength(c) + size * 0.018
    return im.crop(im.getbbox())
def intro_frame(t):
    I = J['intro']; ty = I['type']
    if ty == 'payoff':  # empieza por el resultado
        fr = src(I['src']); z = 1.0 + 0.05 * _ease(t / PRE)
        fr = fr.resize((int(W * z), int(H * z)), Image.BILINEAR).crop((int((W * z - W) / 2), int((H * z - H) / 2), int((W * z - W) / 2) + W, int((H * z - H) / 2) + H))
        lay = Image.new('RGBA', (W, H)); ImageDraw.Draw(lay).rounded_rectangle(I['box'], radius=16, outline=(46, 214, 96, 255), width=10); fr.alpha_composite(lay)
        y = I.get('y', 620)
        for k, (s_, size, col) in enumerate(I['lines']):
            if t >= 0.12 * k:
                im = T(s_, size, col); fr.alpha_composite(im, (int(W / 2 - im.width / 2), int(y))); y += im.height - 10
        return fr
    if ty == 'split':  # antes / después sobre fondo liso
        fr = src(I.get('bgsrc', 1.0)).filter(ImageFilter.GaussianBlur(16)); fr.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 70)))
        t_ = T(I['title'], min(86, int(1500 / max(1, len(_re.sub(r'\|emo:\w+\|', 'X', I['title'])))))); fr.alpha_composite(t_, (int(W / 2 - t_.width / 2), 330))
        for k, (st, lbl, col) in enumerate(I['cards']):
            u = _ease((t - 0.15 - 0.45 * k) / 0.35)
            if u <= 0: continue
            crop = src(st).crop(tuple(I['crop'])); cw = 960; ch = int(crop.height * cw / crop.width); crop = crop.resize((cw, ch), Image.LANCZOS)
            card = Image.new('RGBA', (cw + 20, ch + 20), (20, 20, 20, 255)); card.paste(crop, (10, 10))
            x = int(W / 2 - card.width / 2 + (1 - u) * (700 if k else -700)); y = 560 + k * (ch + 150)
            fr.alpha_composite(card, (x, y))
            lb = T(lbl, 76, col); fr.alpha_composite(lb, (x + 10, y - lb.height + 8))
        return fr
    if ty == 'voucher':  # cupón limpio sobre fondo liso
        fr = src(I.get('bgsrc', 0.5)).filter(ImageFilter.GaussianBlur(16)); fr.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 70)))
        v = voucher([(s_, z, tuple(c)) for s_, z, c in I['lines']])
        u = _ease(t / 0.35); s = 0.85 + 0.15 * u
        v2 = v.resize((int(v.width * s), int(v.height * s)), Image.LANCZOS).rotate(-3 * u, resample=Image.BICUBIC, expand=True)
        fr.alpha_composite(v2, (int(W / 2 - v2.width / 2), int(900 - v2.height / 2 + 6 * math.sin(t * 3))))
        if t > 0.5:
            sm = T(I['top'], 80); fr.alpha_composite(sm, (int(W / 2 - sm.width / 2), 470))
        return fr
    if ty == 'search':  # barra de búsqueda + logo Hacoo, todo limpio
        fr = src(I.get('bgsrc', 0.5)).filter(ImageFilter.GaussianBlur(16)); fr.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 80)))
        u = _ease(t / 0.3); bw, bh = 900, 130; bx, by = (W - bw) // 2, int(600 + (1 - u) * 40)
        bar = Image.new('RGBA', (bw, bh)); d = ImageDraw.Draw(bar)
        d.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=65, fill=(255, 255, 255, 255))
        d.ellipse((44, 38, 92, 86), outline=(120, 120, 120, 255), width=7); d.line([(86, 80), (106, 100)], fill=(120, 120, 120, 255), width=8)
        q = TB(I['query'], min(58, int(58 * 21 / max(1, len(I['query'])))), (30, 30, 30)); bar.alpha_composite(q, (130, (bh - q.height) // 2))
        if int(t * 2.5) % 2 == 0: d.line([(140 + q.width, 36), (140 + q.width, bh - 36)], fill=(232, 30, 40, 255), width=5)
        fr.alpha_composite(bar, (bx, by))
        if t > 0.45:
            v = _ease((t - 0.45) / 0.3); lg = EMO['hacoo'].resize((int(230 * v) + 1, int(230 * v) + 1), Image.LANCZOS)
            fr.alpha_composite(lg, (int(W / 2 - lg.width / 2), int(900 - lg.height / 2)))
        if t > 0.8:
            for k, (s_, size, c) in enumerate(I['lines']):
                im = T(s_, size, c); fr.alpha_composite(im, (int(W / 2 - im.width / 2), int(I['ys'][k])))
        return fr
    if ty == 'logo':  # logo Hacoo grande al principio sobre la grabación difuminada
        fr = src(I.get('bgsrc', 0.5)).filter(ImageFilter.GaussianBlur(18)); fr.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 90)))
        # portada: título + logo visibles desde el primer fotograma (solo un respiro suave de escala)
        sz = int(400 * (1 + 0.04 * math.sin(min(1, t / PRE) * math.pi)))
        lg = EMO['hacoo'].resize((sz, sz), Image.LANCZOS)
        fr.alpha_composite(lg, (int(W / 2 - sz / 2), int(I.get('ly', 620) - sz / 2)))
        if I.get('title'):
            ti = T(I['title'], I.get('title_size', 130), 'white'); fr.alpha_composite(ti, (int(W / 2 - ti.width / 2), int(I.get('ty', 300))))
        for k, (s_, size, c) in enumerate(I['lines']):
            t0 = 0.2 + 0.2 * k
            if t > t0:
                u = _ease(min(1, (t - t0) / 0.3)); im = T(s_, size, c).copy()
                if u < 1: im.putalpha(im.getchannel('A').point(lambda a: int(a * u)))
                fr.alpha_composite(im, (int(W / 2 - im.width / 2), int(I['ys'][k] + (1 - u) * 24)))
        return fr
    if ty == 'counter':  # contador que baja sobre la grabación difuminada
        fr = src(I['src']).filter(ImageFilter.GaussianBlur(18)); fr.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 90)))
        u = _ease((t - 0.3) / (PRE - 0.7)); v = I['from'] * (1 - u)
        col = 'green' if u >= 1 else 'white'
        im = T(money(v, I.get('cur', '€')), 210, col); fr.alpha_composite(im, (int(W / 2 - im.width / 2), 760))
        for k, (s_, size, c) in enumerate(I['lines']):
            im = T(s_, size, c); fr.alpha_composite(im, (int(W / 2 - im.width / 2), int(I['ys'][k])))
        return fr


def reveal(fr, im, x, y, u, rise=0.8):
    """aparece subiendo desde una línea invisible (máscara), sin rebote"""
    e = 1 - (1 - max(0.0, min(1.0, u))) ** 3
    if e <= 0: return
    if e >= 1: fr.alpha_composite(im, (int(x), int(y))); return
    off = int((1 - e) * im.height * rise); h = im.height - off
    if h <= 0: return
    part = im.crop((0, 0, im.width, h)).copy(); part.putalpha(part.getchannel('A').point(lambda p: int(p * e)))
    fr.alpha_composite(part, (int(x), int(y + off)))
def smooth(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def cam_at(t):
    K = CAMK
    if t <= K[0][0]: return K[0][1:]
    for a, b in zip(K, K[1:]):
        if a[0] <= t < b[0]:
            u = smooth((t - a[0]) / (b[0] - a[0])); return tuple(a[i] + (b[i] - a[i]) * u for i in (1, 2, 3))
    return K[-1][1:]
def cbox(b): return ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
fx, fy = cbox(J['field']); bx_, by_ = cbox(J['btn']); tx_, ty_ = cbox(J['total'])
ZM = J.get('zoom', 1.14)
CAMK = [(E['arrow_in'] - 0.2, 1.0, 540, 960), (E['arrow_in'] + 0.5, ZM, (fx + 540) / 2, fy + 120), (E['to_btn'], ZM, (fx + 540) / 2, fy + 120), (E['to_btn'] + 0.5, ZM, (bx_ + 540) / 2, by_ + 120),
        (E['res_at'], ZM, (bx_ + 540) / 2, by_ + 120), (E['res_at'] + 0.5, ZM - 0.02, 540, ty_), (E['popup'] - 0.25, ZM - 0.02, 540, ty_), (E['popup'] + 0.3, 1.0, 540, 960)]
def frame(t):
    fr = _frame(t)
    if J.get('intro') and J.get('xfade') and PRE <= t < PRE + J['xfade']:
        a = 1 - smooth((t - PRE) / J['xfade']); it = _frame(PRE - 0.001)
        it.putalpha(it.getchannel('A').point(lambda v: int(v * a))); fr = fr.copy(); fr.alpha_composite(it)
    return fr
def _frame(t):
    if J.get('intro') and t < PRE:
        fr = intro_frame(t)
        if J.get('seo'): fr.alpha_composite(T(J['seo'], 30), (int(W / 2 - T(J['seo'], 30).width / 2), 1612))
        return fr
    fr = src(src_t(t))
    # --- capa pegada a la grabación (se mueve con la cámara) ---
    if E['arrow_in'] <= t < E['popup']:
        def lerpbox(a, b, u): return [a[i] + (b[i] - a[i]) * u for i in range(4)]
        F = [J['field'][0] - 10, J['field'][1] - 12, J['field'][2] + 10, J['field'][3] + 12]
        Bt = [J['btn'][0] - 12, J['btn'][1] - 12, J['btn'][2] + 12, J['btn'][3] + 12]
        To = [J['total'][0] + 6, J['total'][1] - 10, J['total'][2] - 6, J['total'][3] + 10]
        if t < E['to_btn']: bx = F
        elif t < E['res_at']: bx = lerpbox(F, Bt, smooth((t - E['to_btn']) / 0.45))
        else: bx = lerpbox(Bt, To, smooth((t - E['res_at']) / 0.45))
        a = smooth((t - E['arrow_in']) / 0.35); fo = smooth((E['popup'] - t) / 0.25)
        lay = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(lay)
        d.rounded_rectangle([bx[0] + 4, bx[1] + 6, bx[2] + 4, bx[3] + 6], radius=24, outline=(0, 0, 0, int(70 * a * fo)), width=8)
        d.rounded_rectangle(bx, radius=24, outline=(20, 20, 20, int(255 * a * fo)), width=7)
        fr.alpha_composite(lay)
        if E['tap'] - 0.35 <= t < E['tap'] + 0.35:
            k = 1 - 0.12 * smooth(1 - abs(t - E['tap']) / 0.1)
            hd = HANDI.resize((int(130 * k), int(130 * k)), Image.BICUBIC)
            fr.alpha_composite(hd, (int((J['btn'][0] + J['btn'][2]) / 2 - 10), int((J['btn'][1] + J['btn'][3]) / 2 - 6)))
    # --- cámara: empuje lento al inicio + seguimiento suave casilla -> botón -> total ---
    tt = t - PRE
    z, cx, cy = cam_at(t)
    z *= 1.0 + 0.03 * (1 - smooth(tt / 1.8))
    if z > 1.0005:
        hw, hh = W / (2 * z), H / (2 * z)
        cx = min(max(cx, hw), W - hw); cy = min(max(cy, hh), H - hh)
        fr = fr.transform((W, H), Image.EXTENT, (cx - hw, cy - hh, cx + hw, cy + hh), resample=Image.BICUBIC)
    # --- capa de pantalla (no se mueve con la cámara) ---
    if 'hook' in J and t < E['hook_off'] + 0.25:
        fo = 1 - smooth((t - E['hook_off']) / 0.25)
        lay = Image.new('RGBA', (W, H)); y = J.get('hook_top', 640)
        for k, (s_, size) in enumerate(J['hook']):
            im = T(s_, size); bb = im.getchannel('A').getbbox(); h = bb[3] - bb[1]
            u = (t + 0.15 - 0.08 * k) / 0.4
            if s_.startswith('(') and u >= 1:
                place(lay, im, W / 2, y - bb[1] + im.height / 2, 1 + 0.03 * math.sin(t * 3.0), 2.0 * math.sin(t * 2.2))
            else: reveal(lay, im, W / 2 - im.width / 2, y - bb[1], u)
            y += h + size * (0.2 if CLASSIC else 0.12)
        if fo < 1: lay.putalpha(lay.getchannel('A').point(lambda p: int(p * fo)))
        fr.alpha_composite(lay)
    if E['code_in'] <= t < E['code_off'] + 0.2:
        im = T('|emo:gift|' + CODE + '|emo:gift|', J.get('code_size', 128)); fo = 1 - smooth((t - E['code_off']) / 0.2)
        if fo < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda p: int(p * fo)))
        reveal(fr, im, W / 2 - im.width / 2, J.get('code_y', 935) - im.height / 2, (t - E['code_in']) / 0.35)
    if t >= E['end_txt']:
        yy = J.get('end_y', 1290) - 60
        for k, (s_, sz, c) in enumerate(J['end']):
            im = T(s_, sz, 'white'); reveal(fr, im, W / 2 - im.width / 2, yy, (t - E['end_txt'] - 0.12 * k) / 0.4); yy += im.height - 14
    for k, (x, y, t0) in enumerate(J['checks']):
        if t >= t0: slide_in(fr, CHK, x, y, t, t0)
    if E['hook_off'] <= t < E['end_txt']:
        for c0, c1, txtc in CAPS:
            if c0 <= t < c1:
                im = T(txtc, J.get('cap_size', 84)); reveal(fr, im, W / 2 - im.width / 2, J.get('cap_y', 1240) - im.height / 2, (t - c0) / 0.18, rise=0.5); break
    if J.get('seo'):
        fr.alpha_composite(T(J['seo'], 30), (int(W / 2 - T(J['seo'], 30).width / 2), 1612))
    return fr

out_v = D + J['id'] + '_v.mp4'
if '--still' in sys.argv:
    ims = [frame(ts).convert('RGB').resize((360, 640)) for ts in J['stills']]
    sh = Image.new('RGB', (360 * len(ims), 640))
    for k, im in enumerate(ims): sh.paste(im, (360 * k, 0))
    sh.save(D + J['id'] + '_sheet.jpg'); sys.exit()
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-profile:v', 'high', '-pix_fmt', 'yuv420p', out_v], stdin=subprocess.PIPE)
for k in range(int(TOT * FPS)): p.stdin.write(frame(k / FPS).convert('RGB').tobytes())
p.stdin.close(); p.wait()

SONG = J.get('song')
if SONG:
    ss = J.get('song_ss', 0); sl = J.get('song_lufs', -24)
    fc = (f"[1]adelay={int(VOFF*1000)}|{int(VOFF*1000)},apad,atrim=0:{TOT},loudnorm=I=-15:TP=-2[v];"
          f"[2]atrim={ss}:{ss + TOT},asetpts=PTS-STARTPTS,loudnorm=I={sl}:TP=-6,afade=t=in:d=0.15,afade=t=out:st={TOT - 0.6}:d=0.6[m];"
          f"[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[o]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out_v, '-i', D + J['id'] + '_voz.mp3', '-i', SONG, '-filter_complex', fc, '-map', '0:v', '-map', '[o]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-movflags', '+faststart', D + J['id'] + '_HQ.mp4'])
else:
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out_v, '-i', D + J['id'] + '_voz.mp3', '-filter_complex', f"[1]adelay={int(VOFF*1000)}|{int(VOFF*1000)},apad,atrim=0:{TOT},loudnorm=I=-15:TP=-1.5[o]", '-map', '0:v', '-map', '[o]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-movflags', '+faststart', D + J['id'] + '_HQ.mp4'])
print('ok', J['id'], TOT, 'voz termina', round(words[-1][2], 2))
