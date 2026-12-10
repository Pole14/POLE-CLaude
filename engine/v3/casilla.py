"""Vídeo "¿ves esta casilla de cupón? no la ignores" a partir de una captura del checkout.
Uso: python3 casilla.py job.json out.mp4 [--still t1,t2,...]
Cámara que entra en la casilla, foco (resto oscurecido), toque, el código se escribe en la casilla real,
pulsación de APPLY y tarjeta limpia con el resultado. Textos TikTok (tkfont.box / outline). Voz ElevenLabs con tiempos.
"""
import sys, os, json, math, base64, subprocess, urllib.request, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)) + '/'
ROOT = os.path.dirname(os.path.dirname(D.rstrip('/'))) + '/'
sys.path.insert(0, ROOT + 'engine'); import tkfont
J = json.load(open(sys.argv[1])); OUT = sys.argv[2]
W, H, FPS = 1080, 1920, 60
EMO = {os.path.basename(f)[2:-4]: Image.open(f).convert('RGBA') for f in glob.glob(ROOT + 'engine/emo/n_*.png')}
EMO['check'] = Image.open(ROOT + 'engine/emo/check.png').convert('RGBA')
for n, f in {'scream': 'b41', 'wink': 'b35'}.items(): EMO[n] = Image.open(ROOT + f'engine/emo/{f}.png').convert('RGBA')

# ---- base: captura recortada a 9:16 (sin la barra de depuración de abajo) ----
src = Image.open(J['img']).convert('RGB')
cy0 = J.get('crop_y', 150)
base = src.crop((0, cy0, src.width, cy0 + int(src.width * 16 / 9))).resize((W, H), Image.LANCZOS)
sc = W / src.width
def S(b): return [b[0] * sc, (b[1] - cy0) * sc, b[2] * sc, (b[3] - cy0) * sc]
BOX = S(J['box']); FIELD = S(J['field']); BTN = S(J['btn'])

# ---- voz ----
words, disp = [], []
marks = {}
for tok in J['script'].split():
    while tok.startswith('['):
        m = tok[1:tok.index(']')]; marks[m] = len(words); tok = tok[tok.index(']') + 1:]
    if tok: words.append(tok)
text = ' '.join(words)
mp3 = D + 'jobs/' + J['id'] + '.mp3'; ali = D + 'jobs/' + J['id'] + '_ali.json'
if not os.path.exists(ali):
    key = open(os.environ['EL_KEY_FILE']).read().strip()
    body = json.dumps({"text": text, "model_id": "eleven_multilingual_v2", "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.35, "speed": J.get('speed', 1.08)}}).encode()
    r = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{J.get('voice', 'TX3LPaxmHKxFdv7VOQHJ')}/with-timestamps", data=body, headers={'xi-api-key': key, 'Content-Type': 'application/json'})
    res = json.load(urllib.request.urlopen(r))
    open(mp3, 'wb').write(base64.b64decode(res['audio_base64'])); json.dump(res['alignment'], open(ali, 'w'))
A = json.load(open(ali)); ch, st, en = A['characters'], A['character_start_times_seconds'], A['character_end_times_seconds']
WT = []; i = 0
for w in words:
    while i < len(ch) and ch[i] == ' ': i += 1
    s = st[i]; i += len(w); WT.append((s, en[min(i - 1, len(en) - 1)]))
VOFF = 0.15
T = {m: WT[k][0] + VOFF for m, k in marks.items()}
DUR = WT[-1][1] + VOFF + 1.1

def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
def eob(u):
    u = min(1, max(0, u)); c = 1.6; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2

# ---- cámara: (zoom, centro y) ----
bx = (BOX[0] + BOX[2]) / 2; by = (BOX[1] + BOX[3]) / 2
ZIN = J.get('zoom', 1.75)
def cam(t):
    z0 = 1.0 + 0.03 * min(1, t / max(0.1, T['zoom']))
    u = ease((t - T['zoom']) / 0.7)
    uo = ease((t - T['end']) / 0.6) if 'end' in T else 0
    z = z0 + (ZIN - z0) * u; z = z + (1.0 - z) * uo * 0.55
    cx = W / 2 + (bx - W / 2) * u * (1 - uo * 0.55); cyy = H / 2 + (by - H / 2 + J.get('cam_dy', 120)) * u * (1 - uo * 0.55)
    return z, cx, cyy
def to_screen(p, z, cx, cyy): return ((p[0] - cx) * z + W / 2, (p[1] - cyy) * z + H / 2)

FF = ImageFont.truetype(ROOT + 'fonts/tiktoksans_static/tiktok-sans-latin-600-normal.ttf', int(J.get('field_fs', 40) * sc))
def page(t):
    """La captura con el código escrito y el botón pulsado (en coordenadas de la base)."""
    im = base.copy(); d = ImageDraw.Draw(im)
    if t >= T['type']:
        n = len(J['code']); k = min(n, int((t - T['type']) / J.get('type_dt', 0.16)) + 1)
        fx0, fy0, fx1, fy1 = FIELD
        d.rectangle((fx0, fy0, fx1, fy1), fill=(255, 255, 255))
        d.line((fx0, fy1 - 2, fx1, fy1 - 2), fill=(60, 60, 60), width=3)
        tx = J['code'][:k]; ty = (fy0 + fy1) / 2
        d.text((fx0 + 2, ty), tx, font=FF, fill=(25, 25, 25), anchor='lm')
        if t < T['apply'] and int(t * 2.4) % 2 == 0:
            xe = fx0 + 2 + FF.getlength(tx) + 3; d.line((xe, ty - FF.size * 0.55, xe, ty + FF.size * 0.55), fill=(230, 40, 40), width=3)
    if T['apply'] <= t < T['apply'] + 0.22:
        x0, y0, x1, y1 = BTN; d.rounded_rectangle((x0, y0, x1, y1), radius=(y1 - y0) / 2, fill=(70, 70, 70))
        d.text(((x0 + x1) / 2, (y0 + y1) / 2), J.get('btn_txt', 'APPLY'), font=ImageFont.truetype(ROOT + 'fonts/tiktoksans_static/tiktok-sans-latin-700-normal.ttf', int(30 * sc)), fill=(255, 255, 255), anchor='mm')
    return im

def ripple(fr, p, t0, t):
    u = (t - t0) / 0.5
    if not 0 <= u <= 1: return
    ly = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ly); r = 30 + 70 * ease(u)
    d.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), outline=(255, 255, 255, int(230 * (1 - u))), width=7)
    d.ellipse((p[0] - 26, p[1] - 26, p[0] + 26, p[1] + 26), fill=(255, 255, 255, int(150 * (1 - u))))
    fr.alpha_composite(ly)

TC = {}
def txt(key, lines, size, style='box'):
    if key not in TC:
        TC[key] = tkfont.box(lines, size, EMO) if style == 'box' else tkfont.outline(lines, size, EMO)
    return TC[key]
def put(fr, im, cx, cy, t0, t, t1=None):
    if t < t0 or (t1 is not None and t >= t1): return
    u = eob((t - t0) / 0.28); s = 0.85 + 0.15 * u; a = min(1, (t - t0) / 0.12)
    if t1 is not None: a = min(a, (t1 - t) / 0.15)
    im2 = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
    if a < 1: im2.putalpha(im2.getchannel('A').point(lambda p: int(p * a)))
    fr.alpha_composite(im2, (int(cx - im2.width / 2), int(cy - im2.height / 2)))

def frame(t):
    z, cx, cyy = cam(t)
    pg = page(t)
    # recorte de cámara
    cw, chh = W / z, H / z
    x0 = cx - cw / 2; y0 = cyy - chh / 2
    fr = pg.crop((int(x0), int(y0), int(x0 + cw), int(y0 + chh))).resize((W, H), Image.BICUBIC).convert('RGBA')
    # foco: oscurece todo menos la casilla
    fa = ease((t - T['zoom']) / 0.6) * (1 - (ease((t - T['end']) / 0.5) if 'end' in T else 0))
    if fa > 0:
        p0 = to_screen((BOX[0], BOX[1]), z, cx, cyy); p1 = to_screen((BOX[2], BOX[3]), z, cx, cyy)
        ov = Image.new('RGBA', (W, H), (0, 0, 0, int(165 * fa))); m = Image.new('L', (W, H), 255)
        ImageDraw.Draw(m).rounded_rectangle((p0[0] - 6, p0[1] - 6, p1[0] + 6, p1[1] + 6), radius=int(26 * z * sc), fill=0)
        ov.putalpha(Image.fromarray((np.array(m, np.float32) / 255 * 165 * fa).astype(np.uint8)))
        fr.alpha_composite(ov)
        # contorno que respira
        pul = 0.5 + 0.5 * math.sin(t * 6)
        ly = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ly)
        d.rounded_rectangle((p0[0] - 8, p0[1] - 8, p1[0] + 8, p1[1] + 8), radius=int(28 * z * sc), outline=(255, 70, 70, int(255 * fa)), width=int(7 + 3 * pul))
        fr.alpha_composite(ly)
        bot = p1[1]; top = p0[1]
    else:
        bot = top = H / 2
    # velo para que el gancho y el cierre se lean limpios
    va = 0.55 * (1 - ease((t - T['zoom'] + 0.1) / 0.35)) + (0.62 * ease((t - T['end']) / 0.4) if 'end' in T else 0)
    if va > 0.01: fr.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255 * va))))
    # toques
    ripple(fr, to_screen(((FIELD[0] + FIELD[2]) / 2 - 120 * sc, (FIELD[1] + FIELD[3]) / 2), z, cx, cyy), T['type'] - 0.35, t)
    ripple(fr, to_screen(((BTN[0] + BTN[2]) / 2, (BTN[1] + BTN[3]) / 2), z, cx, cyy), T['apply'], t)
    # textos
    h = J['hook']
    put(fr, txt('h', h, 78), W / 2, J.get('hook_y', 700), 0.0, t, T['zoom'] + 0.2)
    put(fr, txt('n', J['nolo'], 84), W / 2, top - 150, T['nolo'], t, T['type'] - 0.1)
    put(fr, txt('c', J['code_lbl'], 74), W / 2, top - 150, T['type'], t, T.get('end'))
    put(fr, txt('r', J['result'], 64), W / 2, bot + 150, T['res'], t, T.get('end'))
    if 'end' in T:
        put(fr, txt('e', J['endtxt'], 74), W / 2, 960, T['end'] + 0.2, t)
    # línea SEO discreta
    if J.get('seo'):
        s = TC.setdefault('seo', tkfont.outline([J['seo']], 30, EMO, sd=10)); fr.alpha_composite(s, (int(W / 2 - s.width / 2), 1760))
    return fr

if '--still' in sys.argv:
    ts = [float(x) for x in sys.argv[sys.argv.index('--still') + 1].split(',')]
    ims = [frame(t).convert('RGB').resize((270, 480)) for t in ts]; o = Image.new('RGB', (270 * len(ims), 480))
    for k, im in enumerate(ims): o.paste(im, (270 * k, 0))
    o.save(OUT); print('still', {k: round(v, 2) for k, v in T.items()}, round(DUR, 2)); sys.exit()
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', mp3,
                      '-filter_complex', f'[1:a]adelay={int(VOFF*1000)}|{int(VOFF*1000)},apad,loudnorm=I=-14:TP=-1.5[a]', '-map', '0:v', '-map', '[a]', '-shortest',
                      '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for k in range(int(DUR * FPS)):
    p.stdin.write(frame(k / FPS).convert('RGB').tobytes())
p.stdin.close(); p.wait(); print('ok', OUT, round(DUR, 1))
