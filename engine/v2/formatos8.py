"""Formatos 8 (25 dic): buscador que escribe + carrito de 4 productos, uno a uno, con el total sumando. Voz en una toma (w3/guion.py).
Uso: python3 formatos8.py out.mp4 [t1,t2,... -> fotogramas en /tmp/f8.jpg]"""
import sys, os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lib5.py')).read())
OUT = sys.argv[1]; V = '/home/claude/w3/v/N_en'; SP = 1.08; WHT = (255, 255, 255)
TL = json.load(open(V + '.tl.json')); E = {c['k']: c['a'] / SP for c in TL['c']}; DUR = TL['dur'] / SP
c = cv2.VideoCapture(D + 'en120b.mp4'); FR = []; ANC = []
for n in range(int(60 * 12.2)):
    ok, f = c.read(); t = n / 60
    if not ok: break
    if n % 2: continue
    a = 0
    if 2.9 < t < 9.4:
        col = f[700:1150, 912].astype(int); r = np.where((col[:, 2] > 200) & (col[:, 1] < 110))[0]; a = 739 + (r.min() + r.max()) // 2 if len(r) > 40 else (ANC[-1] if ANC else 913)
        y0, y1 = a - 363, a - 166; f[y0:y1, 20:1110] = np.median(f[y0:y0 + 4, 20:1110].reshape(-1, 3), axis=0)   # direccion tapada en liso
    FR.append(f); ANC.append(a)
def rec(t): i = min(len(FR) - 1, max(0, int(round(t * 30)))); return FR[i], ANC[i]
CART = FR[45].copy(); CART[195:262, 150:900] = 255; CART[300:425, 400:800] = CART[300:301, 300:301]
ROWS = [(465, 865), (885, 1285), (1305, 1705), (1725, 2125)]; PR = [50.90, 33.75, 36.77, 17.34]; NM = ['football boots', 'high-tops', 'trainers', 'beanie']
eu = lambda v: f'{v:.2f}'.replace('.', ',') + ' €'
TX = {}
def T_(s, z, **k):
    q = (s, z, str(k))
    if q not in TX: TX[q] = txt(s, z, WHT, WHT, **k)
    return TX[q]
# ---- barra de busqueda ----
Q = [(0.0, 'hacoo discount code'), (E['box'], 'how to use hacoo code'), (E['type'] + .1, 'hacoo code 120HACOO'), (E['max'], 'hacoo coupon code december 2026')]
SUG = ['hacoo discount code', 'hacoo discount code 120€', 'hacoo discount code december 2026', 'hacoo discount code how to use']
PICK = E['look'] - .42; BF = F(46, 600); BT = F(46, 800)
def lens(d, x, y, r, col): d.ellipse((x - r, y - r, x + r, y + r), outline=col, width=6); d.line((x + r * .7, y + r * .7, x + r * 1.55, y + r * 1.55), fill=col, width=7)
def bar(t):
    i = max(k for k in range(len(Q)) if t >= Q[k][0]); t0, s = Q[i]; u = t - t0; n = min(len(s), int(u / (.052 if i == 0 else .03)) + (3 if i == 0 else 0)); s = s[:n]; cur = int(t * 2.4) % 2 == 0 or n < len(Q[i][1]); return s, cur
_b = {}
def barim(s, cur):
    if (s, cur) not in _b:
        o = Image.new('RGBA', (980, 118), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.rounded_rectangle((2, 2, 977, 115), 30, fill=(255, 255, 255, 255), outline=(205, 207, 212, 255), width=3); lens(d, 58, 54, 19, (70, 72, 80)); d.text((108, 28), s, font=BT, fill=(18, 18, 22)); w = BT.getlength(s)
        if cur: d.rounded_rectangle((112 + w, 30, 117 + w, 88), 2, fill=(254, 44, 85))
        d.text((800, 30), 'Search', font=F(44, 700), fill=(254, 44, 85)) if w < 660 else None
        _b[(s, cur)] = o
    return _b[(s, cur)]
def sug(n, hot):
    k = ('S', n, hot)
    if k not in _b:
        o = Image.new('RGBA', (980, 96 * 4 + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.rounded_rectangle((2, 2, 977, 20 + 96 * n - 2), 30, fill=(255, 255, 255, 255), outline=(205, 207, 212, 255), width=3)
        for j in range(n):
            y = 10 + 96 * j
            if j == hot: d.rounded_rectangle((12, y + 4, 967, y + 90), 20, fill=(238, 239, 242))
            lens(d, 58, y + 44, 15, (140, 143, 150)); a, b = SUG[j][:19], SUG[j][19:]; d.text((108, y + 20), a, font=BT, fill=(18, 18, 22)); d.text((108 + BT.getlength(a), y + 20), b, font=BF, fill=(95, 98, 106))
        _b[k] = o
    return _b[k]
# ---- camara: (cx, cy) en coordenadas de la grabacion, zoom y altura en pantalla donde cae cy ----
def warp(g, cx, cy, z, sy):
    k = S * z; hw = 540 / k; cx = min(1180 - hw, max(hw, cx)) if z >= 1 else 590
    M = np.float32([[k, 0, 540 - k * cx], [0, k, sy - k * cy]]); return cv2.warpAffine(g, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), (lambda x, y: (k * x + 540 - k * cx, k * y + sy - k * cy))
mix = lambda a, b, u: tuple(p + (q - p) * u for p, q in zip(a, b))
def rbox(fr, a, b, u):
    if u <= .03: return
    x0, x1 = max(10, a[0]), min(W - 10, b[0]); p = np.array([[x0, a[1]], [x1, a[1]], [x1, b[1]], [x0, b[1]], [x0, a[1]]], float); L = np.abs(np.diff(p, axis=0)).sum(1); left = L.sum() * ease(u); q = [p[0]]
    for m, n, l in zip(p, p[1:], L):
        if left >= l: q.append(n); left -= l
        else: q.append(m + (n - m) * left / l); break
    cv2.polylines(fr, [np.int32(q)], False, (40, 30, 235), 9, cv2.LINE_AA)
IT = [E['i1'], E['i2'], E['i3'], E['i4']]; SW = E['box'] - .16
def cart(t):
    K = [(0, (590, 1290, 1.0, 1000)), (E['look'] - .1, (590, 1180, 1.04, 1010))] + [(IT[i] - .12, (330, (ROWS[i][0] + ROWS[i][1]) / 2, 1.36, 700)) for i in range(4)] + [(E['sum'] - .1, (590, 2010, 1.02, 1060))]
    v = K[0][1]
    for a, b in K[1:]: v = mix(v, b, ease((t - a) / .34))
    fr, P = warp(CART, v[0], v[1] - 14 * np.sin(t * .8), v[2] * (1 + .012 * np.sin(t * 1.1)), v[3])
    if IT[0] - .12 < t < E['sum'] + .1:         # foco sobre el producto que toca
        i = max([k for k in range(4) if t >= IT[k] - .12]); a = ROWS[i]
        if i: m = ease((t - IT[i] + .12) / .3); a = mix(ROWS[i - 1], a, m)
        k = ease((t - IT[0] + .12) / .2) * (1 - ease((t - E['sum'] + .1) / .2)); y0, y1 = [int(max(0, min(H, P(0, y)[1]))) for y in a]; dk = cv2.convertScaleAbs(fr, alpha=1 - .66 * k); dk[y0:y1] = fr[y0:y1]; fr = dk
    if t < IT[0]:
        if t < PICK + .16: fr = cv2.convertScaleAbs(fr, alpha=.62 + .38 * ease((t - PICK) / .16))
        c1 = vstack([T_('hacoo', 190), T_('discount code', 128), T_('120 €', 170)], -22) if 'H' not in TX else TX['H']; TX['H'] = c1; put(fr, c1, 540, 1010 if t < PICK else 1010, 1, 1 if t < E['look'] - .02 else 0)
        if t >= E['look'] - .02: put(fr, T_('watch', 150), 540, 960); put(fr, T_('this basket', 150, em='n_bag'), 540, 1120)
    elif t < E['sum']:
        i = max(k for k in range(4) if t >= IT[k]); v0 = sum(PR[:i]); v1 = sum(PR[:i + 1]); u = ease((t - IT[i]) / .4)
        put(fr, T_(NM[i], 104), 540, 1110); put(fr, txt(eu(v0 + (v1 - v0) * u), 190, WHT, WHT), 540, 1275); put(fr, T_('total so far', 60), 540, 1405)
    else:
        a, b = P(420, 2300), P(790, 2425); rbox(fr, a, b, (t - E['sum'] - .15) / .3); put(fr, T_('4 items', 110, em='n_bag'), 540, 700); put(fr, T_('138,76 €', 200), 540, 870)
    return fr
LET = [5.8, 6.07, 6.33, 6.6, 6.87, 7.13, 7.4, 7.65]; CODE = '120HACOO'
def codeim(n):
    if ('C', n) not in TX:
        f = F(176, 800); w = f.getlength(CODE); o = Image.new('RGBA', (int(w) + 60, 260), (0, 0, 0, 0)); ImageDraw.Draw(o).text((30, 20), CODE[:n], font=f, fill='white', stroke_width=16, stroke_fill='black'); TX[('C', n)] = o
    return TX[('C', n)]
def check(t):
    ty0, ty1 = E['type'], E['tap'] - .1; tp = E['tap'] + .3; of = E['off'] - .06
    if t < ty0: r = 3.6 + max(0, (t - SW - .5)) * 1.0; r = min(r, 5.6)
    elif t < ty1: r = 5.62 + (7.75 - 5.62) * (t - ty0) / (ty1 - ty0)
    elif t < of: r = 7.8 + .3 * (t - ty1) / (of - ty1)
    else: r = min(8.38 + (t - of) * .75, 8.95)
    g, a = rec(r); fld = (20, a - 53, 1160, a + 72)
    A = lambda dy, z, sy, cx=590: (cx, a + dy, z, sy)
    K = [(0, A(230, 1.0, 800)), (E['box'] + .5, A(20, 1.05, 560, 590)), (E['tap'] - .15, A(60, 1.02, 600, 590)), (of, A(400, 1.06, 700, 590)), (E['now'] - .1, A(440, 1.09, 720, 590))]
    v = K[0][1]
    for q, b in K[1:]: v = mix(v, b, ease((t - q) / .4))
    fr, P = warp(g, v[0], v[1], v[2] * (1 + .012 * np.sin(t * 1.1)), v[3])
    if t < of:
        k = ease((t - E['box'] - .55) / .3); y0, y1 = int(P(0, fld[1])[1]), int(P(0, fld[3])[1])
        if k > 0 and t < ty0 + .1: k *= 1 - ease((t - ty0) / .1); d = cv2.convertScaleAbs(fr, alpha=1 - .5 * k); d[y0:y1] = fr[y0:y1]; fr = d
        rbox(fr, P(fld[0], fld[1]), P(fld[2], fld[3]), (t - E['box'] - .6) / .35)
    if t < ty0: put(fr, vstack([T_('go to the', 120), T_('coupon box', 150)], -20) if 'B' not in TX else TX['B'], 540, 1130)
    elif t < E['tap']:
        n = sum(r >= l for l in LET); put(fr, codeim(n), 540, 1010) if n else None
        if n < 8: put(fr, T_('all one word', 66), 540, 860)
    elif t < of:
        put(fr, T_('apply', 170), 540, 1080); x, y = P(972, a); q = max(0, min(1, (t - tp + .22) / .3)); put(fr, HANDI, min(990, x + 50), y + 72 + 60 * (1 - ease((t - E['tap']) / .22)), 1 - .2 * np.sin(q * np.pi), min(1, (t - E['tap']) * 8))
    elif t < E['now']:
        rbox(fr, P(15, a + 325), P(1165, a + 419), (t - of - .1) / .3); put(fr, T_('-120 €', 250), 540, 1120)
    else:
        rbox(fr, P(15, a + 422), P(1165, a + 520), (t - E['now']) / .3); u = ease((t - E['now'] - .02) / .75); put(fr, txt(eu(138.76 - 120 * u), 220, WHT, WHT), 540, 1150); put(fr, T_('order total', 66), 540, 1310)
    f = t - of
    if 0 <= f < .45: fr = cv2.addWeighted(fr, 1 - .34 * (1 - f / .45), np.full_like(fr, (110, 200, 60)), .34 * (1 - f / .45), 0)   # destello verde al aplicar
    return fr
def card_(t):
    g, _ = rec(10.45 + min(1.4, (t - E['max']) * .4)); v = mix((590, 1150, 1.0, 640), (560, 1150, 1.12, 640), ease((t - E['max']) / 3)); fr, P = warp(g, *v); y = ease((t - E['max'] - .3) / .35)
    rbox(fr, P(12, 968), P(1168, 1320), y)
    if t < E['fin']: put(fr, vstack([T_('max 120 €', 160), T_('selected products', 92)], -10) if 'M' not in TX else TX['M'], 540, 1080)
    else: put(fr, T_('save it', 190), 540, 1050); put(fr, T_('120HACOO', 110, em='n_pin'), 540, 1215)
    return fr
def swipe(a, b, u):                               # barrido lateral con desenfoque de movimiento
    x = int(W * ease(u)); fr = np.hstack([a[:, x:], b[:, :x]]); k = int(8 + 110 * np.sin(np.pi * u)); return cv2.blur(fr, (k, 1))
def scene(t):
    if t < SW: return cart(t)
    if t < SW + .26: return swipe(cart(SW), check(t), (t - SW) / .26)
    m = E['max'] - .16
    if t < m: return check(t)
    if t < m + .26: return swipe(check(m), card_(t), (t - m) / .26)
    return card_(t)
def frame(t):
    fr = scene(t); s, cur = bar(t); o = barim(s, cur); put(fr, o, 540, 205)
    if t < PICK + .14:
        n = 1 + min(3, int(t / .16)); al = 1 - ease((t - PICK) / .14); hot = 0 if t > PICK - .28 else -1; put(fr, sug(n, hot), 540, 205 + 66 + 202, 1, al)
        if t > PICK - .4: q = max(0, min(1, (t - PICK + .22) / .26)); put(fr, HANDI, 760, 205 + 66 + 100, 1 - .2 * np.sin(q * np.pi), al)
    return fr
if len(sys.argv) > 2:
    ims = [cv2.resize(frame(float(x)), (360, 640), interpolation=cv2.INTER_AREA) for x in sys.argv[2].split(',')]
    while len(ims) % 7: ims.append(ims[0] * 0)
    cv2.imwrite('/tmp/f8.jpg', cv2.vconcat([cv2.hconcat(ims[i:i + 7]) for i in range(0, len(ims), 7)])); print({k: round(v, 2) for k, v in E.items()}, round(DUR, 2)); sys.exit()
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', V + '.wav', '-af', f'atempo={SP},apad', '-vf', 'unsharp=5:5:0.35:3:3:0,scale=out_color_matrix=bt709', '-t', f'{DUR:.2f}', '-c:v', 'libx264', '-preset', 'medium', '-profile:v', 'high', '-b:v', '13M', '-maxrate', '16M', '-bufsize', '26M', '-g', '60', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-ar', '44100', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for n in range(int(DUR * 30)): p.stdin.write(frame(n / 30).tobytes())
p.stdin.close(); p.wait(); print('ok', OUT, round(DUR, 1))
