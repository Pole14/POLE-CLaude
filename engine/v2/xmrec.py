"""Navidad: grabación real grande en tarjeta + título fijo arriba + subtítulos TikTok. Uso: python3 xmrec.py job.json out.mp4"""
import sys, json, math, base64, subprocess, urllib.request, os, glob
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 60
D = os.path.dirname(os.path.abspath(__file__)) + '/'
F = '/home/claude/pole-claude/fonts/'
J = json.load(open(sys.argv[1])); OUT = sys.argv[2]
EMO = {os.path.basename(f)[2:-4]: Image.open(f).convert('RGBA') for f in glob.glob('/home/claude/pole-claude/engine/emo/n_*.png')}
ANTON = lambda s: ImageFont.truetype(F + 'Anton-Regular.ttf', s)
TT = lambda s: ImageFont.truetype(F + 'tiktoksans_static/tiktok-sans-latin-800-normal.ttf', s)

# ---------- voz ----------
marks = {}; words = []; disp = []; key = []
for tok in J['script'].split():
    while tok.startswith('['):
        m = tok[1:tok.index(']')]; marks[m] = len(words); tok = tok[tok.index(']') + 1:]
    if not tok: continue
    k = tok.startswith('*'); tok = tok.lstrip('*')
    sp, _, dv = tok.partition('|')
    words.append(sp); disp.append(dv if dv else sp); key.append(k)
text = ' '.join(words)
wav = D + J['id'] + '.mp3'; ali = D + J['id'] + '_ali.json'
if not os.path.exists(ali):
    kk = open(os.environ['EL_KEY_FILE']).read().strip()
    body = json.dumps({"text": text, "model_id": "eleven_multilingual_v2", "voice_settings": {"stability": 0.42, "similarity_boost": 0.8, "style": 0.4, "speed": J.get('speed', 1.12)}}).encode()
    r = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{J.get('voice', 'TX3LPaxmHKxFdv7VOQHJ')}/with-timestamps", data=body, headers={'xi-api-key': kk, 'Content-Type': 'application/json'})
    res = json.load(urllib.request.urlopen(r))
    open(wav, 'wb').write(base64.b64decode(res['audio_base64'])); json.dump(res['alignment'], open(ali, 'w'))
A = json.load(open(ali))
WT = []; i = 0; ch = A['characters']; st = A['character_start_times_seconds']; en = A['character_end_times_seconds']
for w in words:
    while i < len(ch) and ch[i] == ' ': i += 1
    s = st[i]; i += len(w); e = en[min(i - 1, len(en) - 1)]; WT.append((s, e))
DUR = WT[-1][1] + 0.8
T = {m: WT[i][0] for m, i in marks.items()}

# ---------- grabación ----------
cap = cv2.VideoCapture(D + J['rec']); SF = cap.get(cv2.CAP_PROP_FPS); NF = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); RD = NF / SF
_cur = [-1, None]
def getf(n):
    n = min(NF - 1, max(0, n))
    if n < _cur[0] or n > _cur[0] + 30: cap.set(cv2.CAP_PROP_POS_FRAMES, n); _cur[0] = n - 1
    while _cur[0] < n:
        ok, f = cap.read()
        if not ok: break
        _cur[0] += 1; _cur[1] = f
    return cv2.cvtColor(_cur[1], cv2.COLOR_BGR2RGB)
# anclas tiempo vídeo -> tiempo grabación
AN = [(0.0, J['rec0'])] + [((T[m.rstrip('-')] - 0.03) if m.endswith('-') else T[m], r) for m, r in J['anchors']] + [(max(DUR, T[J['anchors'][-1][0].rstrip('-')] + 1), J.get('rec_end', RD - 0.05))]
def rect_t(t):
    for (a, ra), (b, rb) in zip(AN, AN[1:]):
        if t <= b: return ra + (rb - ra) * (t - a) / max(1e-6, b - a)
    return J.get('rec_end', RD - 0.05)
def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
def ease_back(u):
    u = min(1, max(0, u)); c = 1.7; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2

CW, CHh, CX, CY = 820, 1025, 130, 395  # tarjeta
VIEWS = J['views']  # [[rec_t, x, y, w]] ventanas de recorte (h = w*CHh/CW)
def view(r):
    for (a, *va), (b, *vb) in zip(VIEWS, VIEWS[1:]):
        if r <= b:
            if r <= a: return va
            u = ease((r - a) / max(1e-6, b - a)); return [p + (q - p) * u for p, q in zip(va, vb)]
    return VIEWS[-1][1:]

MASK = Image.new('L', (CW, CHh), 0); ImageDraw.Draw(MASK).rounded_rectangle((0, 0, CW - 1, CHh - 1), 44, fill=255)
SHAD = Image.new('RGBA', (CW + 120, CHh + 120), (0, 0, 0, 0)); ImageDraw.Draw(SHAD).rounded_rectangle((60, 75, CW + 60, CHh + 75), 50, fill=(0, 0, 0, 120)); SHAD = SHAD.filter(ImageFilter.GaussianBlur(22))

def card(t):
    r = rect_t(t); f = getf(int(r * SF)).copy()
    for b in J.get('blur', []):
        if r >= b[0]:
            x0, y0, x1, y1 = b[1:]; f[y0:y1, x0:x1] = cv2.GaussianBlur(f[y0:y1, x0:x1], (0, 0), 14)
    im = Image.fromarray(f); d = ImageDraw.Draw(im)
    for r0, r1, box in J.get('rects', []):
        if r0 <= r <= r1:
            u = ease_back((r - r0) / 0.25); cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2; s = 0.85 + 0.15 * u
            hw, hh = (box[2] - box[0]) / 2 * s, (box[3] - box[1]) / 2 * s
            d.rounded_rectangle((cx - hw, cy - hh, cx + hw, cy + hh), 18, outline=(235, 20, 30), width=11)
    x, y, w = view(r); h = w * CHh / CW
    c = im.crop((int(x), int(y), int(x + w), int(y + h))).resize((CW, CHh), Image.BICUBIC)
    out = Image.new('RGBA', (CW + 20, CHh + 20), (255, 255, 255, 255)); m2 = Image.new('L', out.size, 0)
    ImageDraw.Draw(m2).rounded_rectangle((0, 0, out.width - 1, out.height - 1), 52, fill=255); out.putalpha(m2)
    out.paste(c, (10, 10), MASK); return out

# ---------- fondo ----------
rng = np.random.default_rng(3); noise = rng.normal(0, 4, (H, W)).astype(np.int16)
BG = Image.fromarray(np.clip(np.dstack([np.full((H, W), c, np.int16) for c in J.get('bg', (16, 86, 52))]) + noise[:, :, None], 0, 255).astype(np.uint8)).convert('RGBA')
_sr = np.random.default_rng(11); SNOW = [(_sr.uniform(0, W), _sr.uniform(0, H), _sr.uniform(60, 170), _sr.uniform(3, 9), _sr.uniform(0, 6.28), _sr.uniform(110, 220)) for _ in range(150)]
def snow(fr, t):
    ly = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ly)
    for x0, y0, sp, r, ph, a in SNOW:
        y = (y0 + sp * t) % (H + 40) - 20; x = x0 + 22 * math.sin(t * 0.9 + ph)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(a)))
    fr.alpha_composite(ly)

# ---------- título ----------
TC = {}
def title_img(txt):
    if txt in TC: return TC[txt]
    lines = txt.split('|'); fs = [ANTON(96 if len(lines) > 1 else 112)]
    f = fs[0]; ws = [f.getbbox(l) for l in lines]; tw = max(b[2] - b[0] for b in ws); lh = f.size + 14
    im = Image.new('RGBA', (tw + 90, lh * len(lines) + 50), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((6, 10, im.width - 1, im.height - 1), 30, fill=(0, 0, 0, 110))
    d.rounded_rectangle((0, 0, im.width - 7, im.height - 11), 30, fill=(225, 30, 40), outline=(255, 255, 255), width=6)
    for k, l in enumerate(lines):
        d.text(((im.width - 7) / 2, 22 + lh * k + lh / 2), l, font=f, fill=(255, 255, 255), anchor='mm')
    TC[txt] = im; return im
TITLES = [(T[m], s) for m, s in J['titles']]

# ---------- subtítulos (frases que se van apilando, palabra clave en color) ----------
SC = sorted(set([0] + [marks[m] for m in J.get('cuts', marks.keys())]))
FT = TT(64)
def caps(t):
    cur = max(i for i in range(len(WT)) if WT[i][0] <= t + 0.02) if t >= WT[0][0] else -1
    if cur < 0: return None
    s0 = max(c for c in SC if c <= cur); ws = [(disp[i], key[i]) for i in range(s0, cur + 1) if disp[i] != '_']
    if not ws: return None
    lines = [[]]; lw = 0; sp = FT.getlength(' ')
    for w, k in ws:
        wl = FT.getlength(w)
        if lines[-1] and lw + sp + wl > 900: lines.append([]); lw = 0
        lines[-1].append((w, k)); lw += (sp if lw else 0) + wl
    lh = 80; im = Image.new('RGBA', (W, lh * len(lines) + 40), (0, 0, 0, 0)); gl = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(im); dg = ImageDraw.Draw(gl)
    for k, ln in enumerate(lines):
        tw = sum(FT.getlength(w) for w, _ in ln) + sp * (len(ln) - 1); x = W / 2 - tw / 2; y = 20 + lh * k
        for w, kw in ln:
            col = (255, 214, 0) if kw else (255, 255, 255)
            if kw: dg.text((x, y), w, font=FT, fill=(255, 200, 0, 255))
            d.text((x, y), w, font=FT, fill=col, stroke_width=6, stroke_fill=(0, 0, 0)); x += FT.getlength(w) + sp
    gl = gl.filter(ImageFilter.GaussianBlur(14)); gl.alpha_composite(im); return gl

def frame(t):
    fr = BG.copy(); snow(fr, t)
    cs = [s for s in TITLES if s[0] <= t + 0.01]; tt0, ttx = cs[-1] if cs else TITLES[0]
    ti = title_img(ttx); u = ease_back((t - tt0) / 0.22) if t > 0.05 else 1; s = 0.8 + 0.2 * u
    tim = ti.resize((max(1, int(ti.width * s)), max(1, int(ti.height * s))), Image.BICUBIC)
    c = card(t); bob = 6 * math.sin(t * 2.2)
    fr.alpha_composite(SHAD, (CX - 70, int(CY - 60 + bob))); fr.alpha_composite(c, (CX - 10, int(CY - 10 + bob)))
    fr.alpha_composite(tim, (int(W / 2 - tim.width / 2), int(205 - tim.height / 2)))
    g = EMO['gift'].resize((120, 120)); fr.alpha_composite(g.rotate(12 + 5 * math.sin(t * 3), expand=True), (int(W / 2 + ti.width / 2 * s - 70), int(205 - ti.height / 2 - 70)))
    cp = caps(t)
    if cp: fr.alpha_composite(cp, (0, 1440))
    return fr

if '--still' in sys.argv:
    ts = [float(x) for x in sys.argv[sys.argv.index('--still') + 1].split(',')]
    ims = [frame(t).convert('RGB').resize((270, 480)) for t in ts]; o = Image.new('RGB', (270 * len(ims), 480))
    for k, im in enumerate(ims): o.paste(im, (270 * k, 0))
    o.save(OUT); print('still', OUT, round(DUR, 2), {k: round(v, 2) for k, v in T.items()}); sys.exit()
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
                      '-filter_complex', '[1:a]apad,loudnorm=I=-15:TP=-1.5[a]', '-map', '0:v', '-map', '[a]', '-shortest',
                      '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)):
    p.stdin.write(frame(i / FPS).convert('RGB').tobytes())
p.stdin.close(); p.wait(); print('ok', OUT, round(DUR, 1), 's')
