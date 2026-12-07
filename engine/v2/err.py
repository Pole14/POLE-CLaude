"""Navidad: grabación real grande en tarjeta + título fijo arriba + subtítulos TikTok. Uso: python3 xmrec.py job.json out.mp4"""
import sys, json, math, base64, subprocess, urllib.request, os, glob
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 60
D = os.path.dirname(os.path.abspath(__file__)) + '/'
F = '/home/claude/pole-claude/fonts/'
J = json.load(open(sys.argv[1])); OUT = sys.argv[2]
EMO = {os.path.basename(f)[:-4].replace('n_', '', 1): Image.open(f).convert('RGBA') for f in glob.glob('/home/claude/pole-claude/engine/emo/*.png')}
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
    for r0, r1, box, *rc in J.get('rects', []):
        if (r0 <= r <= r1) if r0 >= 0 else (T[rc[1]] <= t < T[rc[2]]):
            if r0 < 0: r0 = r - (t - T[rc[1]])
            u = ease_back((r - r0) / 0.25); cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2; s = 0.85 + 0.15 * u
            hw, hh = (box[2] - box[0]) / 2 * s, (box[3] - box[1]) / 2 * s
            d.rounded_rectangle((cx - hw, cy - hh, cx + hw, cy + hh), 18, outline=tuple(rc[0]) if rc else (235, 20, 30), width=12)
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

THEMES = {'red': (92, 10, 18), 'green': (10, 78, 42), 'dark': (20, 20, 28)}
def mkbg(c): return Image.fromarray(np.clip(np.dstack([np.full((H, W), v, np.int16) for v in c]) + noise[:, :, None], 0, 255).astype(np.uint8)).convert('RGBA')
BGS = {k: mkbg(v) for k, v in THEMES.items()}
def theme(t):
    th = [(T[m], k) for m, k in J['themes'] if T[m] <= t + 0.01]; return th[-1][1] if th else J['themes'][0][1]
HOOKBG = None
def hookbg():
    global HOOKBG
    if HOOKBG is None:
        im = Image.fromarray(getf(int(J['rec0'] * SF))).resize((W, int(W * RH / RW)) if False else (W, int(W * 2556 / 1180))).crop((0, 300, W, 300 + H))
        im = im.filter(ImageFilter.GaussianBlur(26)).convert('RGBA'); ov = Image.new('RGBA', (W, H), (90, 8, 16, 185)); im.alpha_composite(ov); HOOKBG = im
    return HOOKBG
def sticker(txt, col, size, rot):
    f = ANTON(size); b = f.getbbox(txt); w, h = b[2] - b[0] + 60, f.size + 40
    im = Image.new('RGBA', (w + 12, h + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((8, 10, w + 8, h + 10), 18, fill=(0, 0, 0, 140)); d.rounded_rectangle((0, 0, w, h), 18, fill=tuple(col), outline=(255, 255, 255), width=6)
    d.text((w / 2, h / 2), txt, font=f, fill=(255, 255, 255), anchor='mm'); return im.rotate(rot, expand=True, resample=Image.BICUBIC)
def xmark(size):
    im = Image.new('RGBA', (size + 40, size + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im); a, b = 20, size + 20
    for o, c in ((8, (0, 0, 0, 120)), (0, (235, 20, 30, 255))):
        d.line((a + o, a + o, b + o, b + o), fill=c, width=size // 6); d.line((b + o, a + o, a + o, b + o), fill=c, width=size // 6)
    return im
def ticket(code, top, bot):
    w, h = 900, 330; im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((12, 16, w + 12, h + 16), 30, fill=(0, 0, 0, 120)); d.rounded_rectangle((0, 0, w, h), 30, fill=(255, 205, 0))
    for cx in (0, w): d.ellipse((cx - 38, h / 2 - 38, cx + 38, h / 2 + 38), fill=(0, 0, 0, 0))
    for y in range(30, h - 20, 34): d.line((220, y, 220, y + 18), fill=(40, 30, 0), width=6)
    d.text((115, h / 2), top, font=ANTON(60), fill=(20, 20, 20), anchor='mm')
    d.text((560, h / 2 - 25), code, font=ANTON(170), fill=(20, 20, 20), anchor='mm')
    d.text((560, h / 2 + 105), bot, font=ANTON(44), fill=(60, 45, 0), anchor='mm'); return im
_cr = np.random.default_rng(5); CONF = [(_cr.uniform(-1, 1), _cr.uniform(-1.6, -0.3), _cr.choice([(255, 205, 0), (40, 200, 90), (235, 30, 40), (255, 255, 255), (60, 140, 255)]), _cr.uniform(8, 16)) for _ in range(90)]
MF = None
def confetti(fr, t0, t, cx, cy):
    global MF
    u = t - t0
    if u < 0 or u > 1.3: return
    if MF is None: MF = EMO['moneyfly'].resize((120, 120), Image.LANCZOS)
    for k in range(7):
        ang = -math.pi / 2 + (k - 3) * 0.55; sp = 900 + 80 * (k % 3)
        x = cx + math.cos(ang) * sp * u; y = cy + math.sin(ang) * sp * u + 500 * u * u
        im = MF.rotate(20 * math.sin(k + u * 6), resample=Image.BICUBIC); a = max(0, 1 - max(0, u - 0.8) / 0.5)
        if a < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda p: int(p * a)))
        fr.alpha_composite(im, (int(x - 60), int(y - 60)))

# ---------- título ----------
TC = {}
def title_img(txt, col):
    if (txt, col) in TC: return TC[(txt, col)]
    a, _, b = txt.partition('|'); fa, fb = ANTON(104), ANTON(54)
    wa = fa.getbbox(a)[2] + 70; im = Image.new('RGBA', (max(wa, fb.getbbox(b)[2] if b else 0) + 20, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0 = (im.width - wa) / 2
    d.rounded_rectangle((x0 + 7, 9, x0 + wa + 7, 139), 24, fill=(0, 0, 0, 130)); d.rounded_rectangle((x0, 0, x0 + wa, 130), 24, fill=col, outline=(255, 255, 255), width=6)
    d.text((im.width / 2, 66), a, font=fa, fill=(255, 255, 255), anchor='mm')
    if b: d.text((im.width / 2, 185), b, font=fb, fill=(255, 255, 255), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0))
    TC[(txt, col)] = im; return im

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

def tm(m): return T[m.rstrip('-')] - (0.03 if m.endswith('-') else 0)
HOOK = J['hook']
def frame(t):
    th = theme(t); hook = t < T[J['card_from']]; end = t >= T[J['end_at']]
    fr = hookbg().copy() if hook else BGS[th].copy(); snow(fr, t)
    if hook:
        u = ease_back(t / 0.3); f = ANTON(130); y = 640
        for k, (ln, col) in enumerate(HOOK):
            tw = f.getbbox(ln)[2]; im = Image.new('RGBA', (tw + 60, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            if col: d.rounded_rectangle((0, 10, tw + 60, 180), 20, fill=tuple(col))
            d.text((30 + tw / 2, 95), ln, font=f, fill=(255, 255, 255), anchor='mm', stroke_width=0 if col else 8, stroke_fill=(0, 0, 0))
            s_ = min(1, 0.6 + 0.4 * ease_back((t - 0.12 * k) / 0.3)); im = im.resize((int(im.width * s_), int(im.height * s_)))
            fr.alpha_composite(im, (int(W / 2 - im.width / 2), int(y + k * 185 - im.height / 2)))
        e = EMO[J.get('hook_emo', 'b41')].resize((260, 260), Image.LANCZOS).rotate(8 * math.sin(t * 4), resample=Image.BICUBIC); fr.alpha_composite(e, (W // 2 - 130, 1180))
    elif not end:
        cs = [(T[m], tx) for m, tx in J['titles'] if T[m] <= t + 0.01]; tt0, ttx = cs[-1]
        col = (30, 170, 80) if th == 'green' else (225, 30, 40)
        ti = title_img(ttx, col); u = ease_back((t - tt0) / 0.22); s_ = 0.8 + 0.2 * u
        tim = ti.resize((max(1, int(ti.width * s_)), max(1, int(ti.height * s_))), Image.BICUBIC)
        for m, cx, cy in J.get('confetti', []): confetti(fr, T[m], t, cx, cy)
        c = card(t); bob = 5 * math.sin(t * 2.2)
        fr.alpha_composite(SHAD, (CX - 70, int(CY - 60 + bob))); fr.alpha_composite(c, (CX - 10, int(CY - 10 + bob)))
        fr.alpha_composite(tim, (int(W / 2 - tim.width / 2), int(150 - 65 * s_)))
        for m0, m1, kind, a in J.get('stk', []):
            if tm(m0) <= t < tm(m1):
                u = ease_back((t - tm(m0)) / 0.25); sc = 0.4 + 0.6 * u
                im = EMO[a['name']].resize((a['size'], a['size']), Image.LANCZOS).rotate(a.get('rot', 0), resample=Image.BICUBIC) if kind == 'emo' else sticker(a['txt'], a['col'], a['size'], a.get('rot', 0))
                im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))))
                fr.alpha_composite(im, (int(a['x'] - im.width / 2), int(a['y'] - im.height / 2)))
    else:
        u = ease_back((t - T[J['end_at']]) / 0.3)
        ti = title_img(J['end_title'], (225, 30, 40)); fr.alpha_composite(ti, (int(W / 2 - ti.width / 2), 430))
        tk = ticket(*J['ticket']); s_ = 0.6 + 0.4 * u; tk = tk.resize((int(tk.width * s_), int(tk.height * s_))).rotate(-3 + 2 * math.sin(t * 2), expand=True, resample=Image.BICUBIC)
        fr.alpha_composite(tk, (int(W / 2 - tk.width / 2), int(900 - tk.height / 2)))
    cp = caps(t)
    if cp: fr.alpha_composite(cp, (0, 1440 if not hook else 1500))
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
