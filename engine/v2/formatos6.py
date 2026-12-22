"""Formatos 6 (22 dic noche): checkout a pantalla completa con cámara suave. Cada tramo = frase + trozo de grabación + texto + cámara + marca.
Formatos: comparativa (barrido sin/con), rebobinado, cámara que sigue, foco que apaga el resto, pasos. Uso: python3 formatos6.py ID out.mp4 [still]"""
import sys, os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lib5.py')).read())
ID, OUT = sys.argv[1], sys.argv[2]; VS = 1.05; WHT = (255, 255, 255)
SE = ('se25.mp4', [(0, 99, (20, 355, 1110, 505))]); F2 = ('fr_se25_clean.mp4', [(0, 5.88, (40, 340, 1140, 590)), (5.881, 99, (40, 340, 1140, 492))]); EN = ('en90.mp4', [(0, 99, (20, 340, 1160, 610))])
# cajas por grabación (coordenadas de la grabación)
BX = {'le18.mp4': dict(f=(20, 862, 1160, 950), b=(1030, 905), t0=(15, 1330, 1165, 1425), t=(15, 1365, 1165, 1455)),
 'h180.mp4': dict(f=(25, 640, 1155, 742), b=(960, 690), t0=(15, 1105, 1165, 1205), t=(15, 1105, 1165, 1205), c=(15, 1015, 1165, 1095), k=(20, 928, 1160, 1335), s=(15, 925, 1165, 1010)),
 'fr120_clean.mp4': dict(f=(30, 690, 1150, 790), b=(980, 740), t0=(15, 1160, 1165, 1262), t=(15, 1200, 1165, 1300), k=(10, 928, 1170, 1328), s=(15, 975, 1165, 1060), c=(15, 1105, 1165, 1190)),
 'en90.mp4': dict(f=(20, 720, 1160, 830), b=(972, 784), t0=(15, 1205, 1165, 1300), t=(15, 1205, 1165, 1300), c=(15, 1115, 1165, 1200), s=(15, 1025, 1165, 1110))}
BX['se25.mp4'] = BX['h180.mp4']; BX['fr_se25_clean.mp4'] = BX['fr120_clean.mp4']
# tramo: (frase, r0, r1, [líneas], opciones)  líneas: (texto, tamaño, emoji)
def s(p, a, b, cap, **k): return dict(p=p, a=a, b=b, cap=cap, **k)
J = {
'A1': dict(rec=H1, seo='código descuento hacoo diciembre 2026', y=1130, S=[
  s("Hacoo sin código, y con código. El mismo carrito.", .5, .55, [('hacoo', 150), ('sin código', 112), ('vs con código', 112)], sub=('(el mismo carrito)', 60, 'n_eyes'), y0=1195),
  s("Sin código: setenta con noventa y cuatro.", .55, .6, [('sin código', 84), ('70,94 €', 150)], box='t0'),
  s("Con código: esta casilla,", .6, 2.7, [('con código', 100)], sub=('se pone aquí arriba', 60, None), box='f'),
  s("escribes Hacoo ciento ochenta,", 2.8, 5.35, [('HACOO180', 124)], box='f'),
  s("solicitar,", 6.75, 7.44, [('solicitar', 112)], hand=1),
  s("y el cupón descuenta setenta con noventa y cuatro.", 7.5, 8.3, [('cupón', 84), ('-70,94 €', 140)], box='c'),
  s("Otra vez: sin código,", .6, .65, [('sin código', 120)], box='t0', wipe=1),
  s("y con código.", 8.0, 8.3, [('con código', 120)], box='c', wipe=1),
  s("Hasta ciento ochenta euros, en productos seleccionados.", 8.9, 9.8, [('hasta 180 €', 124), ('en productos seleccionados', 60)], box='k', yy=1290),
  s("Pásaselo a quien compre en Hacoo.", 9.8, 9.9, [('pásaselo a quien', 90), ('compre en hacoo', 90)], sub=('HACOO180', 72, 'n_gift'), box='k', yy=1290)]),
'B1': dict(rec=H1, seo='cupón hacoo cómo se usa paso a paso', y=1130, S=[
  s("Cómo poner un código en Hacoo, en tres pasos.", .4, 1.0, [('cómo poner', 112), ('un código', 112), ('en hacoo', 112)], sub=('(3 pasos)', 62, 'check'), y0=1190),
  s("Paso uno: en tu pedido, busca la casilla del cupón.", 1.0, 2.7, [('PASO 1', 130), ('la casilla del cupón', 76)], box='f'),
  s("Paso dos: escribe Hacoo ciento ochenta, todo junto.", 2.8, 5.6, [('PASO 2', 130), ('HACOO180', 104)], box='f'),
  s("Paso tres: toca solicitar.", 6.2, 7.44, [('PASO 3', 130), ('solicitar', 92)], hand=1),
  s("Y el descuento sale en esta línea.", 7.5, 8.35, [('-70,94 €', 140)], sub=('sale en esta línea', 60, 'n_eyes'), box='c', yy=1220, cam=(1.25, 1055, 1)),
  s("Vale hasta ciento ochenta euros, en productos seleccionados.", 8.9, 9.8, [('hasta 180 €', 124), ('productos seleccionados', 64)], box='k', yy=1290),
  s("Guárdalo para tu pedido.", 9.8, 9.9, [('guárdalo para', 96), ('tu pedido', 96)], sub=('HACOO180', 72, 'n_pin'), box='k', yy=1290)]),
'C1': dict(rec=LE, seo='truco hacoo cupón descuento 18%', y=1290, S=[
  s("Mi pedido de Hacoo se quedó en sesenta y tres con cincuenta y cinco.", 6.4, 7.2, [('truco para', 104), ('pagar menos', 104), ('en hacoo', 104)], sub=('63,55 €', 80, 'n_moneyfly'), box='t', y0=1385),
  s("Rebobino, y te enseño lo que hice.", 7.2, .3, [('rebobino', 128)], rew=1),
  s("Empezó en setenta y siete con cincuenta.", 1.75, 2.35, [('empezó en', 84), ('77,50 €', 150)], box='t0'),
  s("En el cupón puse ele, e, dieciocho,", 2.45, 4.75, [('LE18', 160)], box='f', cy=1165),
  s("toqué solicitar,", 4.75, 5.68, [('solicitar', 112)], hand=1),
  s("y se restó el dieciocho por ciento.", 5.75, 6.8, [('-18 %', 160)], box='t', cam=(1.25, 1400, 1), yy=1350),
  s("El tope son dieciocho euros de descuento.", 6.8, 7.2, [('hasta 18 €', 118), ('de descuento', 84)], box='t'),
  s("Guárdate el truco para tu próximo pedido.", 7.2, 7.3, [('guárdate el truco', 90)], sub=('código LE18', 76, 'n_pin'), box='t')]),
'D1': dict(rec=SE, seo='cupón hacoo 25% descuento envío gratis', y=1130, S=[
  s("¿Compras en Hacoo? Mira este pedido antes de pagar.", .3, .9, [('¿compras', 128), ('en hacoo?', 128)], sub=('mira esto antes de pagar', 62, 'n_eyes')),
  s("Setenta con noventa y cuatro, y la casilla del cupón vacía.", .9, 2.6, [('70,94 €', 130), ('y el cupón vacío', 72)], box='f', cam=(1.28, 690, 0), yy=1240),
  s("Escribo ese, e, veinticinco,", 2.9, 5.7, [('SE25', 160)], box='f', cam=(1.28, 690, 0), yy=1240),
  s("le doy a solicitar,", 6.4, 7.42, [('solicitar', 112)], hand=1, cam=(1.28, 690, 1), yy=1240),
  s("y ahora el total es cincuenta y tres con veinte.", 7.46, 8.3, [('53,20 €', 160)], box='t', cam=(1.34, 1150, 1), yy=1290),
  s("Veinticinco por ciento menos,", 9.2, 10.0, [('-25 %', 160)], box='k', yy=1290),
  s("y el envío sale a cero.", 10.0, 10.8, [('envío 0,00 €', 116)], sub=('en este pedido', 62, 'n_truck'), box='k', yy=1290),
  s("Compártelo con quien esté a punto de pedir.", 10.8, 11.2, [('compártelo', 116)], sub=('código SE25', 76, 'n_gift'), box='k', yy=1290)]),
'E1': dict(rec=SE, seo='código promocional hacoo diciembre', y=1330, S=[
  s("Tres cosas que mirar antes de pagar en Hacoo.", .3, .5, [('mira 3 cosas', 112), ('antes de pagar', 104), ('en hacoo', 124)], sub=('(ojo a la 3)', 62, 'n_eyes'), y0=1200),
  s("Una: el total. Setenta con noventa y cuatro.", .5, .55, [('1. el total', 112), ('70,94 €', 112)], spot='t0'),
  s("Dos: el envío. Aquí sale a cero.", .55, .6, [('2. el envío', 112), ('0,00 €', 112)], spot='s'),
  s("Y tres: esta casilla. No la dejes vacía.", .6, 2.6, [('3. la casilla', 112), ('del cupón', 112)], spot='f'),
  s("Escribe ese, e, veinticinco,", 2.9, 5.7, [('SE25', 160)], box='f', cy=1080),
  s("solicitar,", 6.7, 7.42, [('solicitar', 112)], hand=1, cy=1080),
  s("y el total baja a cincuenta y tres con veinte.", 7.46, 8.35, [('53,20 €', 150)], spot='t'),
  s("Un veinticinco por ciento menos. Guárdalo.", 9.2, 10.4, [('-25 %', 150), ('guárdalo', 92)], sub=('SE25', 72, 'n_pin'), box='k', cy=1290)]),
'A2': dict(rec=FR, seo='code promo hacoo décembre 2026', y=1190, S=[
  s("Sans code promo,", .35, .4, [('sans', 150), ('code promo', 112)], box='t0'),
  s("avec code promo.", 5.75, 5.8, [('avec', 150), ('code promo', 112)], box='c', wipe=1),
  s("Le même panier Hacoo. Je te montre.", .4, .6, [('le même', 112), ('panier hacoo', 112)], sub=('je te montre', 64, 'n_eyes'), wipe=1),
  s("Dans la case du code, j'écris cent vingt Hacoo,", 1.35, 4.5, [('120HACOO', 128)], box='f', cy=1100),
  s("j'appuie sur appliquer,", 4.7, 5.6, [('appliquer', 112)], hand=1),
  s("et le coupon enlève trente-six livres quinze.", 5.72, 5.84, [('coupon', 84), ('-£36.15', 140)], box='c'),
  s("C'est jusqu'à cent vingt, sur des produits sélectionnés.", 6.3, 7.1, [("jusqu'à 120", 118), ('produits sélectionnés', 68)], box='k', cy=1290),
  s("Envoie-le à quelqu'un qui commande sur Hacoo.", 7.1, 7.2, [("envoie-le à quelqu'un", 82), ('qui commande', 82)], sub=('120HACOO', 72, 'n_gift'), box='k', cy=1290)]),
'C2': dict(rec=F2, seo='code réduction hacoo -25% livraison offerte', y=1190, S=[
  s("Ma commande Hacoo est passée à vingt-sept livres onze.", 5.72, 5.74, [('astuce pour', 104), ('payer moins', 104), ('sur hacoo', 104)], sub=('£27.11', 80, 'n_moneyfly'), box='t', y0=1240),
  s("Je rembobine, regarde bien.", 5.6, .2, [('je rembobine', 116)], rew=1),
  s("Au départ, trente-six livres quinze.", .4, .45, [('au départ', 84), ('£36.15', 150)], box='t0'),
  s("Dans la case, je tape S, E, vingt-cinq,", 1.0, 3.35, [('SE25', 160)], box='f', cy=1100),
  s("j'applique,", 4.8, 5.62, [("j'applique", 112)], hand=1),
  s("et le total descend tout seul.", 5.7, 5.74, [('£27.11', 150)], box='t', cam=(1.25, 1250, 1), cy=1300),
  s("Vingt-cinq pour cent de moins, et les frais de port à zéro.", 6.5, 6.8, [('-25 %', 150), ('frais de port £0.00', 72)], box='k', cy=1290),
  s("Garde le code pour ta prochaine commande.", 6.8, 6.9, [('garde le code', 104)], sub=('SE25', 80, 'n_pin'), box='k', cy=1290)]),
'E2': dict(rec=FR, seo='réduction hacoo code promo qui commande', y=1370, S=[
  s("Avant de payer sur Hacoo, regarde ces trois lignes.", .3, .4, [('avant de payer', 108), ('sur hacoo', 126)], sub=('regarde ces 3 lignes', 64, 'n_eyes'), y0=1190),
  s("Un : le total. Trente-six livres quinze.", .4, .45, [('1. le total', 112), ('£36.15', 112)], spot='t0'),
  s("Deux : les frais de port. Zéro ici.", .45, .5, [('2. les frais', 112), ('£0.00', 112)], spot='s'),
  s("Trois : la case du code promo.", .5, 1.3, [('3. la case', 112), ('du code promo', 104)], spot='f'),
  s("Tape cent vingt Hacoo, tout attaché,", 1.4, 4.5, [('120HACOO', 128)], box='f', cy=1100),
  s("puis appliquer,", 4.75, 5.62, [('appliquer', 112)], hand=1, cy=1190),
  s("et regarde la ligne du coupon.", 5.72, 5.84, [('le coupon', 104), ('-£36.15', 130)], spot='c'),
  s("Cent pour cent de réduction, jusqu'à cent vingt, sur des produits sélectionnés.", 6.3, 7.1, [("-100 % jusqu'à 120", 88), ('produits sélectionnés', 64)], sub=('garde-le', 70, 'n_pin'), box='k', cy=1290)]),
'B2': dict(rec=EN, seo='hacoo promo code 90% off december 2026', y=1240, S=[
  s("How to use the ninety percent code on Hacoo.", 4.3, 4.6, [('90% OFF', 150), ('on hacoo', 128)], sub=('(how it works)', 66, 'n_fire')),
  s("Step one: go to checkout and find the coupon box.", 4.6, 5.5, [('STEP 1', 130), ('find the coupon box', 78)], box='f'),
  s("Step two: type ninety sales, no spaces.", 5.55, 8.4, [('STEP 2', 130), ('90SALES', 112)], box='f', cy=1170),
  s("Step three: tap apply.", 8.4, 8.93, [('STEP 3', 130), ('tap apply', 92)], hand=1),
  s("Seventy euros thirty-four, down to thirty-two sixty-three.", 9.0, 9.9, [('70,34 €', 84), ('32,63 €', 150)], box='t', cam=(1.25, 1250, 1), cy=1330),
  s("That's ninety percent off one item, not the whole order.", 9.9, 10.3, [('90% off 1 item', 108), ('not the whole order', 70)], box='c'),
  s("Save it for your next Hacoo order.", 10.3, 10.6, [('save it for your', 92), ('next order', 92)], sub=('90SALES', 76, 'n_pin'), box='t')]),
}
j = J[ID]; REC = j['rec']; B = BX[REC[0]]; SG = j['S']; RC = Rec(*REC); T = []; V = []; t0 = .06
for q in SG:
    p = tts(q['p'], VS); dv = adur(p); span = abs(q['b'] - q['a']); d = max(dv + .06, 0 if q.get('rew') else span / 1.5); V.append((t0, p)); T.append((t0 if T else 0, d + (0 if T else .06))); t0 += d
DUR = t0 + .5; T[-1] = (T[-1][0], T[-1][1] + .5); print(ID, round(DUR, 2), [(round(a, 1), round(d, 2)) for a, d in T])
CAP = [vstack([txt(c[0], c[1], WHT, WHT, em=c[2] if len(c) > 2 else None) for c in q['cap']], -18) for q in SG]; SUB = [txt(q['sub'][0], q['sub'][1], WHT, WHT, em=q['sub'][2]) if q.get('sub') else None for q in SG]; SEO = txt(j['seo'], 34, w=700)
DY0 = {'le18.mp4': 7, 'h180.mp4': -9, 'se25.mp4': -9, 'en90.mp4': -8}.get(REC[0], -13)
def cam_of(i): c = SG[i].get('cam'); return c if c else (1.0, None, .5)
def camera(i, u, t):
    (z1, y1, a1), (z0, y0, a0) = cam_of(i), cam_of(i - 1) if i else (1.0, None, .5); m = ease(u / .45) if (z1, y1, a1) != (z0, y0, a0) else 1
    c = lambda y: 760 if y is None else y * S - 200
    z = z0 + (z1 - z0) * m; return z * (1 + .022 * t / DUR), c(y0) + (c(y1) - c(y0)) * m, a0 + (a1 - a0) * m
def rec_t(i, u):
    q = SG[i]; a, b = q['a'], q['b']; d = T[i][1]
    if q.get('rew'): return a + (b - a) * ease(u / (d * .94))
    if q.get('hand'): return min(b, max(a, b - (d * .9 - u))) if d > (b - a) else min(b, a + u * (b - a) / d)
    return min(b, a + u * max(.95, min(1.5, (b - a) / (d * .93))))
def scene(i, u, t):
    q = SG[i]; r = rec_t(i, u); z, cy, ax = camera(i, u, t); g0 = RC.get(r); fy = 760 + (0 if cam_of(i)[1] is None else 0)
    M = np.float32([[S * z, 0, -(z - 1) * 1080 * ax], [0, S * z, fy - z * (cy + 200)]])
    fr = cv2.warpAffine(g0, M, (W, H), flags=cv2.INTER_AREA if z < 1.01 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    bx, by = B['b']; col = g0[by - 140:by + 140, bx - 60].astype(int); red = np.where((col[:, 2] > 200) & (col[:, 1] < 110))[0]; dy = int(red.mean()) - 140 if len(red) > 40 else 0; dy = dy - DY0 if abs(dy - DY0) < 60 else 0
    BB = lambda n: (B[n][0], B[n][1] + dy, B[n][2], B[n][3] + dy) if n == 'f' else B[n]
    P = lambda x, y: (S * z * x + -(z - 1) * 1080 * ax, S * z * y + fy - z * (cy + 200))
    if q.get('spot'):
        k = ease(u / .25); x0, y0, x1, y1 = BB(q['spot'])
        if i and SG[i - 1].get('spot'): o = B[SG[i - 1]['spot']]; m = ease(u / .3); x0, y0, x1, y1 = [a + (b - a) * m for a, b in zip(o, (x0, y0, x1, y1))]; k = 1
        a, b = P(x0, y0), P(x1, y1); yA, yB = int(a[1]), int(b[1]); dk = cv2.convertScaleAbs(fr, alpha=1 - .62 * k); dk[yA:yB] = fr[yA:yB]; fr = dk; box(fr, a, b, 1)
    if q.get('box') and (q['box'] != 'k' or r >= q['a']): a, b = P(*BB(q['box'])[:2]), P(*BB(q['box'])[2:]); box(fr, a, b, u / .3 if not (i and SG[i - 1].get('box') == q['box']) else 1)
    if q.get('hand'): x, y = P(bx, by + dy); v = max(0, min(1, (u - T[i][1] * .35) / .35)); put(fr, HANDI, min(980, x + 55), y + 70, 1 - .18 * np.sin(v * np.pi), min(1, u * 7))
    return fr
def box(fr, a, b, u):
    if u < .04: return
    x0, x1 = max(10, a[0]), min(W - 10, b[0]); p = np.array([[x0, a[1]], [x1, a[1]], [x1, b[1]], [x0, b[1]], [x0, a[1]]]); L = np.abs(np.diff(p, axis=0)).sum(1); left = L.sum() * ease(u); Q = [p[0]]
    for m, n, l in zip(p, p[1:], L):
        if left >= l: Q.append(n); left -= l
        else: Q.append(m + (n - m) * left / l); break
    cv2.polylines(fr, [np.int32(Q)], False, (40, 30, 235), 9, cv2.LINE_AA)
def frame(t):
    i = max(k for k in range(len(T)) if t >= T[k][0] or k == 0); u = t - T[i][0]; q = SG[i]
    fr = scene(i, u, t)
    if q.get('wipe') and u < .2:
        old = scene(i - 1, T[i - 1][1], t); x = int(W * ease(u / .2)); fr[:, x:] = old[:, x:]; cv2.line(fr, (x, 0), (x, H), (255, 255, 255), 10)
    y = q.get('y0') or q.get('cy') or q.get('yy') or j['y']; c, sb = CAP[i], SUB[i]; al = 1 if i == 0 else min(1, u / .07 + .3); tot = c.height + (sb.height - 10 if sb else 0)
    put(fr, c, 540, y - tot / 2 + c.height / 2, 1, al)
    if sb: put(fr, sb, 540, y + tot / 2 - sb.height / 2, pop((u - .15) / .2) if u > .15 else .01, 1 if u > .15 else 0)
    put(fr, SEO, 540, 158, 1, .85); return fr
if len(sys.argv) > 3:
    ims = [cv2.resize(frame(a + d * .8), (270, 480), interpolation=cv2.INTER_AREA) for a, d in T]; ims = [cv2.resize(frame(0), (270, 480), interpolation=cv2.INTER_AREA)] + ims[:]; ims += [ims[0] * 0] * (11 - len(ims)); cv2.imwrite(f'/tmp/s_{ID}.jpg', cv2.hconcat(ims[:11])); sys.exit()
wav = f'/tmp/{ID}.wav'; cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-t', str(DUR), '-i', 'anullsrc=r=48000:cl=stereo']
for _, p in V: cmd += ['-i', p]
fl = ';'.join(f'[{k + 1}:a]adelay={int(a * 1000)}:all=1[d{k}]' for k, (a, _) in enumerate(V)) + ';[0:a]' + ''.join(f'[d{k}]' for k in range(len(V))) + f'amix=inputs={len(V) + 1}:normalize=0:duration=first[o]'
subprocess.run(cmd + ['-filter_complex', fl, '-map', '[o]', wav], check=True)
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav, '-vf', 'unsharp=5:5:0.35:3:3:0,scale=out_color_matrix=bt709', '-c:v', 'libx264', '-preset', 'medium', '-profile:v', 'high', '-b:v', '12M', '-maxrate', '15M', '-bufsize', '24M', '-g', '60', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-ar', '44100', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for n in range(int(DUR * FPS)): p.stdin.write(frame(n / FPS).tobytes())
p.stdin.close(); p.wait(); print('ok', OUT)
