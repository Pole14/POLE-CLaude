"""Checkout con UI de juego de Roblox (18 dic): letras gordas Rubik Black con degradado, contorno del mismo tono y sombra dura;
gancho con rayos, grabación en ventana de tienda, tecleo letra a letra, "reveal" al aplicar y carta de premio final.
Uso: python3 roblox2.py config.json out.mp4   (necesita EL_KEY_FILE). Versión configurable de roblox1."""
import cv2, numpy as np, subprocess, os, sys, json, hashlib, urllib.request, math, tempfile
from PIL import Image, ImageDraw, ImageFont

C = json.load(open(sys.argv[1])); OUT = sys.argv[2]
W, H, FPS = 1080, 1920, 30
D = '/home/claude/pole-claude/engine/v2/'
REC = D + C['rec']
FONT = '/home/claude/pole-claude/fonts/Rubik.ttf'
EMO = '/home/claude/pole-claude/engine/emo/'
CODE = C['code']
SEO = C['seo']

# ---------- tiempos ----------
T_HOOK = 2.5                      # gancho
A_IN, A_OUT = C['A']            # tramo A de la grabación (tecleo)
B_IN, B_OUT = C['B']           # tramo B (tocar solicitar -> aplicado)
T_B = T_HOOK + (A_OUT - A_IN)     # 6.1
REC_APPLY = C['apply']
T_APPLY = T_B + (REC_APPLY - B_IN)  # 6.95
FREEZE = 2 / FPS
T_FINAL = T_APPLY + C.get('reward', 1.35)
DUR = T_FINAL + C.get('final', 2.2)
KEYS = C['keys']   # pulsaciones medidas en la grabación
KEYT = [T_HOOK + (k - A_IN) for k in KEYS]

def rec_time(t):
    if t < T_B: return A_IN + (t - T_HOOK)
    if t < T_APPLY: return B_IN + (t - T_B)
    if t < T_APPLY + FREEZE: return REC_APPLY
    return min(B_OUT, REC_APPLY + (t - T_APPLY - FREEZE))

# ---------- texto estilo juego ----------
def font(sz):
    f = ImageFont.truetype(FONT, sz); f.set_variation_by_axes([900]); return f
PAL = {'yellow': ((255, 246, 140), (255, 170, 0), (105, 52, 8)),
       'white': ((255, 255, 255), (205, 232, 255), (16, 34, 92)),
       'cyan': ((215, 255, 255), (20, 190, 255), (10, 42, 112)),
       'green': ((215, 255, 170), (40, 196, 64), (12, 82, 28)),
       'gold': ((255, 236, 120), (245, 150, 0), (100, 50, 5))}
def gtext(text, sz, pal, maxw=990):
    top, bot, dark = PAL[pal]
    while True:
        f = font(sz); bb = f.getbbox(text); sw = max(7, sz // 8); tw = bb[2] - bb[0]
        if tw + 2 * sw + 24 <= maxw or sz < 30: break
        sz -= 4
    sh = max(7, min(12, sz // 12)); pad = sw + 10
    w = tw + 2 * pad; h = (bb[3] - bb[1]) + 2 * pad + sh; ox, oy = pad - bb[0], pad - bb[1]
    mo = Image.new('L', (w, h)); ImageDraw.Draw(mo).text((ox, oy), text, font=f, fill=255, stroke_width=sw, stroke_fill=255)
    mi = Image.new('L', (w, h)); ImageDraw.Draw(mi).text((ox, oy), text, font=f, fill=255)
    mo = np.array(mo).astype(np.float32) / 255; mi = np.array(mi).astype(np.float32) / 255
    shm = np.zeros_like(mo); shm[sh:] = mo[:-sh]
    out = np.zeros((h, w, 4), np.float32)
    def lay(col, a):
        col = np.asarray(col, np.float32)
        out[..., :3] = out[..., :3] * (1 - a[..., None]) + (col if col.ndim == 1 else col) * a[..., None]
        out[..., 3] = np.maximum(out[..., 3], a)
    lay(tuple(int(c * 0.6) for c in dark), shm)
    lay(dark, mo)
    g0, g1 = pad, h - pad - sh
    u = np.clip((np.arange(h) - g0) / max(1, g1 - g0), 0, 1)[:, None, None]
    grad = np.array(top, np.float32) * (1 - u) + np.array(bot, np.float32) * u
    lay(np.broadcast_to(grad, (h, w, 3)), mi)
    o = out.copy(); o[..., :3] = o[..., :3][..., ::-1]   # a BGR
    o[..., 3] *= 255
    return o.astype(np.uint8)

def emo(name, size):
    im = Image.open(EMO + name).convert('RGBA').resize((size, size), Image.LANCZOS)
    a = np.array(im); return np.dstack([a[..., 2], a[..., 1], a[..., 0], a[..., 3]])
def hcat(*ims, gap=8):
    h = max(i.shape[0] for i in ims); w = sum(i.shape[1] for i in ims) + gap * (len(ims) - 1)
    o = np.zeros((h, w, 4), np.uint8); x = 0
    for i in ims: y = (h - i.shape[0]) // 2; o[y:y + i.shape[0], x:x + i.shape[1]] = i; x += i.shape[1] + gap
    return o

# ---------- animación ----------
def ease_out(u): u = min(1, max(0, u)); return 1 - (1 - u) ** 3
def smooth(u): u = min(1, max(0, u)); return u * u * u * (u * (u * 6 - 15) + 10)
def pop(t, d=0.25, peak=1.15):
    if t < 0: return 0.0
    u = t / d
    if u >= 1: return 1.0
    if u < 0.6: return peak * ease_out(u / 0.6)
    return peak + (1 - peak) * smooth((u - 0.6) / 0.4)
def bounce(t, d=0.42):   # palabra clave: rebote más fuerte
    if t < 0: return 0.0
    u = t / d
    if u >= 1: return 1.0
    pts = [(0, 0), (0.42, 1.32), (0.68, 0.9), (0.86, 1.04), (1, 1)]
    for (a, va), (b, vb) in zip(pts, pts[1:]):
        if u <= b: return va + (vb - va) * smooth((u - a) / (b - a))
    return 1.0
def tilt(t, d, s): return s * 4 * (1 - smooth(t / d)) if t >= 0 else s * 4

def put(fr, img, cx, cy, sc=1.0, rot=0.0, alpha=1.0):
    if sc <= 0.02 or alpha <= 0.01: return
    h, w = img.shape[:2]; side = int(math.hypot(w, h) * sc) + 4
    M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, sc); M[0, 2] += side / 2 - w / 2; M[1, 2] += side / 2 - h / 2
    t = cv2.warpAffine(img, M, (side, side), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    x0, y0 = int(cx - side / 2), int(cy - side / 2)
    xs, ys, xe, ye = max(0, x0), max(0, y0), min(W, x0 + side), min(H, y0 + side)
    if xs >= xe or ys >= ye: return
    s = t[ys - y0:ye - y0, xs - x0:xe - x0]; a = s[..., 3:4].astype(np.float32) / 255 * alpha
    r = fr[ys:ye, xs:xe]; r[:] = (r * (1 - a) + s[..., :3] * a).astype(np.uint8)

# ---------- piezas fijas ----------
def vgrad(c0, c1):
    u = np.linspace(0, 1, H)[:, None, None]
    return np.broadcast_to((np.array(c0) * (1 - u) + np.array(c1) * u), (H, W, 3)).astype(np.uint8).copy()
BG = vgrad(tuple(C['bg'][0]), tuple(C['bg'][1]))    # fondo tienda (BGR)

def make_rays(n=14, R=1500):
    q = R // 2; im = np.zeros((q, q), np.float32); c = q / 2
    yy, xx = np.mgrid[0:q, 0:q]; ang = np.arctan2(yy - c, xx - c); rad = np.hypot(yy - c, xx - c) / c
    wedge = (np.cos(ang * n) > 0.25).astype(np.float32)
    im = wedge * np.clip(1 - rad, 0, 1) ** 1.3
    im = cv2.GaussianBlur(im, (0, 0), 1.5); im = cv2.resize(im, (R, R), interpolation=cv2.INTER_CUBIC)
    o = np.zeros((R, R, 4), np.uint8); o[..., 0] = 170; o[..., 1] = 240; o[..., 2] = 255; o[..., 3] = (im * 120).clip(0, 255).astype(np.uint8)
    return o
RAYS = make_rays()

WX0, WY0, WX1, WY1 = 110, 480, 970, 1390; WW, WH_ = WX1 - WX0, WY1 - WY0; RADI = 40
def window_parts():
    fr = np.zeros((H, W, 4), np.uint8)
    navy = (92, 34, 16, 255); white = (255, 255, 255, 255)
    cv2.rectangle(fr, (0, 0), (1, 1), (0, 0, 0, 0))
    def rrect(img, x0, y0, x1, y1, r, col):
        cv2.rectangle(img, (x0 + r, y0), (x1 - r, y1), col, -1, cv2.LINE_AA); cv2.rectangle(img, (x0, y0 + r), (x1, y1 - r), col, -1, cv2.LINE_AA)
        for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r)): cv2.circle(img, (cx, cy), r, col, -1, cv2.LINE_AA)
    rrect(fr, WX0 - 22, WY0 - 22 + 12, WX1 + 22, WY1 + 22 + 12, RADI + 22, (50, 18, 8, 255))   # sombra dura
    rrect(fr, WX0 - 22, WY0 - 22, WX1 + 22, WY1 + 22, RADI + 22, navy)
    rrect(fr, WX0 - 14, WY0 - 14, WX1 + 14, WY1 + 14, RADI + 14, white)
    mask = np.zeros((H, W), np.uint8); m4 = np.zeros((H, W, 4), np.uint8); rrect(m4, WX0, WY0, WX1, WY1, RADI, (255, 255, 255, 255)); mask = m4[..., 3]
    fr[..., 3][mask > 0] = 0   # hueco para la grabación
    return fr, mask[WY0:WY1, WX0:WX1]
WFRAME, WMASK = window_parts()
WMASKF = (WMASK.astype(np.float32) / 255)[..., None]

# ---------- grabación ----------
class Src:
    def __init__(s): s.c = cv2.VideoCapture(REC); s.fps = s.c.get(5); s.n = -1; s.f = None
    def get(s, rt):
        k = int(round(rt * s.fps))
        if k < s.n: s.c.set(cv2.CAP_PROP_POS_FRAMES, k); s.n = k - 1
        while s.n < k:
            ok, f = s.c.read()
            if not ok: break
            s.f = f; s.n += 1
        return s.f
SRC = Src()
BLURS = C['blurs']   # [x0,y0,x1,y1,t0,t1] en tiempo de grabación
def clean(f, rt=0):
    f = f.copy()
    for x0, y0, x1, y1, b0, b1 in BLURS:
        if not (b0 <= rt <= b1): continue
        r = f[y0:y1, x0:x1]; sm = cv2.resize(r, (max(1, (x1 - x0) // 12), max(1, (y1 - y0) // 12)), interpolation=cv2.INTER_AREA)
        f[y0:y1, x0:x1] = cv2.GaussianBlur(cv2.resize(sm, (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR), (0, 0), 6)
    return f

CT = C['cam_type']; CB = C['cam_b']
CAMK = [(T_HOOK, 1.0, 590, CT[1] + 150), (T_HOOK + 0.5, CT[2], CT[0], CT[1]), (T_B - 0.05, CT[2], CT[0], CT[1]), (T_B + 0.35, CB[2], CB[0], CB[1])]
def cam(t):
    if t <= CAMK[0][0]: return CAMK[0][1:]
    for (a, *va), (b, *vb) in zip(CAMK, CAMK[1:]):
        if t <= b:
            u = smooth((t - a) / (b - a)); return tuple(x + (y - x) * u for x, y in zip(va, vb))
    return CAMK[-1][1:]
def view_M(z, cx, cy):
    s = WW / 1180 * z
    return np.float32([[s, 0, WW / 2 - s * cx], [0, s, WH_ / 2 - s * cy]]), s

# ---------- textos ----------
HK1 = gtext('HACOO', 270, 'yellow', 740); HK2 = gtext(C['hk2'], 130, C.get('hk2pal', 'cyan'), 980)
HK3 = hcat(gtext('(' + C['hk3'], 74, 'white'), emo('check.png', 70), gtext(')', 74, 'white'), gap=-14)
ESCRIBE = gtext(C['write'], 84, 'white')
LET = [gtext(ch, 150, C.get('letpal', 'yellow')) for ch in CODE]
LW = [l.shape[1] - 52 for l in LET]; LX0 = W / 2 - sum(LW) / 2
LETX = [sum(LW[:i]) + LW[i] / 2 for i in range(len(LET))]
def let_off(t):   # el código se recentra suave mientras crece
    k = sum(1 for kt in KEYT if t >= kt)
    if k == 0: return 0
    c = lambda k: W / 2 - sum(LW[:k]) / 2
    if k == 1: return c(1)
    u = smooth((t - KEYT[k - 1]) / 0.15); return c(k - 1) + (c(k) - c(k - 1)) * u
STAMP = gtext(C['stamp'], 104, 'green', 940)
BILL = emo('n_moneyfly.png', 150)
GUARDA = hcat(gtext(C['save'], 96, 'white'), emo('check.png', 88), gap=6)
SEOI = None
def seo_img():
    f = ImageFont.truetype('/home/claude/pole-claude/fonts/tiktoksans_static/tiktok-sans-latin-700-normal.ttf', 36)
    bb = f.getbbox(SEO); im = Image.new('RGBA', (bb[2] + 20, bb[3] + 20), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10, 6), SEO, font=f, fill=(255, 255, 255, 200), stroke_width=2, stroke_fill=(0, 0, 0, 120))
    a = np.array(im); return np.dstack([a[..., 2], a[..., 1], a[..., 0], a[..., 3]])
SEOI = seo_img()

def prize_card():
    cw, ch = 900, 520; im = np.zeros((ch + 40, cw + 40, 4), np.uint8)
    def rr(x0, y0, x1, y1, r, col):
        cv2.rectangle(im, (x0 + r, y0), (x1 - r, y1), col, -1, cv2.LINE_AA); cv2.rectangle(im, (x0, y0 + r), (x1, y1 - r), col, -1, cv2.LINE_AA)
        for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r)): cv2.circle(im, (cx, cy), r, col, -1, cv2.LINE_AA)
    rr(14, 26, cw + 26, ch + 26, 56, (5, 38, 80, 255))          # sombra dura
    rr(14, 14, cw + 26, ch + 14, 56, (8, 50, 105, 255))         # contorno marrón
    rr(26, 26, cw + 14, ch + 2, 46, tuple(C.get('rarity', [0, 175, 255])) + (255,))         # borde de rareza
    inner = np.zeros_like(im); x0, y0, x1, y1 = 50, 50, cw - 10, ch - 22
    rr(x0, y0, x1, y1, 30, (80, 30, 14, 255))
    u = np.clip((np.arange(im.shape[0]) - y0) / (y1 - y0), 0, 1)[:, None]
    g = (np.array([150, 60, 25]) * (1 - u[..., None]) + np.array([70, 22, 10]) * u[..., None]).astype(np.uint8)
    m = (im[..., 0] == 80) & (im[..., 1] == 30) & (im[..., 2] == 14)
    im[..., :3][m] = np.broadcast_to(g, im[..., :3].shape)[m]
    def blit(src, cx, cy):
        h, w = src.shape[:2]; xx, yy = int(cx - w / 2), int(cy - h / 2); a = src[..., 3:4].astype(np.float32) / 255
        r = im[yy:yy + h, xx:xx + w]; r[..., :3] = (r[..., :3] * (1 - a) + src[..., :3] * a).astype(np.uint8); r[..., 3] = np.maximum(r[..., 3], src[..., 3])
    blit(gtext(C['card_label'], 70, 'white'), (cw + 40) / 2, 140)
    blit(gtext(CODE, 190, 'yellow', 800), (cw + 40) / 2, 330)
    return im
CARD = prize_card()
CARD = cv2.resize(CARD, (int(CARD.shape[1] * 0.9), int(CARD.shape[0] * 0.9)), interpolation=cv2.INTER_AREA)

def counter_img(v): return gtext(C['counter_fmt'].format(v=v).replace('.', ','), 150, 'yellow')

# hook: grabación oscurecida (resultado 0 €)
def hook_bg():
    f = clean(SRC.get(7.8)); s = W / 1180; f = cv2.resize(f, (W, int(2556 * s)), interpolation=cv2.INTER_AREA)
    y = int(1000 * s - H / 2); f = f[max(0, y):max(0, y) + H]
    if f.shape[0] < H: f = np.vstack([f, np.zeros((H - f.shape[0], W, 3), np.uint8)])
    return (f * 0.38).astype(np.uint8)
SRC = Src()
CV = D + 'cover/'
def card_img(path, w, h, border=12):
    im = cv2.imread(path); ih, iw = im.shape[:2]; sc = max(w / iw, h / ih); im = cv2.resize(im, (int(iw * sc) + 1, int(ih * sc) + 1), interpolation=cv2.INTER_AREA)
    y = (im.shape[0] - h) // 2; x = (im.shape[1] - w) // 2; im = im[y:y + h, x:x + w]
    o = np.zeros((h + 2 * border + 30, w + 2 * border + 14, 4), np.uint8); r = 28
    def rr(img, x0, y0, x1, y1, r, col):
        cv2.rectangle(img, (x0 + r, y0), (x1 - r, y1), col, -1, cv2.LINE_AA); cv2.rectangle(img, (x0, y0 + r), (x1, y1 - r), col, -1, cv2.LINE_AA)
        for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r)): cv2.circle(img, (cx, cy), r, col, -1, cv2.LINE_AA)
    rr(o, 7, 19, w + 2 * border + 7, h + 2 * border + 19, r + border, (50, 18, 8, 255))
    rr(o, 7, 7, w + 2 * border + 7, h + 2 * border + 7, r + border, (92, 34, 16, 255))
    rr(o, 12, 12, w + 2 * border + 2, h + 2 * border + 2, r + border - 4, (255, 255, 255, 255))
    m = np.zeros((h, w, 4), np.uint8); rr(m, 0, 0, w - 1, h - 1, r, (255, 255, 255, 255)); a = m[..., 3:4].astype(np.float32) / 255
    reg = o[7 + border:7 + border + h, 7 + border:7 + border + w]; reg[..., :3] = (reg[..., :3] * (1 - a) + im * a).astype(np.uint8)
    return o
LOGO = card_img(CV + 'hacoo_logo.png', 250, 250, 12)
PCARDS = [card_img(CV + 'p1.jpg', 250, 380), card_img(CV + 'p2.jpg', 250, 380), card_img(CV + 'p3.jpg', 250, 380)]
CBG = BG
def pop0(t, d=0.3, s0=0.72):   # la portada ya se ve en el fotograma 0
    if t <= 0: return s0
    return s0 + (1 - s0) * bounce(t, d) if t < d else 1.0

RECT = tuple(C['rect'])
def draw_rect(fr, M, u):
    x0, y0 = M @ np.array([RECT[0], RECT[1], 1]); x1, y1 = M @ np.array([RECT[2], RECT[3], 1])
    x0 = max(WX0 + 10, x0 + WX0); x1 = min(WX1 - 10, x1 + WX0); y0 += WY0; y1 += WY0
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
    per = 2 * ((x1 - x0) + (y1 - y0)); left = per * u; path = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        if left >= L: path.append(b); left -= L
        else: path.append((a[0] + (b[0] - a[0]) * left / L, a[1] + (b[1] - a[1]) * left / L)); break
    cv2.polylines(fr, [np.int32(path)], False, (40, 30, 235), 11, cv2.LINE_AA)

# ---------- voz ----------
VO = [(eval(str(a), {'T_APPLY': T_APPLY, 'T_FINAL': T_FINAL, 'T_HOOK': T_HOOK}), s) for a, s in C['vo']]
def tts(text):
    os.makedirs(D + 'vo_cache', exist_ok=True)
    p = D + 'vo_cache/' + hashlib.md5((text + 'rb1.1' + C.get('lang', 'es')).encode()).hexdigest() + '.mp3'
    if not os.path.exists(p) or os.path.getsize(p) < 1000:
        k = open(os.environ['EL_KEY_FILE']).read().strip()
        body = json.dumps({"text": text, "model_id": "eleven_multilingual_v2", "voice_settings": {"stability": 0.4, "similarity_boost": 0.8, "style": 0.35, "speed": 1.1}}).encode()
        r = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/TX3LPaxmHKxFdv7VOQHJ", data=body, headers={'xi-api-key': k, 'Content-Type': 'application/json'})
        data = urllib.request.urlopen(r).read(); open(p, 'wb').write(data)
    return p
tmp = tempfile.mkdtemp()
vps = [(t, tts(s)) for t, s in VO]
ins = ['-stream_loop', '-1', '-ss', str(C.get('music_ss', 0)), '-i', '/home/claude/pole-claude/music/' + C.get('music', 'gone.mp3')]
fl = [f'[0:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,loudnorm=I=-28:TP=-2,apad=whole_dur={DUR},afade=t=out:st={DUR - 0.4}:d=0.4[m]']
for i, (t, p) in enumerate(vps):
    ins += ['-i', p]; fl.append(f'[{i + 1}:a]loudnorm=I=-15:TP=-1.5,adelay={int(t * 1000)}|{int(t * 1000)}[v{i}]')
fl.append('[m]' + ''.join(f'[v{i}]' for i in range(len(vps))) + f'amix=inputs={len(vps) + 1}:normalize=0:duration=first,atrim=0:{DUR}[a]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', '[a]', '-ar', '44100', '-ac', '2', tmp + '/a.wav'], check=True)

# ---------- render ----------
p = subprocess.Popen(['ffmpeg', '-v', 'warning', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', tmp + '/a.wav',
                      '-map', '0:v', '-map', '1:a', '-vf', 'unsharp=5:5:0.35:3:3:0', '-c:v', 'libx264', '-preset', 'slow', '-profile:v', 'high', '-level', '4.2', '-b:v', '12M', '-maxrate', '15M', '-bufsize', '24M', '-g', '60',
                      '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-shortest', OUT], stdin=subprocess.PIPE)
last_M = None; frozen = None
for n in range(int(DUR * FPS)):
    t = n / FPS
    if t < T_HOOK:
        fr = CBG.copy()
        put(fr, RAYS, W / 2, 400, 1.0, -t * 14, 1.0)
        for i, (cx, rot) in enumerate([(265, 7), (540, 0), (815, -7)]):
            put(fr, PCARDS[C.get('cards', [0, 1, 2])[i]], cx, 1080 + (0 if i == 1 else 30), pop0(t - 0.1 * i), rot)
        put(fr, LOGO, W / 2, 330, pop0(t, 0.42), tilt(t, 0.42, -1) * 0.5)
        put(fr, HK2, W / 2, 590, pop0(t - 0.15), tilt(t - 0.15, 0.3, 1))
        put(fr, HK3, W / 2, 720, pop0(t - 0.3), tilt(t - 0.3, 0.3, -1))
    elif t < T_FINAL:
        fr = BG.copy()
        if t < B_OUT - B_IN + T_B + FREEZE:
            z, cx, cy = cam(t); M, s = view_M(z, cx, cy); f = clean(SRC.get(rec_time(t)), rec_time(t))
            view = cv2.warpAffine(f, M, (WW, WH_), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); frozen = (view, M)
        view, M = frozen
        wu = smooth((t - T_HOOK) / 0.18);
        reg = fr[WY0:WY1, WX0:WX1]; reg[:] = (reg * (1 - WMASKF) + view * WMASKF).astype(np.uint8)
        a = WFRAME[..., 3:4].astype(np.float32) / 255; fr[:] = (fr * (1 - a) + WFRAME[..., :3] * a).astype(np.uint8)
        if t < T_HOOK + 0.18:   # la ventana entra con un pequeño pop
            sc = 0.92 + 0.08 * wu; Mz = cv2.getRotationMatrix2D((W / 2, (WY0 + WY1) / 2), 0, sc); fr = cv2.warpAffine(fr, Mz, (W, H), borderMode=cv2.BORDER_REPLICATE)
        if t < T_APPLY:   # tecleo letra a letra
            put(fr, ESCRIBE, W / 2, 250, pop(t - T_HOOK - 0.1), tilt(t - T_HOOK - 0.1, 0.25, 1))
            for i, (l, kt) in enumerate(zip(LET, KEYT)):
                if t >= kt: put(fr, l, let_off(t) + LETX[i], 368, pop(t - kt, 0.18, 1.28))
        else:
            ta = t - T_APPLY
            if ta < 0.3: draw_rect(fr, M, smooth(ta / 0.25))
            else: draw_rect(fr, M, 1)
            yS = -150 + (370 + 150) * ease_out(min(1, (ta - 0.08) / 0.22)) if ta >= 0.08 else -400
            put(fr, STAMP, W / 2, yS, bounce(ta - 0.08, 0.45) if ta < 0.53 else 1.0, -7)
            tc = ta - 0.2
            if tc >= 0:
                v = C['counter_to'] * smooth(min(1, tc / 0.7)); hits = [0.12, 0.24, 0.36, 0.48, 0.6]
                bump = max([max(0, 1 - (tc - h - 0.25) / 0.12) if tc >= h + 0.25 else 0 for h in hits] + [0])
                put(fr, counter_img(v), W / 2, 1290, pop(tc, 0.25, 1.2) * (1 + 0.07 * bump))
                for j, h in enumerate(hits):
                    u = (tc - h) / 0.25
                    if 0 <= u < 1:
                        side = -1 if j % 2 == 0 else 1; x0, y0 = W / 2 + side * 560, 1000 + 50 * j
                        x = x0 + (W / 2 - x0) * ease_out(u); y = y0 + (1290 - y0) * u - 220 * math.sin(u * math.pi)
                        put(fr, BILL, x, y, 1.0 - 0.45 * u, side * 20 * (1 - u), 1.0 if u < 0.8 else (1 - u) / 0.2)
        if T_APPLY <= t < T_APPLY + 0.16:   # flash blanco
            al = 0.75 * (1 - (t - T_APPLY) / 0.16); fr[:] = (fr * (1 - al) + 255 * al).astype(np.uint8)
    else:
        tf = t - T_FINAL; fr = BG.copy()
        put(fr, RAYS, W / 2, 760, 1.1, -t * 14, min(1, tf / 0.25))
        put(fr, CARD, W / 2, 760, bounce(tf, 0.45), tilt(tf, 0.45, 1))
        put(fr, GUARDA, W / 2, 1110, pop(tf - 0.5), tilt(tf - 0.5, 0.25, -1))
        put(fr, SEOI, W / 2, 1250, 1.0, 0, min(1, tf / 0.3) * 0.9)
    try: p.stdin.write(fr.tobytes())
    except BrokenPipeError: print("pipe roto en", n, t, fr.shape, fr.dtype); raise
p.stdin.close(); p.wait(); print('ok', OUT, DUR)
