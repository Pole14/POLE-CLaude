"""Formatos 5 (22 dic): quiz, pantalla partida, buscador, lista y cronómetro sobre la grabación real.
Línea de tiempo por tramos: cada tramo = una frase de voz + un trozo de grabación, así voz, texto e imagen cambian a la vez.
Uso: python3 formatos5.py ID out.mp4 [t1,t2,...  -> solo saca fotogramas de prueba en /tmp]"""
import sys, os, json, re, hashlib, subprocess, urllib.request
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)) + '/'
W, H, FPS = 1080, 1920, 30
F = lambda s, w=800: ImageFont.truetype(f'{D}../../fonts/tiktoksans_static/tiktok-sans-latin-{w}-normal.ttf', s)
EMO = D + '../emo/'
S = W / 1180
YEL, GRN, RED = (255, 214, 10), (36, 190, 90), (254, 44, 85)

def emo(n, s): return Image.open(EMO + n + '.png').convert('RGBA').resize((s, s), Image.LANCZOS)
def adur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))
def tts(text, speed):
    p = D + 'vo_cache/' + hashlib.md5((text + str(speed)).encode()).hexdigest() + '.mp3'
    if not os.path.exists(p):
        k = open(os.environ['EL_KEY_FILE']).read().strip()
        b = json.dumps({"text": text, "model_id": "eleven_multilingual_v2", "voice_settings": {"stability": .4, "similarity_boost": .8, "style": .35, "speed": speed}}).encode()
        r = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/TX3LPaxmHKxFdv7VOQHJ", data=b, headers={'xi-api-key': k, 'Content-Type': 'application/json'})
        open(p, 'wb').write(urllib.request.urlopen(r).read())
    # recorta silencios de los bordes para que no haya huecos entre frases
    q = p[:-4] + '_t.wav'
    if not os.path.exists(q):
        tr = 'silenceremove=start_periods=1:start_threshold=-45dB'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-af', f'{tr},areverse,{tr},areverse,loudnorm=I=-14:TP=-1.5', '-ar', '48000', '-ac', '2', q], check=True)
    return q

def ease(u): u = max(0., min(1., u)); return u * u * (3 - 2 * u)
def pop(u): return 1. if u >= 1 else (.8 + .25 * ease(u / .6) if u < .6 else 1.05 - .05 * ease((u - .6) / .4))

# ---------- capas ----------
def txt(s, size, col=(255, 255, 255), acc=YEL, stroke=True, w=800, maxw=930, em=None):
    toks = [(m.strip('*') if m[0] == '*' else m, m[0] == '*') for m in re.findall(r'\*[^*]+\*|[^*]+', s)]
    while sum(F(size, w).getlength(a) for a, _ in toks) + (size * 1.1 if em else 0) > maxw: size -= 2
    f = F(size, w); tw = sum(f.getlength(a) for a, _ in toks); ew = int(size * 1.1) if em else 0
    im = Image.new('RGBA', (int(tw) + ew + 40, int(size * 1.3) + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 20
    for a, k in toks:
        d.text((x, 12), a, font=f, fill=acc if k else col, stroke_width=max(4, size // 10) if stroke else 0, stroke_fill='black'); x += f.getlength(a)
    if em: im.alpha_composite(emo(em, size), (int(x + size * .12), int(12 + size * .1)))
    return im
def vstack(ims, gap=-14):
    w = max(i.width for i in ims); h = sum(i.height for i in ims) + gap * (len(ims) - 1); o = Image.new('RGBA', (w, h), (0, 0, 0, 0)); y = 0
    for i in ims: o.alpha_composite(i, ((w - i.width) // 2, y)); y += i.height + gap
    return o
def card(w, h, r=34, fill=(255, 255, 255, 255)):
    o = Image.new('RGBA', (w + 60, h + 60), (0, 0, 0, 0)); ImageDraw.Draw(o).rounded_rectangle((30, 38, w + 30, h + 38), r, fill=(0, 0, 0, 90)); o = o.filter(ImageFilter.GaussianBlur(10))
    ImageDraw.Draw(o).rounded_rectangle((30, 26, w + 30, h + 26), r, fill=fill); return o
_c = {}
def arr(im):
    if id(im) not in _c: a = np.array(im); _c[id(im)] = (im, a[:, :, 2::-1].astype(np.uint16), a[:, :, 3:4].astype(np.uint16))
    return _c[id(im)]
def put(fr, im, cx, cy, sc=1., al=1.):
    if al <= 0: return
    _, c, a = arr(im)
    if abs(sc - 1) > .004:
        sz = (max(1, int(im.width * sc)), max(1, int(im.height * sc))); c = cv2.resize(c, sz, interpolation=cv2.INTER_AREA); a = cv2.resize(a, sz, interpolation=cv2.INTER_AREA)[:, :, None]
    h, w = a.shape[:2]; x0, y0 = int(cx - w / 2), int(cy - h / 2); xs, ys, xe, ye = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xe <= xs or ye <= ys: return
    A = a[ys - y0:ye - y0, xs - x0:xe - x0]; A = (A * int(al * 256)) >> 8; C = c[ys - y0:ye - y0, xs - x0:xe - x0]
    fr[ys:ye, xs:xe] = ((fr[ys:ye, xs:xe] * (255 - A) + C * A + 127) // 255).astype(np.uint8)

# ---------- grabación ----------
class Rec:
    def __init__(s, f, cover): s.c = cv2.VideoCapture(D + f); s.fps = s.c.get(5); s.n = -1; s.f = None; s.cover = cover
    def get(s, t):
        i = int(round(t * s.fps))
        if i < s.n: s.c.set(cv2.CAP_PROP_POS_FRAMES, i); s.n = i - 1
        while s.n < i:
            ok, g = s.c.read(); s.n += 1
            if not ok: break
            s.f = g
            for a, b, (x0, y0, x1, y1) in s.cover:      # tapa la dirección con el color del fondo
                if a <= s.n / s.fps <= b: g[y0:y1, x0:x1] = np.median(np.concatenate([g[y0:y0 + 5, x0:x1].reshape(-1, 3), g[y1 - 5:y1, x0:x1].reshape(-1, 3)]), axis=0)
        return s.f
def full(g, oy=200, z=1., cx=540, cy=900):
    M = np.float32([[S * z, 0, cx - z * cx], [0, S * z, cy - z * (cy + oy)]]); return cv2.warpAffine(g, M, (W, H), flags=cv2.INTER_AREA if z == 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def rect(fr, box, u, oy=200, dy=0):
    x0, y0, x1, y1 = box; p = np.array([[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]], float) * S; p[:, 1] += dy - oy; p[:, 0] = np.clip(p[:, 0], 9, W - 9)
    L = np.abs(np.diff(p, axis=0)).sum(1); left = L.sum() * ease(u); q = [p[0]]
    for a, b, l in zip(p, p[1:], L):
        if left >= l: q.append(b); left -= l
        else: q.append(a + (b - a) * left / l); break
    cv2.polylines(fr, [np.int32(q)], False, (40, 30, 235), 9, cv2.LINE_AA)
LE = ('le18.mp4', [(0, 1.66, (20, 380, 1110, 545))]); H1 = ('h180.mp4', [(0, 99, (20, 355, 1110, 505))]); FR = ('fr120_clean.mp4', [(0, 5.95, (40, 340, 1140, 590)), (5.951, 99, (40, 340, 1140, 492))])
HANDI = emo('tap_hand', 170)
def hand(fr, x, y, u): put(fr, HANDI, x * S + 60, y * S - 200 + 70, 1 - .16 * max(0, np.sin(min(1, u / .5) * np.pi)), min(1, u * 6))

# ---------- formatos: (rec, voz, seo, tramos[(frase, r0, r1)], draw) ----------
ID, OUT = sys.argv[1], sys.argv[2]
SEOT = 'cupón descuento hacoo diciembre 2026'; VS = 1.06

if ID == 'G1':      # QUIZ: ¿cuánto pago? A, B o C
    REC = LE; SEG = [("Pedido de Hacoo de setenta y siete con cincuenta. ¿Cuánto pago con código: A, B, o C?", .3, 2.2), ("Escribo ele, e, dieciocho en el cupón,", 2.3, 4.75), ("le doy a solicitar,", 4.75, 5.68), ("y es la B: sesenta y tres con cincuenta y cinco.", 5.75, 7.3), ("Dieciocho por ciento, hasta dieciocho euros. ¿Acertaste?", 7.3, 7.35)]
    OPT = [('A', '70,20 €'), ('B', '63,55 €'), ('C', '58,10 €')]
    def op(k, v, on, big):
        w, h = (760, 118) if big else (306, 104); o = card(w, h, 30, GRN + (255,) if on else (255, 255, 255, 255)); d = ImageDraw.Draw(o); r = h - 36; col = (255, 255, 255) if on else (20, 20, 20)
        d.ellipse((48, 44, 48 + r, 44 + r), fill=(255, 255, 255) if on else (20, 20, 20)); d.text((48 + r / 2, 44 + r / 2), k, font=F(46), fill=GRN if on else 'white', anchor='mm')
        d.text((48 + r + (w - r - 18) / 2 - 4, 26 + h / 2), v, font=F(66 if big else 45), fill=col, anchor='mm'); return o
    B = [op(k, v, 0, 1) for k, v in OPT]; SM = [op(k, v, 0, 0) for k, v in OPT]; ON = op('B', '63,55 €', 1, 0)
    T1 = vstack([txt('¿cuánto pago', 118), txt('en *hacoo*?', 118)]); T2 = txt('comenta antes de verlo', 58, em='n_pointdown'); T3 = vstack([txt('código *LE18*', 104), txt('-18 %, hasta 18 €', 70)]); C1 = txt('escribo *LE18*', 92); C2 = txt('solicitar', 92); C3 = txt('es la *B*', 120)
    def draw(fr, i, u, t, r):
        if i == 0:
            fr[:] = (fr * .5).astype(np.uint8); put(fr, T1, 540, 500, pop(t / .25))
            for k, b in enumerate(B):
                a = SEGT[0][1] * .62 + k * .3
                if t > a: put(fr, b, 540, 760 + 146 * k, pop((t - a) / .2))
            if t > SEGT[0][1] * .55: put(fr, T2, 540, 1230, pop((t - SEGT[0][1] * .55) / .2))
            return
        k0 = min(1, (t - SEGT[1][0]) / .25)
        fr[190:560] = (fr[190:560] * (1 - .0)).astype(np.uint8); cv2.rectangle(fr, (0, 330), (W, 575), (244, 244, 244), -1)
        for k, b in enumerate(SM): put(fr, ON if (k == 1 and i >= 3) else b, 200 + 340 * k, 452, pop(k0) * (1.1 if k == 1 and i >= 3 else 1), 1 if (k == 1 or i < 3) else .35)
        if i == 1: rect(fr, (20, 862, 1160, 950), u / .3); put(fr, C1, 540, 1165, pop(u / .2))
        if i == 2: put(fr, C2, 540, 1165, pop(u / .2)); hand(fr, 1030, 905, u)
        if i == 3: rect(fr, (15, 1365, 1165, 1455), u / .3); put(fr, C3, 540, 860, pop(u / .2))
        if i == 4: rect(fr, (15, 1365, 1165, 1455), 1); put(fr, T3, 540, 1270, pop(u / .2))

elif ID == 'G2':    # PANTALLA PARTIDA: arriba sin código, abajo con código
    REC = LE; SEG = [("Mismo carrito de Hacoo, dos precios.", 2.3, 2.35), ("Arriba, sin código: setenta y siete con cincuenta.", 2.35, 2.4), ("Abajo escribo ele, e, dieciocho,", 2.5, 4.75), ("solicitar,", 4.75, 5.68), ("y se queda en sesenta y tres con cincuenta y cinco.", 5.75, 7.3), ("Trece con noventa y cinco menos. Pásaselo a quien compre en Hacoo.", 7.3, 7.35)]
    Y0, Y1 = 850, 1492; PH = int((Y1 - Y0) * S); PA, PB = 345, 1000
    def pill(s, c): 
        w = int(F(50).getlength(s)) + 70; o = card(w, 84, 42, c + (255,)); ImageDraw.Draw(o).text((30 + w / 2, 68), s, font=F(50), fill='white', anchor='mm'); return o
    L1, L2, L3 = pill('SIN CÓDIGO', (60, 60, 66)), pill('CON CÓDIGO', RED), pill('CON LE18', RED)
    T = txt('mismo carrito, *2 precios*', 82); E = [txt('*-13,95 €*', 130), txt('pásaselo a alguien', 62, em='check')]
    TOP = None
    def draw(fr, i, u, t, r):
        global TOP
        g = cv2.resize(RC.get(r)[Y0:Y1], (W, PH), interpolation=cv2.INTER_AREA)
        if TOP is None: TOP = g.copy()
        fr[:] = (30, 24, 22); fr[PA:PA + PH] = TOP if (i == 0 or i == 1 or True) else 0; fr[PB:PB + PH] = g
        if i <= 1: fr[PB:PB + PH] = (g * .35).astype(np.uint8)
        if 2 <= i <= 3: fr[PA:PA + PH] = (TOP * .45).astype(np.uint8)
        put(fr, T, 540, 200, pop(t / .25)); put(fr, L1, 540, PA - 34, 1); put(fr, L3 if i >= 3 else L2, 540, PB - 40, 1)
        if i == 1: rect(fr, (15, 1330, 1165, 1425), u / .3, 0, PA - Y0 * S)
        if i == 2: rect(fr, (20, 862, 1160, 950), u / .3, 0, PB - Y0 * S)
        if i == 3: put(fr, HANDI, 1030 * S + 40, PB + 55 * S + 70, 1 - .16 * max(0, np.sin(min(1, u / .5) * np.pi)))
        if i >= 4: rect(fr, (15, 1365, 1165, 1455), u / .3 if i == 4 else 1, 0, PB - Y0 * S)
        if i == 5:
            put(fr, E[0], 540, PA + 300, pop(u / .2))
            if u > 1.3: put(fr, E[1], 540, PA + 430, pop((u - 1.3) / .2))

elif ID == 'G3':    # BUSCADOR: escribe la búsqueda y responde
    REC = H1; SEG = [("¿Buscas un código de Hacoo y no sabes dónde se pone?", .5, .55), ("Aquí, en esta casilla, antes de pagar.", .6, 2.7), ("Escribe Hacoo ciento ochenta,", 2.8, 5.3), ("dale a solicitar,", 6.5, 7.4), ("y mira la línea del cupón: setenta euros menos.", 7.5, 8.35), ("Hasta ciento ochenta euros, en productos seleccionados. Guárdalo.", 8.5, 9.7)]
    Q = 'código hacoo dónde se pone'; SUG = ['código hacoo', 'código hacoo diciembre 2026', 'cupón hacoo españa', 'código hacoo dónde se pone']
    def lupa(d, x, y, r, c): d.ellipse((x - r, y - r, x + r, y + r), outline=c, width=6); d.line((x + r * .7, y + r * .7, x + r * 1.6, y + r * 1.6), fill=c, width=7)
    def bar(s, cur):
        o = card(960, 120, 26, (241, 241, 243, 255)); d = ImageDraw.Draw(o); lupa(d, 86, 82, 20, (110, 110, 115)); d.text((140, 86), s, font=F(52, 600), fill=(20, 20, 20), anchor='lm')
        if cur: x = 146 + F(52, 600).getlength(s); d.line((x, 56, x, 116), fill=RED, width=5)
        return o
    BARS = [bar(Q[:k], True) for k in range(len(Q) + 1)]
    def row(s, on):
        o = Image.new('RGBA', (980, 110), (255, 238, 242, 255) if on else (255, 255, 255, 0)); d = ImageDraw.Draw(o); lupa(d, 56, 52, 15, (140, 140, 145)); d.text((110, 55), s, font=F(48, 700 if on else 600), fill=(20, 20, 20), anchor='lm'); return o
    R0 = [row(s, 0) for s in SUG]; RON = row(SUG[3], 1)
    HT = vstack([txt('¿dónde se pone', 112), txt('el código *hacoo*?', 112)]); C = [vstack([txt('*aquí*', 130), txt('antes de pagar', 76)]), txt('escribe *HACOO180*', 96), txt('solicitar', 96), txt('*-70,94 €*', 130), vstack([txt('hasta *180 €*', 110), txt('productos seleccionados', 62), txt('guárdalo', 62, em='check')])]
    def draw(fr, i, u, t, r):
        if i == 0:
            d0 = SEGT[0][1]; fr[:] = 255; k = min(len(Q), int(max(0, t - .05) / (d0 * .6) * len(Q)))
            put(fr, BARS[k], 540, 640); on = t > d0 * .8
            for j, b in enumerate(R0): put(fr, RON if on and j == 3 else b, 540, 780 + 116 * j, 1, min(1, max(0, (t - .15 * j - .2) / .2)))
            put(fr, HT, 540, 400, pop(t / .25) if t < .25 else 1)
            if on: put(fr, HANDI, 800, 1190, 1 - .16 * max(0, np.sin(min(1, (t - d0 * .8) / .4) * np.pi)))
            return
        if i == 1: rect(fr, (25, 640, 1155, 742), u / .3); put(fr, C[0], 540, 860, pop(u / .2))
        if i == 2: rect(fr, (25, 640, 1155, 742), 1); put(fr, C[1], 540, 860, pop(u / .2))
        if i == 3: put(fr, C[2], 540, 860, pop(u / .2)); hand(fr, 960, 690, u)
        if i == 4: rect(fr, (15, 1015, 1165, 1095), u / .3); put(fr, C[3], 540, 1050, pop(u / .2))
        if i == 5 and r > 9.1: rect(fr, (20, 928, 1160, 1335), (r - 9.1) / .4)
        if i == 5: put(fr, C[4], 540, 1330, pop(u / .2))

elif ID == 'G4':    # LISTA: se va marcando sola
    REC = LE; SEG = [("Antes de pagar en Hacoo, repasa esta lista.", .3, 1.0), ("Busca la casilla del cupón,", 1.0, 2.4), ("escribe ele, e, dieciocho,", 2.5, 4.75), ("toca solicitar,", 4.75, 5.68), ("y comprueba que baja el total.", 5.75, 7.0), ("De setenta y siete, a sesenta y tres con cincuenta y cinco. Guárdate la lista.", 7.0, 7.3)]
    IT = ['buscar la casilla del cupón', 'escribir LE18', 'tocar solicitar', 'comprobar el total']
    def note(n):
        o = card(960, 400, 34, (255, 252, 240, 255)); d = ImageDraw.Draw(o); d.text((70, 48), 'antes de pagar en hacoo', font=F(54), fill=(20, 20, 20))
        for k, s in enumerate(IT):
            y = 142 + 70 * k
            if k < n: o.alpha_composite(emo('check', 50), (70, y))
            else: d.rounded_rectangle((72, y + 2, 118, y + 48), 12, outline=(150, 145, 130), width=5)
            f = F(46, 600); d.text((142, y - 4), s, font=f, fill=(150, 145, 130) if k < n else (30, 30, 30))
            if k < n: d.line((142, y + 28, 142 + f.getlength(s), y + 28), fill=(150, 145, 130), width=4)
        return o
    N = [note(k) for k in range(5)]; HK = vstack([txt('no pagues', 124), txt('en *hacoo* sin esto', 104)]); C = [None, txt('casilla del cupón', 92), txt('escribe *LE18*', 96), txt('solicitar', 96), txt('*-13,95 €*', 130), vstack([txt('77,50 €', 84), txt('*63,55 €*', 140), txt('guárdate la lista', 62, em='n_pin')])]
    def draw(fr, i, u, t, r):
        m = ease((t - SEGT[1][0]) / .35)
        if m < 1: fr[:] = (fr * (.5 + .5 * m)).astype(np.uint8)
        n = max(0, i - 1) + (1 if i >= 1 and u > SEGT[i][1] * .75 else 0); n = min(4, n)
        if m > 0: cv2.rectangle(fr, (0, int(150)), (W, 575), (244, 244, 244), -1) if m >= 1 else None
        put(fr, N[n], 540, 880 + (355 - 880) * m, 1.04 - .04 * m)
        if m <= 0: put(fr, HK, 540, 500, pop(t / .25))
        if i == 1 and r > 1.75: rect(fr, (20, 862, 1160, 950), (r - 1.75) / .3)
        if i == 2: rect(fr, (20, 862, 1160, 950), 1)
        if i == 3: hand(fr, 1030, 905, u)
        if i >= 4: rect(fr, (15, 1365, 1165, 1455), u / .3 if i == 4 else 1)
        if i >= 1: put(fr, C[i], 540, 1165 if i < 4 else 1300, pop(u / .2))

elif ID == 'G5':    # CRONÓMETRO (FR): cuánto se tarda en poner el código
    TC = float(os.environ.get('TC', 5.67)); REC = FR; SEOT = 'code promo hacoo décembre 2026'
    SEG = [("Combien de temps pour mettre un code promo Hacoo ? Chrono !", .3, 1.35), ("Je tape cent vingt Hacoo dans la case du code promo, tout attaché, et j'appuie sur appliquer.", 1.4, TC), (f"Stop ! Quatre secondes, et le total a changé.", TC + .02, TC + .13), ("Moins cent pour cent, jusqu'à cent vingt, sur des produits sélectionnés.", 5.9, 6.7), ("Garde le code pour ta prochaine commande.", 6.7, 6.75)]
    REAL = 1
    def chrono(v, on):
        o = card(560, 190, 95, (20, 20, 24, 255)); d = ImageDraw.Draw(o); d.ellipse((66, 92, 124, 150), fill=RED if on else GRN)
        s = f'{v:04.1f}'.replace('.', ','); f = F(130)
        for k, ch in enumerate(s): d.text((200 + 78 * k + (0 if k < 3 else -34) - (0 if k < 2 else 0), 121), ch, font=f, fill='white', anchor='mm')
        d.text((505, 136), 's', font=F(64), fill=(180, 180, 185), anchor='mm'); return o
    CH = {}
    def ch(v, on):
        k = (round(v, 1), on)
        if k not in CH: CH[k] = chrono(*k)
        return CH[k]
    HT = vstack([txt('combien de temps', 104), txt('pour un code *hacoo* ?', 104)]); C = [None, txt('je tape *120HACOO*', 92), vstack([txt('stop', 130, em='check'), txt('le total a changé', 80)]), vstack([txt('*-100 %*', 140), txt("jusqu'à 120", 88), txt('produits sélectionnés', 60)]), vstack([txt('*120HACOO*', 130), txt('garde-le', 76, em='n_pin')])]
    def draw(fr, i, u, t, r):
        v = 0 if i == 0 else (max(0, r - 1.45) if i == 1 else TC - 1.45)
        if i == 0: fr[:] = (fr * .5).astype(np.uint8); put(fr, HT, 540, 760, pop(t / .25)); put(fr, ch(0, True), 540, 1000, pop((t - .3) / .2) if t > .3 else .01); return
        put(fr, ch(v, i == 1), 540, 300, 1.12 if i == 2 and u < .15 else 1)
        if i == 1: rect(fr, (30, 690, 1150, 790), u / .3); put(fr, C[1], 540, 1130, pop(u / .2)); 
        if i == 1 and r > TC - .5: hand(fr, 980, 740, r - TC + .5)
        if i == 2: rect(fr, (15, 1200, 1165, 1292), u / .3); put(fr, C[2], 540, 1160, pop(u / .2))
        if i >= 3:
            if r > 6.2: rect(fr, (10, 928, 1170, 1328), (r - 6.2) / .3)
            put(fr, C[i], 540, 1250, pop(u / .2))

elif ID == 'G6':    # CONTADOR: el precio grande arriba baja en directo
    REC = LE; SEG = [("Mira cómo baja este pedido de Hacoo.", .3, 1.9), ("Ahora mismo marca setenta y siete con cincuenta.", 1.9, 2.4), ("Pongo ele, e, dieciocho en el cupón,", 2.5, 4.75), ("solicitar,", 4.75, 5.68), ("y baja a sesenta y tres con cincuenta y cinco.", 5.75, 7.3), ("Son trece con noventa y cinco menos. Guárdalo para tu próximo pedido.", 7.3, 7.35)]
    PR = {}
    def price(v, st):
        k = (round(v, 2), st)
        if k not in PR:
            o = card(760, 236, 46, (20, 20, 24, 255)); d = ImageDraw.Draw(o); d.text((410, 70), 'total del pedido', font=F(42, 600), fill=(170, 170, 178), anchor='mm')
            d.text((410, 172), f'{v:.2f} €'.replace('.', ','), font=F(150), fill=(255, 255, 255) if st == 0 else (74, 222, 128), anchor='mm'); PR[k] = o
        return PR[k]
    HK = vstack([txt('mira cómo baja', 116), txt('mi pedido de *hacoo*', 100)]); C = [None, txt('sin código', 92), txt('escribo *LE18*', 96), txt('solicitar', 96), txt('*-18 %*', 140), vstack([txt('*-13,95 €*', 130), txt('código LE18', 84), txt('guárdalo', 62, em='n_pin')])]
    def draw(fr, i, u, t, r):
        m = ease((t - SEGT[1][0]) / .3)
        if m < 1: fr[:] = (fr * (.5 + .5 * m)).astype(np.uint8)
        else: cv2.rectangle(fr, (0, 190), (W, 575), (244, 244, 244), -1)
        k = ease(u / 1.1) if i == 4 else (1 if i > 4 else 0); v = 77.5 - 13.95 * k
        put(fr, price(v, 1 if i >= 4 else 0), 540, 900 + (385 - 900) * m, 1 + (.05 if i == 4 and u < 1.1 else 0))
        if m <= 0: put(fr, HK, 540, 610, pop(t / .25))
        if i == 1: rect(fr, (15, 1330, 1165, 1425), u / .3)
        if i == 2: rect(fr, (20, 862, 1160, 950), u / .3)
        if i == 3: hand(fr, 1030, 905, u)
        if i >= 4: rect(fr, (15, 1365, 1165, 1455), u / .3 if i == 4 else 1)
        if i >= 1: put(fr, C[i], 540, 1185 if i < 4 else 1300, pop(u / .2))

# ---------- montaje ----------
RC = Rec(*REC); SEGT = []; t0 = .1; V = []
for s, a, b in SEG:
    p = tts(s, VS); dv = adur(p); lim = 1.0 if ID == 'G5' and s.startswith('Je tape') else 1.45
    d = max(dv + .07, (b - a) / lim); V.append((t0, p)); SEGT.append((t0 if SEGT else 0, d + (0 if SEGT else .1))); t0 += d
DUR = t0 + .45; print(ID, 'dur', round(DUR, 2), [(round(a, 2), round(d, 2), round(adur(p), 2)) for (a, d), (_, p) in zip(SEGT, V)])
SEO = txt(SEOT, 36, w=700)
def frame(t):
    i = max(k for k in range(len(SEGT)) if t >= SEGT[k][0] or k == 0); a, d = SEGT[i]; u = t - a; _, r0, r1 = SEG[i]
    sp = 1.0 if ID == 'G5' and i == 1 else max(.9, min(1.45, (r1 - r0) / d)); r = min(r1, r0 + u * sp)
    fr = full(RC.get(r)) if ID != 'G2' else np.zeros((H, W, 3), np.uint8); draw(fr, i, u, t, r)
    put(fr, SEO, 540, 95 if ID == 'G2' else 150, 1, .9); return fr
if len(sys.argv) > 3:
    ts = [SEGT[k][0] + SEGT[k][1] * f for k in range(len(SEGT)) for f in (.35, .92)]
    ims = [cv2.resize(frame(t), (360, 640), interpolation=cv2.INTER_AREA) for t in ts]; cv2.imwrite(f'/tmp/t_{ID}.jpg', cv2.hconcat(ims[:6]) if len(ims) <= 6 else cv2.vconcat([cv2.hconcat((ims + [ims[0] * 0] * 6)[:6]), cv2.hconcat((ims + [ims[0] * 0] * 6)[6:12])])); sys.exit()
wav = f'/tmp/{ID}.wav'; cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-t', str(DUR), '-i', 'anullsrc=r=48000:cl=stereo']
for _, p in V: cmd += ['-i', p]
fl = ';'.join(f'[{k + 1}:a]adelay={int(a * 1000)}:all=1[d{k}]' for k, (a, _) in enumerate(V)) + ';[0:a]' + ''.join(f'[d{k}]' for k in range(len(V))) + f'amix=inputs={len(V) + 1}:normalize=0:duration=first[o]'
subprocess.run(cmd + ['-filter_complex', fl, '-map', '[o]', wav], check=True)
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav, '-vf', 'unsharp=5:5:0.35:3:3:0,scale=out_color_matrix=bt709', '-c:v', 'libx264', '-preset', 'medium', '-profile:v', 'high', '-b:v', '12M', '-maxrate', '15M', '-bufsize', '24M', '-g', '60', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-ar', '44100', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for n in range(int(DUR * FPS)): p.stdin.write(frame(n / FPS).tobytes())
p.stdin.close(); p.wait(); print('ok', OUT)
