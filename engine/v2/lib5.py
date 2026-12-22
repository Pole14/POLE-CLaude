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
    q = p[:-4] + '_t2.wav'
    if not os.path.exists(q):
        tr = 'silenceremove=start_periods=1:start_threshold=-45dB'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-af', f'{tr},areverse,{tr},areverse,silenceremove=stop_periods=-1:stop_duration=0.16:stop_threshold=-38dB,loudnorm=I=-14:TP=-1.5', '-ar', '48000', '-ac', '2', q], check=True)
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
    def __init__(s, f, cover): s.src = f; s.c = cv2.VideoCapture(D + f); s.fps = s.c.get(5); s.n = -1; s.f = None; s.cover = cover
    def get(s, t):
        i = int(round(t * s.fps))
        if i < s.n: s.c.set(cv2.CAP_PROP_POS_FRAMES, i); s.n = i - 1
        while s.n < i:
            ok, g = s.c.read(); s.n += 1
            if not ok: break
            s.f = g
            if s.src == 'se25.mp4' and s.n / s.fps > 8.95: g[505:519, 30:1000] = g[521:535, 30:1000]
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

