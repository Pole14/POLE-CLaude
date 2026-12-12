"""Nativo v2 (11 dic, Pol: "cambia el texto, pon voz, dopamínalo").
Grabación real a pantalla completa + textos estilo TikTok en el medio que CAMBIAN por fase + voz por fase
+ zooms (casilla mientras se teclea, total al final) + golpe de escala en cada texto.
Uso: python3 nativo2.py job.json out.mp4
job: rec, hook [líneas], stages [{at (s de grabación), lines, say}], say_hook, zooms [{at, to, cx, cy, z}],
     field_box/total_box (px de grabación) con t en s de grabación, song, song_lufs, crop_y
"""
import sys, json, os, subprocess, hashlib, math, urllib.request
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)) + '/'
J = json.load(open(sys.argv[1])); OUT = sys.argv[2]
W, H, FPS = 1080, 1920, 60
FD = '/home/claude/pole-claude/fonts/'
F = ImageFont.truetype(FD + 'tiktoksans_static/tiktok-sans-latin-700-normal.ttf', J.get('size', 74))
CHK = Image.open('/home/claude/pole-claude/engine/emo/check.png').convert('RGBA').resize((70, 70), Image.LANCZOS)
tmp = '/tmp/nat2_' + J['id']; os.makedirs(tmp, exist_ok=True)

def tts(text):
    p = D + 'vo_cache/' + hashlib.md5((text + J.get('voice', '')).encode()).hexdigest() + '.mp3'
    os.makedirs(D + 'vo_cache', exist_ok=True)
    if not os.path.exists(p):
        k = open(os.environ['EL_KEY_FILE']).read().strip()
        body = json.dumps({"text": text, "model_id": "eleven_multilingual_v2", "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.3, "speed": J.get('vspeed', 1.1)}}).encode()
        r = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{J.get('voice', 'TX3LPaxmHKxFdv7VOQHJ')}", data=body, headers={'xi-api-key': k, 'Content-Type': 'application/json'})
        open(p, 'wb').write(urllib.request.urlopen(r).read())
    return p
def adur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))

# ---- voz y línea de tiempo ----
v_hook = tts(J['say_hook']); HOLD = J.get('hold', 0.8); HOOK_END = 0.05 + adur(v_hook)   # solo un instante congelado; el gancho sigue mientras habla
cap = cv2.VideoCapture(D + J['rec']); SFPS = cap.get(5); NREC = int(cap.get(7)); REC_LEN = NREC / SFPS
voices = [(0.05, v_hook)]; tline = HOOK_END + 0.05
for st in J['stages']:
    if st.get('say'):
        p = tts(st['say']); t0 = max(HOLD + st['at'], tline); voices.append((t0, p)); tline = t0 + adur(p) + 0.05
DUR = max(HOLD + REC_LEN, tline + 0.6)

# ---- textos ----
def text_img(lines):
    lh = int(F.size * 1.18); im = Image.new('RGBA', (W, lh * len(lines) + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im); y = 10
    for ln in lines:
        chk = ln.endswith('✅'); t = ln.rstrip('✅ ').rstrip(); f = F
        while f.getlength(t) + (80 if chk else 0) > W - 60: f = ImageFont.truetype(f.path, f.size - 4)
        tw = f.getlength(t) + (80 if chk else 0); x = (W - tw) / 2
        d.text((x, y), t, font=f, fill='white', stroke_width=7, stroke_fill='black')
        if chk: im.alpha_composite(CHK, (int(x + f.getlength(t) + 10), int(y + 4)))
        y += lh
    return im
PH = [(0.0, text_img(J['hook']))]; _t = HOOK_END
for s_ in J['stages']:
    _t = max(HOLD + s_['at'], _t); PH.append((_t, text_img(s_['lines']))); _t += 0.8
TY = J.get('text_y', 960)

# ---- zooms (en tiempo de grabación) ----
S = W / 1180; OY = J.get('crop_y', 330)
def to_out(x, y): return x * S, y * S - OY
ZK = [(0.0, 1.0, W / 2, H / 2)]
for z in J.get('zooms', []):
    cx, cy = to_out(z['cx'], z['cy']); ZK.append((HOLD + z['at'], z['z'], cx, cy))
def ease(u): u = max(0, min(1, u)); return u * u * (3 - 2 * u)
def zoom_at(t):
    if t < HOLD: return 1.0 + 0.06 * (t / HOLD), W / 2, H / 2            # empuje lento durante el gancho
    prev = (HOLD, 1.06, W / 2, H / 2)
    for k in ZK[1:]:
        if t < k[0]: break
        prev = k
    nxt = next((k for k in ZK[1:] if k[0] > prev[0]), None)
    if nxt and t > nxt[0] - 0.45:
        u = ease((t - (nxt[0] - 0.45)) / 0.45); return [prev[i] + (nxt[i] - prev[i]) * u for i in (1, 2, 3)]
    return prev[1], prev[2], prev[3]

# ---- recuadros rojos ----
def box_img(b):
    x0, y0 = to_out(b[0], b[1]); x1, y1 = to_out(b[2], b[3])
    return (int(x0 - 6), int(y0 - 6), int(x1 + 6), int(y1 + 6))
BOXES = [(HOLD + b['t'][0], HOLD + b['t'][1], box_img(b['box'])) for b in J.get('boxes', [])]

# ---- audio: música + voces (pasos simples, sin loudnorm dentro de amix) ----
run = lambda *c: subprocess.run(['ffmpeg', '-v', 'error', '-y', *c], check=True)
if not J.get('song'):   # sin música: Pol pone la canción en TikTok
    run('-f', 'lavfi', '-t', f'{DUR + 1:.2f}', '-i', 'anullsrc=r=48000:cl=stereo', tmp + '/m.wav')
else: run('-ss', str(J.get('song_ss', 0)), '-t', f'{DUR + 1:.2f}', '-i', D + '../../music/' + J['song'], '-af', f"loudnorm=I={J.get('song_lufs', -23)}:TP=-2,afade=t=out:st={DUR - 0.7:.2f}:d=0.7", '-ar', '48000', '-ac', '2', tmp + '/m.wav')
ins = ['-i', tmp + '/m.wav']; fl = []
for k, (t0, p) in enumerate(voices):
    run('-i', p, '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '48000', '-ac', '2', f'{tmp}/v{k}.wav')
    ins += ['-i', f'{tmp}/v{k}.wav']; fl.append(f'[{k + 1}:a]adelay={int(t0 * 1000)}:all=1[d{k}]')
fl.append('[0:a]' + ''.join(f'[d{k}]' for k in range(len(voices))) + f'amix=inputs={len(voices) + 1}:normalize=0:duration=first[o]')
run(*ins, '-filter_complex', ';'.join(fl), '-map', '[o]', '-t', f'{DUR:.2f}', tmp + '/a.wav')

# ---- vídeo ----
frames = []
def rec_frame(i):
    i = max(0, min(NREC - 1, i))
    while len(frames) <= i:
        ok, f = cap.read()
        if not ok: frames.append(frames[-1]); continue
        sc = cv2.resize(f, (W, int(f.shape[0] * W / f.shape[1])), interpolation=cv2.INTER_AREA)[OY:OY + H]
        frames.append(cv2.imencode('.jpg', sc, [cv2.IMWRITE_JPEG_QUALITY, 97])[1])
    return cv2.imdecode(frames[i], 1)
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', tmp + '/a.wav',
                      '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '320k', '-shortest', OUT], stdin=subprocess.PIPE)
for n in range(int(DUR * FPS)):
    t = n / FPS; fr = rec_frame(int(max(0, t - HOLD) * SFPS)).copy()
    for a, b, bx in BOXES:
        if a <= t <= b: cv2.rectangle(fr, bx[:2], bx[2:], (30, 30, 255), 9, cv2.LINE_AA)
    z, cx, cy = zoom_at(t)
    M = np.float32([[z, 0, W / 2 - z * cx], [0, z, H / 2 - z * cy]]); M[0, 2] = min(0, max(W - z * W, M[0, 2])); M[1, 2] = min(0, max(H - z * H, M[1, 2]))
    fr = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    t0, ti = [x for x in PH if x[0] <= t][-1]; u = (t - t0) / 0.16; sc = 0.82 + 0.18 * (1 - (1 - min(1, u)) ** 3) + (0.04 * math.sin(math.pi * min(1, u)) if u < 1 else 0)
    im = ti.resize((int(ti.width * sc), int(ti.height * sc)), Image.BICUBIC)
    x0 = int((W - im.width) / 2); y0 = int(TY - im.height / 2)
    a = np.array(im); al = a[:, :, 3:4] / 255.0
    ys, xs = max(0, y0), max(0, x0); ye, xe = min(H, y0 + im.height), min(W, x0 + im.width)
    sub = a[ys - y0:ye - y0, xs - x0:xe - x0]; sal = al[ys - y0:ye - y0, xs - x0:xe - x0]
    fr[ys:ye, xs:xe] = (fr[ys:ye, xs:xe] * (1 - sal) + sub[:, :, 2::-1] * sal).astype(np.uint8)
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print('ok', OUT, round(DUR, 1))
