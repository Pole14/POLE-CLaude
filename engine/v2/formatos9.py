"""Formatos 6 (22 dic noche): checkout a pantalla completa con cámara suave. Cada tramo = frase + trozo de grabación + texto + cámara + marca.
Formatos: comparativa (barrido sin/con), rebobinado, cámara que sigue, foco que apaga el resto, pasos. Uso: python3 formatos6.py ID out.mp4 [still]"""
import sys, os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lib5.py')).read())
ID, OUT = sys.argv[1], sys.argv[2]; VS = 1.05; WHT = (255, 255, 255)
SE = ('se25.mp4', [(0, 99, (20, 355, 1110, 505))]); F2 = ('fr_se25_clean.mp4', [(0, 5.88, (40, 340, 1140, 590)), (5.881, 99, (40, 340, 1140, 492))]); EN = ('en90.mp4', [(0, 99, (20, 340, 1160, 610))])
# cajas por grabación (coordenadas de la grabación)
BX = {'le18.mp4': dict(f=(20, 862, 1160, 950), b=(1030, 905), t0=(15, 1330, 1165, 1425), t=(15, 1368, 1165, 1466)),
 'h180.mp4': dict(f=(25, 640, 1155, 742), b=(960, 690), t0=(15, 1105, 1165, 1205), t=(15, 1105, 1165, 1205), c=(15, 1015, 1165, 1095), k=(20, 928, 1160, 1335), s=(15, 925, 1165, 1010)),
 'fr120_clean.mp4': dict(f=(30, 690, 1150, 790), b=(980, 740), t0=(15, 1160, 1165, 1262), t=(15, 1200, 1165, 1300), k=(10, 928, 1170, 1328), s2=(15, 1015, 1165, 1100), s=(15, 975, 1165, 1060), c=(15, 1105, 1165, 1190)),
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
ES = ('es120.mp4', [(0, 2.61, (150, 195, 620, 262)), (3.0, 4.05, (20, 330, 1110, 720)), (4.051, 12.3, (20, 340, 1110, 520)), (12.301, 99, (20, 340, 1110, 488))]); E1 = ('en120.mp4', [(0, 99, (20, 340, 1160, 610))])
BX['es120.mp4'] = dict(f=(25, 640, 1155, 750), b=(930, 685), t0=(15, 1105, 1165, 1205), t=(15, 1097, 1165, 1197), c=(15, 1000, 1165, 1092), s=(15, 915, 1165, 1000), k=(10, 932, 1170, 1328))
BX['en120.mp4'] = dict(f=(20, 720, 1160, 835), b=(972, 772), t0=(15, 1205, 1165, 1305), t=(15, 1205, 1165, 1305), c=(15, 1112, 1165, 1205), s=(15, 1020, 1165, 1110), k=(15, 1010, 1165, 1390))
BX['le18.mp4'].update(c=(15, 1272, 1165, 1362))
J.update({
'K1': dict(rec=ES, seo='cupón hacoo 120€ código descuento', y=1130, S=[
  s("Este es mi carrito de Hacoo: unas zapatillas, treinta y cinco con cuarenta y siete.", .2, 2.5, [('mi carrito', 124), ('de hacoo', 124)], sub=('35,47 €', 92, 'n_bag'), y0=900),
  s("Con el envío, treinta y nueve con diecisiete.", 4.1, 5.4, [('con el envío', 84), ('39,17 €', 150)], box='t0'),
  s("Antes de pagar escribo ciento veinte Hacoo,", 6.5, 9.3, [('120HACOO', 128)], box='f'),
  s("solicitar,", 9.5, 10.17, [('solicitar', 112)], hand=1),
  s("y se queda en tres con setenta.", 10.24, 11.4, [('3,70 €', 170)], box='t', cam=(1.25, 1147, 1), yy=1330),
  s("O sea, solo pago el envío.", 11.4, 11.9, [('solo el envío', 116)], sub=('en este pedido', 62, 'n_truck'), box='s', yy=1290),
  s("Llega hasta ciento veinte euros, en productos seleccionados.", 14.0, 15.0, [('hasta 120 €', 124), ('productos seleccionados', 64)], box='k', yy=1290),
  s("Guárdalo para tu próximo carrito.", 15.0, 15.1, [('guárdalo para tu', 92), ('próximo carrito', 92)], sub=('120HACOO', 72, 'n_pin'), box='k', yy=1290)]),
'K2': dict(rec=ES, seo='código hacoo 120HACOO cupón 90% menos', y=1130, S=[
  s("Pedido de treinta y nueve euros en Hacoo, y pagué tres con setenta.", 11.0, 11.5, [('pagué 3,70 €', 124), ('en hacoo', 124)], sub=('(antes 39,17 €)', 72, 'n_moneyfly'), box='t', y0=1300),
  s("Vuelvo atrás, al carrito.", 11.0, .3, [('vuelvo atrás', 116)], rew=1),
  s("Era un solo artículo.", .3, 1.6, [('1 artículo', 116), ('35,47 €', 116)], cy=900),
  s("Más el envío, treinta y nueve con diecisiete.", 4.1, 5.4, [('39,17 €', 150)], box='t0'),
  s("En el cupón va ciento veinte Hacoo,", 6.5, 9.3, [('120HACOO', 128)], box='f'),
  s("solicitar,", 9.5, 10.17, [('solicitar', 112)], hand=1),
  s("y me quita treinta y cinco con cuarenta y siete.", 10.24, 11.4, [('-35,47 €', 150)], box='c', cam=(1.25, 1048, 1), yy=1330),
  s("Un noventa por ciento menos, en este pedido.", 11.4, 11.9, [('90 % menos', 124), ('en este pedido', 76)], box='t', yy=1290),
  s("Son hasta ciento veinte euros, en productos seleccionados. Guárdalo.", 14.0, 15.1, [('hasta 120 €', 118), ('productos seleccionados', 62)], sub=('guárdalo', 72, 'n_pin'), box='k', yy=1290)]),
'L1': dict(rec=LE, seo='cupón descuento hacoo sin código vs con código', y=1290, S=[
  s("El mismo pedido de Hacoo, con y sin cupón.", 1.8, 1.9, [('hacoo con', 118), ('y sin cupón', 118)], sub=('(mismo pedido)', 64, 'n_eyes'), y0=1340),
  s("Sin cupón, setenta y siete con cincuenta.", 1.9, 2.2, [('sin cupón', 90), ('77,50 €', 140)], box='t0', yy=1310),
  s("Con cupón, sesenta y tres con cincuenta y cinco.", 6.4, 6.6, [('con cupón', 90), ('63,55 €', 140)], box='t', wipe=1, yy=1310),
  s("El cupón es ele, e, dieciocho, y va aquí.", 2.45, 4.75, [('LE18', 160)], box='f', cy=1165, wipe=1),
  s("Solicitar,", 4.75, 5.68, [('solicitar', 112)], hand=1),
  s("y salen trece con noventa y cinco de descuento.", 5.75, 6.8, [('-13,95 €', 150)], box='c', cam=(1.25, 1318, 1), yy=1370),
  s("Es un dieciocho por ciento, con tope de dieciocho euros.", 6.8, 7.2, [('-18 %', 140), ('hasta 18 €', 90)], box='t', yy=1310),
  s("Mándaselo a quien compre en Hacoo.", 7.2, 7.3, [('mándaselo a quien', 88), ('compre en hacoo', 88)], sub=('LE18', 76, 'n_gift'), box='t', yy=1330)]),
'L2': dict(rec=LE, seo='código hacoo LE18 descuento diciembre 2026', y=1330, S=[
  s("Si estás a punto de pagar en Hacoo, para un segundo.", 1.8, 1.9, [('espera antes', 118), ('de pagar', 118), ('en hacoo', 118)], y0=1330),
  s("Mira tu total. El mío, setenta y siete con cincuenta.", 1.9, 2.0, [('mira tu total', 104), ('77,50 €', 124)], spot='t0'),
  s("Y ahora mira esta casilla.", 2.0, 2.3, [('y esta', 112), ('casilla', 112)], spot='f', cy=1180),
  s("Pon ele, e, dieciocho,", 2.45, 4.75, [('LE18', 160)], box='f', cy=1165),
  s("solicitar,", 4.75, 5.68, [('solicitar', 112)], hand=1),
  s("y el total cambia: sesenta y tres con cincuenta y cinco.", 5.8, 6.8, [('63,55 €', 160)], spot='t'),
  s("Trece con noventa y cinco menos.", 6.8, 7.2, [('-13,95 €', 150)], spot='c'),
  s("Descuenta hasta dieciocho euros. Guárdalo.", 7.2, 7.3, [('hasta 18 €', 118), ('guárdalo', 90)], sub=('LE18', 76, 'n_pin'), box='t')]),
'M1': dict(rec=SE, seo='cupón hacoo 25% diciembre envío gratis', y=1330, S=[
  s("Esta casilla de Hacoo, no la dejes vacía.", .3, .5, [('no dejes vacía', 104), ('esta casilla', 104), ('de hacoo', 118)], spot='f', y0=1190),
  s("Vacía, el pedido son setenta con noventa y cuatro.", .5, .6, [('casilla vacía', 88), ('70,94 €', 140)], spot='t0'),
  s("Con el código ese, e, veinticinco,", 2.9, 5.7, [('SE25', 160)], box='f', cy=1080),
  s("y solicitar,", 6.7, 7.42, [('solicitar', 112)], hand=1, cy=1080),
  s("son cincuenta y tres con veinte.", 7.46, 8.3, [('con el código', 88), ('53,20 €', 140)], spot='t'),
  s("Diecisiete con setenta y cuatro menos,", 8.3, 8.4, [('-17,74 €', 150)], spot='c'),
  s("y el envío, a cero.", 8.4, 8.42, [('envío', 104), ('0,00 €', 130)], spot='s'),
  s("Es un veinticinco por ciento. Guárdalo antes de pedir.", 9.2, 10.4, [('-25 %', 150), ('guárdalo', 92)], sub=('SE25', 72, 'n_pin'), box='k', cy=1290)]),
'M2': dict(rec=SE, seo='código descuento hacoo SE25 25% menos', y=1130, S=[
  s("Cupón de Hacoo del veinticinco por ciento. Este es el resultado.", 7.6, 8.3, [('cupón hacoo', 116), ('25 % menos', 124)], sub=('53,20 €', 84, 'n_fire'), box='t', y0=1210),
  s("Y así era antes.", 8.3, .3, [('antes', 128)], rew=1),
  s("Setenta con noventa y cuatro.", .4, .5, [('70,94 €', 160)], box='t0'),
  s("Toco la casilla y pongo ese, e, veinticinco,", 1.9, 5.7, [('SE25', 160)], box='f'),
  s("le doy a solicitar,", 6.4, 7.42, [('solicitar', 112)], hand=1),
  s("y ahí está el descuento.", 7.46, 8.3, [('-17,74 €', 150)], box='c', cam=(1.25, 1055, 1), yy=1290),
  s("Envío gratis incluido, en productos específicos.", 9.2, 10.4, [('envío gratis', 112), ("productos específicos", 68)], sub=("con SE25", 64, 'n_truck'), box='k', yy=1290),
  s("Pásaselo a quien tenga algo en el carrito.", 10.4, 11.0, [('pásaselo', 124)], sub=('SE25', 80, 'n_gift'), box='k', yy=1290)]),
'N1': dict(rec=H1, seo='cupón 180€ hacoo código HACOO180', y=1130, S=[
  s("El cupón de Hacoo de ciento ochenta euros, en mi pedido.", .4, .9, [('hacoo', 150), ('cupón 180 €', 128)], sub=('(en mi pedido)', 64, 'n_gift'), y0=1200),
  s("Dos artículos, setenta con noventa y cuatro.", .9, 1.6, [('2 artículos', 88), ('70,94 €', 140)], box='t0', cam=(1.28, 1155, 1), yy=1290),
  s("Bajo a la casilla y escribo Hacoo ciento ochenta,", 2.6, 5.5, [('HACOO180', 128)], box='f', cam=(1.28, 690, 0), yy=1240),
  s("solicitar,", 6.4, 7.44, [('solicitar', 112)], hand=1, cam=(1.28, 690, 1), yy=1240),
  s("y me descuenta los setenta con noventa y cuatro.", 7.5, 8.35, [('-70,94 €', 150)], box='c', cam=(1.28, 1055, 1), yy=1290),
  s("Si tu pedido es más grande, cubre hasta ciento ochenta.", 8.9, 9.8, [('cubre hasta', 88), ('180 €', 160)], box='k', yy=1290),
  s("Solo en productos seleccionados. Guárdalo.", 9.8, 9.9, [('productos', 92), ('seleccionados', 92)], sub=('HACOO180', 72, 'n_pin'), box='k', yy=1290)]),
'O1': dict(rec=FR, seo='code promo hacoo 120HACOO réduction décembre', y=1190, S=[
  s("Trente-six livres de moins sur ma commande Hacoo.", 5.74, 5.84, [('-£36.15 sur', 112), ('ma commande', 112), ('hacoo', 124)], box='c', y0=1240),
  s("Retour en arrière.", 5.62, .3, [('retour', 124), ('en arrière', 112)], rew=1),
  s("Deux articles, livraison à zéro, total trente-six quinze.", .4, .6, [('2 articles', 88), ('£36.15', 140)], box='t0'),
  s("La case est ici. J'y mets cent vingt Hacoo,", 1.2, 4.2, [('120HACOO', 128)], box='f', cy=1100),
  s("appliquer,", 4.75, 5.62, [('appliquer', 112)], hand=1),
  s("et la ligne coupon se remplit.", 5.72, 5.84, [('coupon', 88), ('-£36.15', 140)], box='c', cam=(1.25, 1147, 1), cy=1320),
  s("Ça marche jusqu'à cent vingt, sur des produits sélectionnés.", 6.3, 7.1, [("jusqu'à 120", 118), ('produits sélectionnés', 68)], box='k', cy=1290),
  s("Enregistre-le avant de commander.", 7.1, 7.2, [('enregistre-le', 104)], sub=('120HACOO', 76, 'n_pin'), box='k', cy=1290)]),
'O2': dict(rec=FR, seo='code hacoo france où mettre le code promo', y=1370, S=[
  s("Cette case sur Hacoo, ne la laisse pas vide.", .35, .45, [('ne laisse pas', 104), ('cette case vide', 104), ('sur hacoo', 118)], spot='f', y0=1220),
  s("Vide, je paie trente-six livres quinze.", .45, .5, [('case vide', 92), ('£36.15', 140)], spot='t0'),
  s("Dans la case, je tape cent vingt Hacoo,", 1.4, 4.2, [('120HACOO', 128)], box='f', cy=1100),
  s("j'appuie sur appliquer,", 4.75, 5.62, [('appliquer', 112)], hand=1, cy=1190),
  s("et le coupon retire tout le prix des articles.", 5.72, 5.84, [('coupon', 92), ('-£36.15', 140)], spot='c'),
  s("Les frais de port, ici, étaient déjà à zéro.", 5.72, 5.8, [('frais de port', 96), ('£0.00', 130)], spot='s2'),
  s("C'est jusqu'à cent vingt, sur des produits sélectionnés. Garde-le.", 6.3, 7.1, [("jusqu'à 120", 118), ('produits sélectionnés', 64)], sub=('garde-le', 72, 'n_pin'), box='k', cy=1290)]),
'O3': dict(rec=F2, seo='code promo hacoo sans code vs avec code', y=1190, S=[
  s("Ma commande Hacoo, sans code et avec code.", .3, .4, [('hacoo', 140), ('sans code', 108), ('vs avec code', 108)], y0=1210),
  s("Sans code, trente-six livres quinze.", .4, .45, [('sans code', 88), ('£36.15', 140)], box='t0'),
  s("Avec, vingt-sept livres onze.", 5.72, 5.74, [('avec code', 88), ('£27.11', 140)], box='t', wipe=1),
  s("Le code, c'est S, E, vingt-cinq. Il se met ici.", 1.0, 3.3, [('SE25', 160)], box='f', cy=1100, wipe=1),
  s("Appliquer,", 4.8, 5.62, [('appliquer', 112)], hand=1),
  s("et neuf livres de moins.", 5.7, 5.74, [('-£9.04', 150)], box='c', cam=(1.25, 1147, 1), cy=1320),
  s("Vingt-cinq pour cent, livraison offerte.", 6.5, 6.8, [('-25 %', 150), ('livraison offerte', 80)], box='k', cy=1290),
  s("Envoie-le à ton pote qui commande sur Hacoo.", 6.8, 6.9, [('envoie-le', 112), ('à ton pote', 92)], sub=('SE25', 80, 'n_gift'), box='k', cy=1290)]),
'P1': dict(rec=E1, seo='hacoo discount code december 2026', y=1240, S=[
  s("Same Hacoo order, with a code and without.", 4.62, 4.7, [('hacoo', 140), ('with code', 108), ('vs no code', 108)], y0=1290),
  s("No code: seventy thirty-four.", 4.65, 4.7, [('no code', 92), ('70,34 €', 140)], box='t0'),
  s("With the code, the coupon line fills up.", 9.1, 9.3, [('with code', 92), ('-70,34 €', 140)], box='c', wipe=1),
  s("Here's where it goes. One twenty Hacoo, all together,", 5.25, 7.9, [('120HACOO', 128)], box='f', cy=1170, wipe=1),
  s("then tap apply.", 8.4, 8.9, [('apply', 124)], hand=1),
  s("It covers up to a hundred and twenty euros,", 9.0, 9.8, [('up to 120 €', 124)], box='c', cam=(1.25, 1159, 1), yy=1390),
  s("on selected products, so check your basket first.", 9.8, 10.4, [('selected', 104), ('products only', 104)], sub=('check your basket', 62, 'n_bag'), box='t'),
  s("Save it, or send it to whoever orders on Hacoo.", 10.4, 10.6, [('save it', 130)], sub=('120HACOO', 78, 'n_pin'), box='t')]),
})
E2 = ('en120b.mp4', [(0, 2.66, (150, 195, 900, 262)), (2.661, 4.3, (20, 650, 1110, 840)), (4.301, 9.9, (20, 550, 1110, 745))])
BX['en120b.mp4'] = dict(f=(20, 860, 1160, 985), b=(972, 913), t0=(15, 1335, 1165, 1433), t=(15, 1335, 1165, 1433), c=(15, 1238, 1165, 1332), s=(15, 1148, 1165, 1238), k=(10, 968, 1170, 1318), tt=(15, 1433, 1165, 1535))
def two(p, a, b, act, la, lb, **k): return s(p, a, a, [], two=(a, b, act, la, lb), **k)
J.update({
'Q1': dict(rec=LE, seo='código hacoo LE18 descuento navidad', y=1300, S=[
  two("Dos pedidos de Hacoo iguales, menos en una cosa.", 1.8, 6.9, 0, None, None, hk=[('hacoo', 150), ('mismo pedido', 112)], sub=('(cambia una cosa)', 64, 'n_eyes')),
  two("Arriba, sin código: setenta y siete con cincuenta.", 1.8, 6.9, 1, 'sin código', 'con código'),
  two("Abajo, con código: sesenta y tres con cincuenta y cinco.", 1.8, 6.9, 2, 'sin código', 'con código'),
  s("Lo que cambia es esto: ele, e, dieciocho,", 2.45, 4.75, [('LE18', 160)], box='f', cy=1165),
  s("solicitar,", 4.75, 5.68, [('solicitar', 112)], hand=1),
  s("y se van trece con noventa y cinco.", 5.75, 6.8, [('-13,95 €', 150)], box='c', cam=(1.25, 1318, 1), yy=1370),
  s("Es el dieciocho por ciento, hasta dieciocho euros. Guárdalo.", 6.8, 7.3, [('-18 %', 140), ('hasta 18 €', 90)], sub=('LE18', 76, 'n_pin'), box='t', yy=1340)]),
'Q2': dict(rec=LE, seo='cupón hacoo navidad 2026 LE18', y=1300, S=[
  s("Cupón de Hacoo para esta Navidad: dieciocho por ciento.", 1.8, 1.9, [('cupón hacoo', 118), ('navidad', 140)], sub=('18 % menos', 76, 'n_snow'), y0=1350),
  s("Yo tenía setenta y siete con cincuenta en el pedido.", 1.9, 2.2, [('77,50 €', 160)], box='t0'),
  s("Escribí ele, e, dieciocho,", 2.45, 4.75, [('LE18', 160)], box='f', cy=1165),
  s("toqué solicitar,", 4.75, 5.68, [('solicitar', 112)], hand=1),
  s("y mira el total ahora: sesenta y tres con cincuenta y cinco.", 5.76, 6.8, [], count=(77.5, 63.55, '€'), box='t', cam=(1.25, 1412, 1), yy=1400),
  s("El máximo que quita son dieciocho euros.", 6.8, 7.2, [('máximo', 92), ('18 €', 160)], box='t', yy=1330),
  s("Pásaselo a quien vaya a pedir algo.", 7.2, 7.3, [('pásaselo', 124)], sub=('LE18', 80, 'n_gift'), box='t', yy=1330)]),
'Q3': dict(rec=ES, seo='cupón 120€ hacoo cómo funciona', y=1130, S=[
  s("Qué le hace a este carrito un cupón de ciento veinte euros.", .2, 2.3, [('cupón 120 €', 124), ('en mi carrito', 112), ('de hacoo', 124)], y0=900),
  s("El producto cuesta treinta y cinco con cuarenta y siete,", 4.1, 5.3, [('producto 35,47 €', 88)], top=1000),
  s("y el envío, tres con setenta.", 5.3, 5.9, [('producto 35,47 €', 88), ('envío 3,70 €', 88)], top=1000, box='s'),
  s("Escribo ciento veinte Hacoo en la casilla,", 6.5, 9.3, [('120HACOO', 128)], box='f'),
  s("solicitar,", 9.5, 10.17, [('solicitar', 112)], hand=1),
  s("y el producto lo quita entero.", 10.24, 11.4, [('-35,47 €', 150)], box='c', cam=(1.25, 1048, 1), yy=1330),
  s("Queda el envío: tres con setenta.", 11.4, 11.7, [('pago 3,70 €', 128)], sub=('solo el envío', 66, 'n_truck'), box='t', yy=1300),
  s("Vale para productos seleccionados, hasta ciento veinte. Guárdalo.", 14.0, 15.1, [('hasta 120 €', 118), ('productos seleccionados', 62)], sub=('120HACOO', 72, 'n_pin'), box='k', yy=1290)]),
'Q4': dict(rec=FR, seo='code promo hacoo noël 2026 120HACOO', y=1190, S=[
  two("Deux commandes Hacoo identiques, sauf un détail.", .4, 5.74, 0, None, None, hk=[('hacoo', 150), ('même commande', 104)], sub=('(un seul détail)', 64, 'n_eyes')),
  two("En haut, sans code : trente-six livres quinze.", .4, 5.74, 1, 'sans code', 'avec code'),
  two("En bas, avec code : le coupon enlève tout.", .4, 5.74, 2, 'sans code', 'avec code'),
  s("Le détail, c'est ça : cent vingt Hacoo,", 1.4, 4.2, [('120HACOO', 128)], box='f', cy=1100),
  s("appliquer,", 4.75, 5.62, [('appliquer', 112)], hand=1),
  s("et voilà la ligne du coupon.", 5.72, 5.82, [('-£36.15', 150)], box='c', cam=(1.25, 1147, 1), cy=1320),
  s("Jusqu'à cent vingt, sur des produits sélectionnés. Envoie-le à un pote.", 6.3, 7.1, [("jusqu'à 120", 118), ('produits sélectionnés', 64)], sub=('120HACOO', 72, 'n_gift'), box='k', cy=1290)]),
'Q5': dict(rec=E2, seo='hacoo coupon code 120HACOO december', y=1300, S=[
  s("My Hacoo basket, four things in it.", .4, 2.3, [('my hacoo', 128), ('basket', 128)], sub=('4 items', 80, 'n_bag'), y0=1410),
  s("One hundred thirty-eight, seventy-six.", 3.5, 4.2, [('138,76 €', 160)], box='tt', yy=1390),
  s("I type one twenty Hacoo in the coupon box,", 5.3, 8.1, [('120HACOO', 128)], box='f', yy=1185),
  s("tap apply,", 8.1, 8.43, [('apply', 124)], hand=1),
  s("and watch the total: eighteen seventy-six.", 8.5, 9.2, [], count=(138.76, 18.76, '€'), box='t', cam=(1.25, 1384, 1), yy=1350),
  s("That's a hundred and twenty off, and that's the maximum.", 8.7, 9.2, [('-120 €', 160), ('the maximum', 80)], box='c', yy=1330),
  s("Selected products only. Save it before you order.", 11.0, 12.0, [('selected products', 88), ('save it', 124)], sub=('120HACOO', 76, 'n_pin'), box='k', yy=1290)]),
'Q6': dict(rec=H1, seo='código hacoo promociones cupón 180€', y=1130, S=[
  two("El mismo carrito de Hacoo, dos precios.", .5, 8.2, 0, None, None, hk=[('mismo carrito', 112), ('2 precios', 140)], sub=('hacoo', 90, 'n_bag')),
  two("Este no lleva código: setenta con noventa y cuatro.", .5, 8.2, 1, 'sin código', 'con código'),
  two("Y este sí: el cupón lo cubre entero.", .5, 8.2, 2, 'sin código', 'con código'),
  s("El código es Hacoo ciento ochenta,", 2.8, 5.4, [('HACOO180', 128)], box='f'),
  s("solicitar,", 6.7, 7.44, [('solicitar', 112)], hand=1),
  s("y aparece el descuento en rojo.", 7.5, 8.35, [('-70,94 €', 150)], box='c', cam=(1.25, 1055, 1), yy=1290),
  s("Cubre hasta ciento ochenta euros, en productos seleccionados. Guárdalo.", 8.9, 9.8, [('hasta 180 €', 118), ('productos seleccionados', 62)], sub=('HACOO180', 72, 'n_pin'), box='k', yy=1290)]),
'Q7': dict(rec=ES, seo='hacoo cupón 120HACOO sin y con código', y=1130, S=[
  s("Estas zapatillas, en Hacoo, tienen dos precios.", .2, 1.9, [('2 precios', 140), ('en hacoo', 124)], sub=('mira', 72, 'n_eyes'), y0=900),
  two("Sin código, treinta y nueve con diecisiete.", 5.0, 11.95, 1, 'sin código', 'con código'),
  two("Con código, tres con setenta.", 5.0, 11.95, 2, 'sin código', 'con código'),
  s("El código es ciento veinte Hacoo,", 6.5, 9.3, [('120HACOO', 128)], box='f'),
  s("solicitar,", 9.5, 10.17, [('solicitar', 112)], hand=1),
  s("y te dice que ya tienes el cupón.", 10.24, 11.6, [('cupón', 100), ('aplicado', 124)], yy=1330),
  s("Hasta ciento veinte euros, en productos seleccionados. Pásaselo a alguien.", 14.0, 15.1, [('hasta 120 €', 118), ('productos seleccionados', 62)], sub=('120HACOO', 72, 'n_gift'), box='k', yy=1290)]),
'Q8': dict(rec=SE, seo='cupón descuento hacoo navidad 25%', y=1130, S=[
  s("Código de Hacoo del veinticinco por ciento, con el envío incluido.", .3, .5, [('código hacoo', 118), ('25 % menos', 124)], sub=('+ envío gratis', 72, 'n_truck'), y0=1200),
  s("Pedido de setenta con noventa y cuatro.", .5, .6, [('70,94 €', 160)], box='t0'),
  s("En la casilla: ese, e, veinticinco,", 2.9, 5.7, [('SE25', 160)], box='f'),
  s("solicitar,", 6.7, 7.42, [('solicitar', 112)], hand=1),
  s("y el total baja solo, a cincuenta y tres con veinte.", 7.46, 8.35, [], count=(70.94, 53.20, '€'), box='t', cam=(1.25, 1155, 1), yy=1310),
  s("Diecisiete con setenta y cuatro que te ahorras.", 8.0, 8.35, [('ahorro', 92), ('17,74 €', 150)], box='c', yy=1290),
  s("Es para productos específicos. Guárdalo antes de comprar.", 9.2, 10.6, [('-25 %', 140), ('productos específicos', 64)], sub=('SE25', 80, 'n_pin'), box='k', yy=1290)]),
'Q9': dict(rec=SE, seo='qué hace el código SE25 hacoo descuento', y=1130, S=[
  s("Esto es lo que hace el código ese, e, veinticinco en Hacoo.", .3, .5, [('qué hace', 112), ('SE25', 150), ('en hacoo', 118)], y0=1200),
  s("Lo pones en la casilla,", 2.9, 5.0, [('SE25', 160)], box='f'),
  s("solicitar,", 6.7, 7.42, [('solicitar', 112)], hand=1),
  s("y fíjate en tres cosas. Un veinticinco por ciento menos,", 7.46, 8.3, [('-25 %', 100, 'check')], top=1010, box='c'),
  s("el envío, a cero,", 8.3, 8.35, [('-25 %', 100, 'check'), ('envío 0,00 €', 100, 'check')], top=1010, box='s'),
  s("y el total queda en cincuenta y tres con veinte.", 8.35, 8.4, [('-25 %', 100, 'check'), ('envío 0,00 €', 100, 'check'), ('total 53,20 €', 100, 'check')], top=1010, box='t'),
  s("Antes eran setenta con noventa y cuatro.", .5, .55, [('antes', 88), ('70,94 €', 150)], box='t0', wipe=1, yy=1290),
  s("Funciona en productos específicos. Guárdalo.", 9.2, 10.4, [('guárdalo', 124), ('productos específicos', 64)], sub=('SE25', 80, 'n_pin'), box='k', yy=1290)]),
'R1': dict(rec=FR, seo='code réduction hacoo 120HACOO noël', y=1190, S=[
  s("Ce que fait le code cent vingt Hacoo, en vrai.", .35, .45, [('que fait', 112), ('120HACOO ?', 128)], sub=('sur ma commande', 66, 'n_eyes'), y0=1230),
  s("Je le tape dans la case du code promo,", 1.4, 4.2, [('120HACOO', 128)], box='f', cy=1100),
  s("appliquer,", 4.75, 5.62, [('appliquer', 112)], hand=1),
  s("et là : trente-six livres quinze en moins,", 5.72, 5.76, [('-£36.15', 100, 'check')], top=1090, box='c'),
  s("frais de port à zéro,", 5.76, 5.78, [('-£36.15', 100, 'check'), ('port £0.00', 100, 'check')], top=1090, box='s2'),
  s("et le coupon est bien appliqué.", 5.78, 5.8, [('-£36.15', 100, 'check'), ('port £0.00', 100, 'check'), ('appliqué', 100, 'check')], top=1090, box='t'),
  s("Le plafond, c'est cent vingt, sur des produits sélectionnés.", 6.3, 7.1, [('maximum 120', 112), ('produits sélectionnés', 68)], box='k', cy=1290),
  s("Garde-le pour ta commande.", 7.1, 7.2, [('garde-le', 128)], sub=('120HACOO', 76, 'n_pin'), box='k', cy=1290)]),
'R2': dict(rec=F2, seo='code promo hacoo livraison gratuite SE25', y=1190, S=[
  s("Code promo Hacoo : vingt-cinq pour cent, livraison comprise.", .3, .4, [('code promo', 118), ('hacoo -25 %', 118)], sub=('+ livraison offerte', 68, 'n_truck'), y0=1230),
  s("Ma commande fait trente-six livres quinze.", .4, .45, [('£36.15', 160)], box='t0'),
  s("J'écris S, E, vingt-cinq,", 1.0, 3.3, [('SE25', 160)], box='f', cy=1100),
  s("j'applique,", 4.8, 5.62, [("j'applique", 112)], hand=1),
  s("et le total descend à vingt-sept livres onze.", 5.7, 5.74, [], count=(36.15, 27.11, '£'), box='t', cam=(1.25, 1250, 1), cy=1330),
  s("Ça fait neuf livres quatre de moins.", 5.74, 5.76, [('-£9.04', 150)], box='c'),
  s("Valable sur des produits spécifiques. Enregistre-le.", 6.5, 6.9, [('-25 %', 140), ('produits spécifiques', 66)], sub=('SE25', 80, 'n_pin'), box='k', cy=1290)]),
'R3': dict(rec=EN, seo='hacoo 90% off code 90SALES', y=1240, S=[
  two("Same Hacoo order, two totals.", 4.4, 9.8, 0, None, None, hk=[('90% OFF', 150), ('on hacoo', 124)], sub=('(1 item)', 72, 'n_fire')),
  two("No code: seventy thirty-four.", 4.4, 9.8, 1, 'no code', 'with code'),
  two("With the code: thirty-two sixty-three.", 4.4, 9.8, 2, 'no code', 'with code'),
  s("You type ninety sales in the coupon box,", 5.55, 8.4, [('90SALES', 140)], box='f', cy=1170),
  s("hit apply,", 8.4, 8.93, [('apply', 124)], hand=1),
  s("and it takes ninety percent off one item.", 9.0, 9.9, [('-37,71 €', 150)], sub=('90% off 1 item', 70, 'n_fire'), box='c', cam=(1.25, 1159, 1), cy=1400),
  s("One item, not the whole basket. Save it for later.", 9.9, 10.5, [('1 item only', 116), ('save it', 92)], sub=('90SALES', 76, 'n_pin'), box='t', cy=1400)]),
})
J.update({
'S1': dict(rec=ES, seo='cupón hacoo 120€ código descuento 120HACOO', y=1130, S=[
  s("Voy a pagar esto en Hacoo, pero antes le pongo el cupón.", .2, 2.4, [('cupón hacoo', 124), ('120 €', 160)], sub=('(míralo en mi carrito)', 62, 'n_bag'), y0=920),
  s("Con el envío me sale por treinta y nueve con diecisiete.", 4.1, 5.5, [('39,17 €', 150)], sub=('con el envío', 64, None), box='t0', yy=1300),
  s("Toco la casilla y escribo ciento veinte Hacoo,", 6.2, 9.3, [('120HACOO', 128)], box='f'),
  s("le doy a solicitar,", 9.4, 10.17, [('solicitar', 112)], hand=1),
  s("y el cupón descuenta treinta y cinco con cuarenta y siete.", 10.24, 11.4, [('-35,47 €', 150)], box='c', cam=(1.25, 1048, 1), yy=1330),
  s("Al final pago tres con setenta.", 11.4, 11.9, [('pago 3,70 €', 136)], box='t', yy=1300),
  s("Va con productos seleccionados, hasta ciento veinte euros.", 14.0, 15.0, [('hasta 120 €', 124), ('productos seleccionados', 64)], box='k', yy=1290),
  s("Guárdalo y lo tienes para tu próximo pedido.", 15.0, 15.1, [('guárdalo', 130)], sub=('120HACOO', 76, 'n_pin'), box='k', yy=1290)]),
})
J.update({
'X1': dict(rec=H1, seo='', y=1130, bar=[(0, 'cupón hacoo 180 €'), (2, 'dónde poner código hacoo'), (4, 'hacoo pedido 0 €')], S=[
  s("Si buscas un cupón de Hacoo de ciento ochenta, mira mi pedido.", .4, .9, [('cupón hacoo', 124), ('de 180 €', 150)], sub=('(mira mi pedido)', 62, 'n_eyes'), y0=1200),
  s("Dos artículos: setenta con noventa y cuatro.", .9, 1.6, [('2 artículos', 90), ('70,94 €', 150)], box='t0'),
  s("Bajo a la casilla del cupón y pongo Hacoo ciento ochenta,", 2.6, 5.5, [('HACOO180', 128)], box='f', tc=1),
  s("solicitar,", 6.4, 7.44, [('solicitar', 112)], hand=1),
  s("y el cupón quita los setenta con noventa y cuatro enteros.", 7.5, 8.35, [('-70,94 €', 150)], box='c', cam=(1.25, 1055, 1), yy=1290, fl=1),
  s("Total del pedido: cero euros.", 8.35, 8.6, [('total', 92), ('0,00 €', 170)], box='t', yy=1290),
  s("Cubre hasta ciento ochenta euros, en productos seleccionados. Guárdalo.", 8.9, 9.8, [('hasta 180 €', 118), ('productos seleccionados', 62)], sub=('HACOO180', 72, 'n_pin'), box='k', yy=1290)]),
'X2': dict(rec=ES, seo='', y=1130, bar=[(0, 'cupón hacoo 120 €'), (2, 'cómo usar cupón hacoo'), (5, 'hacoo solo pago envío')], S=[
  s("Pagué tres con setenta en Hacoo por unas zapatillas.", 11.4, 11.9, [('pagué 3,70 €', 124), ('en hacoo', 124)], sub=('por unas zapatillas', 62, 'n_bag'), box='t', y0=1300),
  s("Te enseño cómo, desde el carrito.", 11.9, .3, [('desde el carrito', 104)], rew=1),
  s("Treinta y cinco con cuarenta y siete, más el envío.", .3, 2.4, [('35,47 €', 150)], sub=('+ envío', 64, 'n_truck'), cy=900),
  s("En la casilla del cupón escribo ciento veinte Hacoo,", 6.5, 9.3, [('120HACOO', 128)], box='f', tc=1),
  s("solicitar,", 9.5, 10.17, [('solicitar', 112)], hand=1),
  s("y mira cómo baja el total.", 10.24, 11.4, [], count=(39.17, 3.70, '€'), box='t', cam=(1.25, 1147, 1), yy=1330, fl=1),
  s("Solo pago el envío. El cupón llega hasta ciento veinte euros, en productos seleccionados.", 14.0, 15.0, [('solo el envío', 112), ('productos seleccionados', 62)], box='k', yy=1290),
  s("Guárdalo para tu próximo pedido.", 15.0, 15.1, [('guárdalo', 130)], sub=('120HACOO', 76, 'n_pin'), box='k', yy=1290)]),
'X3': dict(rec=SE, seo='', y=1130, bar=[(0, 'código hacoo 25%'), (1, 'código hacoo SE25'), (4, 'hacoo envío gratis')], S=[
  s("Código de Hacoo del veinticinco por ciento, y con el envío a cero.", .3, .5, [('código hacoo', 118), ('-25 %', 160)], sub=('+ envío 0,00 €', 64, 'n_truck'), y0=1200),
  s("Uno: en el pedido, la casilla del cupón.", .5, 2.6, [('1.', 150), ('la casilla', 104)], box='f'),
  s("Dos: escribe ese, e, veinticinco.", 2.9, 5.7, [('2.', 150), ('SE25', 150)], box='f', tc=1),
  s("Tres: solicitar.", 6.7, 7.42, [('3.', 150), ('solicitar', 104)], hand=1),
  s("Y el total baja de setenta con noventa y cuatro a cincuenta y tres con veinte.", 7.46, 8.35, [], count=(70.94, 53.20, '€'), box='t', cam=(1.25, 1155, 1), yy=1310, fl=1),
  s("Te ahorras diecisiete con setenta y cuatro.", 8.35, 8.4, [('ahorras', 92), ('17,74 €', 150)], box='c', yy=1290),
  s("Funciona en productos específicos. Guárdalo.", 9.2, 10.4, [('guárdalo', 124), ('productos específicos', 64)], sub=('SE25', 80, 'n_pin'), box='k', yy=1290)]),
'X4': dict(rec=H1, seo='', y=1330, bar=[(0, 'código descuento pedido 0 €'), (4, 'código HACOO180'), (8, 'cupón 180 € diciembre 2026')], lab='Buscar', S=[
  s("Tu pedido puede salir a cero euros. Mira estas tres líneas.", .5, .55, [('mi pedido', 112), ('a 0 €', 170)], sub=('(mira 3 líneas)', 62, 'n_eyes'), y0=1200),
  s("El total: setenta con noventa y cuatro.", .55, .6, [('el total', 100), ('70,94 €', 130)], spot='t0'),
  s("El envío, que ya sale gratis.", .6, .65, [('el envío', 100), ('0,00 €', 130)], spot='s'),
  s("Y la casilla del cupón, que está vacía.", .65, 2.6, [('el cupón', 100), ('vacío', 130)], spot='f'),
  s("Pongo Hacoo ciento ochenta,", 2.8, 5.5, [('HACOO180', 128)], box='f', cy=1080, tc=1),
  s("solicitar,", 6.4, 7.44, [('solicitar', 112)], hand=1, cy=1080),
  s("y el cupón se lo come todo.", 7.5, 8.35, [('-70,94 €', 140)], spot='c', fl=1),
  s("Total: cero euros.", 8.35, 8.5, [('total', 100), ('0,00 €', 160)], spot='t'),
  s("Hasta ciento ochenta euros, en productos seleccionados. Guárdalo.", 8.9, 9.8, [('hasta 180 €', 118), ('productos seleccionados', 62)], sub=('HACOO180', 72, 'n_pin'), box='k', cy=1290)]),
'X5': dict(rec=ES, seo='', y=1130, bar=[(0, 'hacoo con cupón y sin cupón'), (3, 'código hacoo 120HACOO'), (6, 'cupón hacoo diciembre 2026')], S=[
  two("El mismo carrito de Hacoo. Arriba sin cupón, abajo con cupón.", 5.0, 11.95, 0, None, None, hk=[('mismo carrito', 112), ('2 totales', 140)], sub=('hacoo', 90, 'n_bag')),
  two("Sin cupón, treinta y nueve con diecisiete.", 5.0, 11.95, 1, 'sin cupón', 'con cupón'),
  two("Con cupón, tres con setenta.", 5.0, 11.95, 2, 'sin cupón', 'con cupón'),
  s("El cupón es ciento veinte Hacoo,", 6.5, 9.3, [('120HACOO', 128)], box='f', tc=1),
  s("y se aplica aquí, en solicitar.", 9.5, 10.17, [('solicitar', 112)], hand=1),
  s("Quita el producto entero: treinta y cinco con cuarenta y siete.", 10.24, 11.4, [('-35,47 €', 150)], box='c', cam=(1.25, 1048, 1), yy=1330, fl=1),
  s("Lo que queda es el envío. Cubre hasta ciento veinte euros, en productos seleccionados.", 14.0, 15.0, [('queda el envío', 104), ('hasta 120 €', 104)], box='k', yy=1290),
  s("Pásaselo a quien compre en Hacoo.", 15.0, 15.1, [('pásaselo', 124)], sub=('120HACOO', 76, 'n_gift'), box='k', yy=1290)]),
'X6': dict(rec=FR, seo='', y=1190, bar=[(0, 'code promo hacoo'), (1, 'où mettre le code hacoo'), (2, 'code hacoo 120HACOO'), (5, 'code promo hacoo décembre 2026')], S=[
  s("Comment mettre un code promo Hacoo, en trois étapes.", .35, .45, [('code promo', 118), ('hacoo', 150)], sub=('(3 étapes)', 62, 'check'), y0=1200),
  s("Un : la case du code, sur la page de paiement.", .45, 1.3, [('1.', 150), ('la case du code', 96)], box='f'),
  s("Deux : cent vingt Hacoo, tout attaché.", 1.4, 4.2, [('2.', 150), ('120HACOO', 128)], box='f', cy=1100, tc=1),
  s("Trois : appliquer.", 4.75, 5.62, [('3.', 150), ('appliquer', 104)], hand=1),
  s("Et le coupon enlève trente-six livres quinze.", 5.72, 5.84, [('-£36.15', 150)], box='c', cam=(1.25, 1147, 1), cy=1320, fl=1),
  s("Total de la commande : zéro.", 5.84, 5.9, [('total', 100), ('£0.00', 160)], box='t', cy=1320),
  s("Jusqu'à cent vingt, sur des produits sélectionnés. Garde-le.", 6.3, 7.1, [("jusqu'à 120", 118), ('produits sélectionnés', 64)], sub=('120HACOO', 72, 'n_pin'), box='k', cy=1290)]),
'X7': dict(rec=F2, seo='', y=1190, bar=[(0, 'code promo hacoo -25%'), (3, 'code hacoo SE25'), (6, 'hacoo livraison offerte')], S=[
  s("Code promo Hacoo à vingt-cinq pour cent : voilà ce qu'il fait.", 5.7, 5.74, [('code promo', 112), ('hacoo -25 %', 112)], sub=('de £36.15 à £27.11', 66, 'n_fire'), box='t', y0=1240),
  s("Je reviens au début.", 5.74, .3, [('retour', 130)], rew=1),
  s("Trente-six livres quinze, sans code.", .4, .45, [('sans code', 90), ('£36.15', 150)], box='t0'),
  s("Dans la case, S, E, vingt-cinq,", 1.0, 3.3, [('SE25', 160)], box='f', cy=1100, tc=1),
  s("appliquer,", 4.8, 5.62, [('appliquer', 112)], hand=1),
  s("et le total redescend.", 5.7, 5.74, [], count=(36.15, 27.11, '£'), box='t', cam=(1.25, 1250, 1), cy=1330, fl=1),
  s("En plus, livraison offerte, sur des produits spécifiques. Envoie-le à un pote.", 6.5, 6.9, [('livraison offerte', 96), ('produits spécifiques', 62)], sub=('SE25', 80, 'n_gift'), box='k', cy=1290)]),
'X8': dict(rec=FR, seo='', y=1190, bar=[(0, 'code 120HACOO marche ?'), (2, 'code promo hacoo'), (5, 'commande hacoo £0')], S=[
  s("Est-ce que le code cent vingt Hacoo marche ? Je te montre sur ma commande.", .35, .45, [('le code', 112), ('120HACOO', 128), ('marche ?', 128)], y0=1150),
  s("Deux articles, trente-six livres quinze.", .45, .6, [('2 articles', 96), ('£36.15', 140)], box='t0'),
  s("Je tape le code dans la case : cent vingt Hacoo, tout attaché,", 1.4, 4.2, [('120HACOO', 128)], box='f', cy=1100, tc=1),
  s("j'appuie sur appliquer,", 4.75, 5.62, [('appliquer', 112)], hand=1),
  s("et la réponse est là : moins trente-six livres quinze.", 5.72, 5.84, [('oui', 170), ('-£36.15', 120)], box='c', cam=(1.25, 1147, 1), cy=1320, fl=1),
  s("La livraison était déjà à zéro, donc je paie zéro.", 5.84, 5.9, [('je paie', 100), ('£0.00', 160)], box='t', cy=1320),
  s("Ça marche jusqu'à cent vingt, sur des produits sélectionnés. Garde-le.", 6.3, 7.1, [("jusqu'à 120", 118), ('produits sélectionnés', 64)], sub=('120HACOO', 72, 'n_pin'), box='k', cy=1290)]),
'X9': dict(rec=EN, seo='', y=1240, bar=[(0, 'hacoo 90% off code'), (2, 'hacoo code 90SALES'), (5, 'hacoo discount code 2026')], S=[
  s("Ninety percent off on Hacoo. Here's what it does to my order.", 4.3, 4.6, [('hacoo', 150), ('90% off', 150)], sub=('(1 item)', 66, 'n_fire'), y0=1200),
  s("Seventy thirty-four before the code.", 4.6, 5.4, [('before', 92), ('70,34 €', 150)], box='t0'),
  s("Coupon box: ninety sales,", 5.55, 8.4, [('90SALES', 140)], box='f', cy=1170, tc=1),
  s("apply,", 8.4, 8.93, [('apply', 124)], hand=1),
  s("and the total drops.", 9.0, 9.9, [], count=(70.34, 32.63, '€'), box='t', cam=(1.25, 1250, 1), cy=1330, fl=1),
  s("Thirty-seven seventy-one off one item.", 9.9, 10.3, [('-37,71 €', 150)], sub=('90% off 1 item', 66, 'n_fire'), box='c'),
  s("One item, not the whole basket. Save it.", 10.3, 10.6, [('1 item only', 116), ('save it', 92)], sub=('90SALES', 76, 'n_pin'), box='t')]),
})
J.update({
'Z1': dict(rec=ES, seo='cupón hacoo 120 € diciembre 2026', y=1130, S=[
  s("Cupón de Hacoo de ciento veinte euros, en tres toques.", 4.05, 4.1, [('cupón hacoo', 124), ('120 €', 170)], sub=('(3 toques)', 62, 'check'), y0=1250),
  s("Uno: abre la casilla del cupón.", 4.1, 6.4, [('1', 170), ('abre la casilla', 96)], box='f', cy=1120),
  s("Dos: ciento veinte Hacoo, todo junto.", 6.5, 9.3, [('2', 170), ('120HACOO', 128)], box='f', tc=1, cy=1120),
  s("Tres: solicitar.", 9.4, 10.17, [('3', 170), ('solicitar', 104)], hand=1, cy=1120),
  s("Y el producto baja a cero. Solo queda el envío, tres con setenta.", 10.24, 11.9, [('-35,47 €', 150)], sub=('pagas 3,70 € de envío', 62, 'n_truck'), box='c', cam=(1.25, 1048, 1), yy=1330, fl=1),
  s("Va en productos seleccionados, hasta ciento veinte euros. Guárdalo.", 14.0, 15.1, [('guárdalo', 130), ('productos seleccionados', 62)], sub=('120HACOO', 76, 'n_pin'), box='k', yy=1290)]),
'Z2': dict(rec=ES, seo='código hacoo 120HACOO carrito', y=1130, S=[
  s("Mira mi carrito de Hacoo: el cupón de ciento veinte euros se lo come entero.", .2, 2.6, [('mi carrito', 120), ('de hacoo', 120)], sub=('(cupón de 120 €)', 64, 'n_bag'), y0=920),
  s("Con el envío, treinta y nueve con diecisiete.", 4.1, 5.5, [('39,17 €', 150)], box='t0', yy=1300),
  s("Escribo ciento veinte Hacoo en la casilla,", 6.5, 9.3, [('120HACOO', 128)], box='f', tc=1),
  s("le doy a solicitar,", 9.5, 10.17, [('solicitar', 112)], hand=1),
  s("y menos treinta y cinco con cuarenta y siete.", 10.24, 11.4, [('-35,47 €', 150)], box='c', cam=(1.25, 1048, 1), yy=1330, fl=1),
  s("Me quedo en tres con setenta, solo el envío.", 11.4, 11.9, [('3,70 €', 170)], sub=('solo el envío', 64, 'n_truck'), box='t', yy=1300),
  s("Si el total no baja, ese producto no entra en el cupón. Prueba con otro.", 14.0, 15.1, [('¿no baja?', 124), ('cambia de producto', 80)], box='k', yy=1290)]),
'Z3': dict(rec=ES, seo='cupón hacoo no funciona solución', y=1130, S=[
  s("¿El cupón de Hacoo no te funciona? Casi siempre es por esto.", 14.0, 14.3, [('¿cupón hacoo', 118), ('no funciona?', 118)], box='k', y0=1300),
  s("Solo vale en productos seleccionados, y no en los que ya tienen descuento.", 14.3, 15.1, [('productos', 104), ('seleccionados', 104)], sub=('sin otros descuentos', 62, 'n_eyes'), box='k', yy=1290),
  s("Mira, con estas zapatillas sí entra.", 15.1, .2, [('estas sí entran', 112)], rew=1),
  s("Ciento veinte Hacoo en la casilla,", 6.5, 9.3, [('120HACOO', 128)], box='f', tc=1),
  s("solicitar,", 9.5, 10.17, [('solicitar', 112)], hand=1),
  s("y el total pasa de treinta y nueve con diecisiete a tres con setenta.", 10.24, 11.9, [('3,70 €', 170)], sub=('antes 39,17 €', 62, 'n_moneyfly'), box='t', cam=(1.25, 1147, 1), yy=1330, fl=1),
  s("Si no baja, cambia de producto. Guárdalo.", 11.9, 12.0, [('si no baja', 112), ('cambia de producto', 80)], box='t', yy=1290)]),
'Z4': dict(rec=ES, seo='pedido hacoo cupón 120 € 3 líneas', y=1130, S=[
  s("Tu pedido de Hacoo tiene tres líneas que lo cambian todo.", 4.1, 4.15, [('pedido hacoo', 112), ('3 líneas', 150)], sub=('(cupón 120 €)', 62, 'n_eyes'), y0=1250),
  s("Una: el total, treinta y nueve con diecisiete.", 4.15, 4.2, [('1. el total', 104), ('39,17 €', 120)], spot='t0'),
  s("Dos: el envío, tres con setenta.", 4.2, 4.25, [('2. el envío', 104), ('3,70 €', 120)], spot='s'),
  s("Tres: la casilla del cupón, que está vacía.", 4.25, 6.4, [('3. el cupón', 104), ('vacío', 120)], spot='f'),
  s("Pongo ciento veinte Hacoo, todo junto,", 6.5, 9.3, [('120HACOO', 128)], box='f', tc=1),
  s("solicitar,", 9.5, 10.17, [('solicitar', 112)], hand=1),
  s("y la línea del cupón quita treinta y cinco con cuarenta y siete.", 10.24, 11.4, [('-35,47 €', 140)], spot='c', fl=1),
  s("Total, tres con setenta. Hasta ciento veinte euros, en productos seleccionados.", 11.4, 11.9, [('total 3,70 €', 120), ('productos seleccionados', 62)], spot='t')]),
'Z5': dict(rec=ES, seo='código descuento 120 € con y sin cupón', y=1130, S=[
  s("El mismo pedido, con cupón y sin cupón.", 4.1, 4.2, [('con cupón', 118), ('y sin cupón', 118)], sub=('(mismo pedido)', 64, 'n_eyes'), y0=1300),
  s("Sin cupón, treinta y nueve con diecisiete.", 4.2, 4.5, [('sin cupón', 90), ('39,17 €', 140)], box='t0', yy=1310),
  s("Con cupón, tres con setenta.", 11.4, 11.6, [('con cupón', 90), ('3,70 €', 140)], box='t', wipe=1, yy=1310),
  s("El cupón es ciento veinte Hacoo, y va aquí.", 6.5, 9.3, [('120HACOO', 128)], box='f', wipe=1, tc=1),
  s("Solicitar,", 9.5, 10.17, [('solicitar', 112)], hand=1),
  s("y fuera treinta y cinco con cuarenta y siete.", 10.24, 11.4, [('-35,47 €', 150)], box='c', cam=(1.25, 1048, 1), yy=1330, fl=1),
  s("Cubre hasta ciento veinte euros en productos seleccionados. Pásaselo a quien compre.", 14.0, 15.1, [('hasta 120 €', 118), ('pásaselo', 90)], sub=('120HACOO', 72, 'n_gift'), box='k', yy=1290)]),
'Z6': dict(rec=ES, seo='hacoo solo pagué el envío cupón 120', y=1130, S=[
  s("Solo pagué el envío en Hacoo.", 11.4, 11.9, [('solo pagué', 118), ('el envío', 140)], sub=('3,70 €', 80, 'n_truck'), box='t', y0=1300),
  s("Las zapatillas costaban treinta y cinco con cuarenta y siete.", 11.9, .3, [('35,47 €', 150)], rew=1),
  s("En el pago, ciento veinte Hacoo,", 6.5, 9.3, [('120HACOO', 128)], box='f', tc=1),
  s("solicitar,", 9.5, 10.17, [('solicitar', 112)], hand=1),
  s("y el cupón se las come enteras.", 10.24, 11.4, [('-35,47 €', 150)], box='c', cam=(1.25, 1048, 1), yy=1330, fl=1),
  s("Cubre hasta ciento veinte euros, en productos seleccionados.", 14.0, 15.0, [('hasta 120 €', 124), ('productos seleccionados', 62)], box='k', yy=1290),
  s("Guárdalo. Por eso", 15.0, 11.4, [('guárdalo', 130)], sub=('120HACOO', 76, 'n_pin'), rew=1)]),
'Z7': dict(rec=F2, seo='code promo hacoo SE25 -25%', y=1190, S=[
  s("Code promo Hacoo moins vingt-cinq pour cent, en trois gestes.", .4, .45, [('code promo', 112), ('hacoo -25 %', 112)], sub=('(3 gestes)', 62, 'check'), y0=1240),
  s("Un : ouvre la case du code.", .45, 1.0, [('1', 170), ('ouvre la case', 96)], box='f', cy=1100),
  s("Deux : S, E, vingt-cinq.", 1.0, 3.3, [('2', 170), ('SE25', 150)], box='f', cy=1100, tc=1),
  s("Trois : appliquer.", 4.8, 5.62, [('3', 170), ('appliquer', 104)], hand=1, cy=1100),
  s("Et le total passe de trente-six livres quinze à vingt-sept livres onze.", 5.7, 5.74, [('£27.11', 160)], sub=('au lieu de £36.15', 62, 'n_moneyfly'), box='t', cam=(1.25, 1250, 1), cy=1330, fl=1),
  s("Livraison offerte en plus, sur des produits spécifiques. Garde-le.", 6.5, 6.9, [('livraison offerte', 96), ('garde-le', 110)], sub=('SE25', 80, 'n_pin'), box='k', cy=1290)]),
'Z8': dict(rec=F2, seo='commande hacoo code promo SE25', y=1190, S=[
  s("Ta commande Hacoo : trois lignes à regarder.", .4, .42, [('commande hacoo', 104), ('3 lignes', 150)], y0=1240),
  s("Un : le total, trente-six livres quinze.", .42, .44, [('1. le total', 100), ('£36.15', 120)], spot='t0'),
  s("Deux : les frais de port, déjà à zéro.", .44, .46, [('2. livraison', 100), ('£0.00', 120)], spot='s'),
  s("Trois : la case du code, vide.", .46, 1.0, [('3. le code', 100), ('vide', 120)], spot='f'),
  s("J'écris S, E, vingt-cinq,", 1.0, 3.3, [('SE25', 160)], box='f', cy=1100, tc=1),
  s("appliquer,", 4.8, 5.62, [('appliquer', 112)], hand=1),
  s("et la ligne du coupon enlève neuf livres zéro quatre.", 5.7, 5.74, [('-£9.04', 150)], spot='c', fl=1),
  s("Total : vingt-sept livres onze. Sur des produits spécifiques.", 5.74, 5.8, [('£27.11', 150), ('produits spécifiques', 62)], spot='t')]),
'Z9': dict(rec=F2, seo='hacoo code promo -25% livraison offerte', y=1190, S=[
  s("Vingt-sept livres au lieu de trente-six sur Hacoo.", 5.7, 5.74, [('£27.11', 160)], sub=('au lieu de £36.15', 62, 'n_fire'), box='t', y0=1300),
  s("Regarde ce que j'ai fait.", 5.74, .3, [('regarde', 140)], rew=1),
  s("Dans la case, S, E, vingt-cinq,", 1.0, 3.3, [('SE25', 160)], box='f', cy=1100, tc=1),
  s("appliquer,", 4.8, 5.62, [('appliquer', 112)], hand=1),
  s("et moins vingt-cinq pour cent, livraison offerte.", 5.7, 5.74, [('-25 %', 170)], sub=('livraison offerte', 62, 'n_truck'), box='c', cam=(1.25, 1147, 1), cy=1320, fl=1),
  s("Sur des produits spécifiques.", 6.5, 6.9, [('produits spécifiques', 80)], box='k', cy=1290),
  s("Garde-le. Et voilà comment j'ai payé", 6.9, 5.7, [('garde-le', 130)], sub=('SE25', 80, 'n_pin'), rew=1)]),
'Z10': dict(rec=E2, seo='hacoo discount code 120HACOO 4 items', y=1300, S=[
  s("Hacoo discount code: four items, one twenty off.", .4, 2.3, [('hacoo code', 128), ('-120 €', 150)], sub=('(4 items)', 66, 'n_bag'), y0=1410),
  s("One: open the coupon box.", 4.3, 5.2, [('1', 170), ('coupon box', 110)], box='f', yy=1185),
  s("Two: one twenty Hacoo.", 5.3, 8.1, [('2', 170), ('120HACOO', 128)], box='f', yy=1185, tc=1),
  s("Three: apply.", 8.1, 8.43, [('3', 170), ('apply', 110)], hand=1),
  s("From one thirty-eight seventy-six down to eighteen seventy-six.", 8.5, 9.0, [('18,76 €', 170)], sub=('was 138,76 €', 62, 'n_moneyfly'), box='t', cam=(1.25, 1384, 1), yy=1350, fl=1),
  s("Max one twenty, on selected products. Save it.", 11.0, 12.0, [('max 120 €', 124), ('save it', 100)], sub=('120HACOO', 76, 'n_pin'), box='k', yy=1290)]),
})
J.update({
'ZA': dict(rec=ES, seo='cupón hacoo 120 € zapatillas', y=1130, S=[
  s("¿Cuánto pagué por estas zapatillas de Hacoo?", .2, 2.4, [('¿cuánto pagué?', 124)], sub=('(zapatillas hacoo)', 62, 'n_bag'), y0=920),
  s("Costaban treinta y cinco con cuarenta y siete, más el envío.", 4.1, 5.5, [('35,47 €', 150)], sub=('+ 3,70 € envío', 64, 'n_truck'), box='t0', yy=1300),
  s("Puse ciento veinte Hacoo en la casilla del cupón,", 6.5, 9.3, [('120HACOO', 128)], box='f', tc=1),
  s("solicitar,", 9.5, 10.17, [('solicitar', 112)], hand=1),
  s("y el producto, a cero.", 10.24, 11.4, [('-35,47 €', 150)], box='c', cam=(1.25, 1048, 1), yy=1330, fl=1),
  s("Pagué tres con setenta, solo el envío.", 11.4, 11.9, [('3,70 €', 170)], sub=('solo el envío', 64, 'n_truck'), box='t', yy=1300),
  s("Hasta ciento veinte euros, en productos seleccionados. Guárdalo.", 14.0, 15.1, [('hasta 120 €', 124), ('productos seleccionados', 62)], sub=('120HACOO', 76, 'n_pin'), box='k', yy=1290)]),
'ZB': dict(rec=E2, seo='hacoo order coupon code 120HACOO', y=1300, S=[
  s("Three lines on your Hacoo order. Watch them.", 4.9, 4.92, [('hacoo order', 112), ('3 lines', 150)], sub=('(120HACOO)', 62, 'n_eyes'), y0=1300),
  s("One: the total, one thirty-eight seventy-six.", 4.92, 4.94, [('1. total', 104), ('138,76 €', 120)], spot='t0'),
  s("Two: shipping, already free.", 4.94, 4.96, [('2. shipping', 104), ('0,00 €', 120)], spot='s'),
  s("Three: the coupon box, still empty.", 4.96, 5.2, [('3. coupon', 104), ('empty', 120)], spot='f'),
  s("I type one twenty Hacoo,", 5.3, 8.1, [('120HACOO', 128)], box='f', yy=1185, tc=1),
  s("apply,", 8.1, 8.43, [('apply', 124)], hand=1),
  s("and the coupon line takes a hundred and twenty off.", 8.5, 8.95, [('-120 €', 150)], spot='c', fl=1),
  s("Total: eighteen seventy-six. Selected products only.", 8.95, 9.0, [('18,76 €', 150), ('selected products', 62)], spot='t')]),
'ZC': dict(rec=E2, seo='hacoo discount code 120HACOO december 2026', y=1300, S=[
  s("Eighteen seventy-six for four things on Hacoo.", 8.95, 9.0, [('18,76 €', 170)], sub=('4 items', 66, 'n_bag'), box='t', y0=1300),
  s("Here's how.", 9.0, .4, [("here's how", 140)], rew=1),
  s("Before the code: one thirty-eight seventy-six.", 3.5, 4.2, [('before', 92), ('138,76 €', 150)], box='tt', yy=1390),
  s("Coupon box: one twenty Hacoo,", 5.3, 8.1, [('120HACOO', 128)], box='f', yy=1185, tc=1),
  s("apply,", 8.1, 8.43, [('apply', 124)], hand=1),
  s("and a hundred and twenty comes off.", 8.5, 8.95, [('-120 €', 170)], box='c', cam=(1.25, 1384, 1), yy=1350, fl=1),
  s("Max one twenty, on selected products.", 11.0, 12.0, [('max 120 €', 124), ('selected products', 72)], box='k', yy=1290),
  s("Save it. That's how I paid", 12.0, 8.95, [('save it', 130)], sub=('120HACOO', 76, 'n_pin'), rew=1)]),
})
J.update({
'W1': dict(rec=ES, seo='cupón hacoo no se aplica fallo', y=1130, S=[
  s("El fallo que hace todo el mundo con el cupón de Hacoo.", 9.3, 9.35, [('el fallo', 150), ('del cupón hacoo', 104)], sub=('(no lo hagas)', 62, 'n_eyes'), box='f', y0=1300),
  s("Mira.", 9.35, 6.5, [('mira', 150)], rew=1),
  s("Escriben ciento veinte Hacoo,", 6.5, 9.3, [('120HACOO', 128)], box='f', tc=1),
  s("y el total sigue en treinta y nueve con diecisiete.", 9.3, 9.35, [('sigue en', 96), ('39,17 €', 150)], box='t0', yy=1300),
  s("Falta un paso: tocar solicitar.", 9.4, 10.17, [('falta', 110), ('solicitar', 130)], hand=1),
  s("Ahora sí: menos treinta y cinco con cuarenta y siete.", 10.24, 11.4, [('-35,47 €', 150)], box='c', cam=(1.25, 1048, 1), yy=1330, fl=1),
  s("Y el total baja a tres con setenta, solo el envío.", 11.4, 11.9, [('3,70 €', 170)], sub=('solo el envío', 64, 'n_truck'), box='t', yy=1300),
  s("El código es ciento veinte Hacoo, en productos seleccionados. Guárdalo.", 14.0, 15.1, [('120HACOO', 140), ('productos seleccionados', 62)], sub=('guárdalo', 70, 'n_pin'), box='k', yy=1290)]),
'W2': dict(rec=ES, seo='condiciones cupón 120 € código descuento', y=1130, S=[
  s("La letra pequeña del cupón de ciento veinte euros.", 14.0, 14.1, [('letra pequeña', 110), ('cupón 120 €', 130)], sub=('(léela)', 62, 'n_eyes'), box='k', y0=1300),
  s("Pedido mínimo: un céntimo.", 14.1, 14.3, [('pedido mínimo', 100), ('0,01 €', 130)], box='k', yy=1300),
  s("Descuento máximo: ciento veinte euros.", 14.3, 14.5, [('máximo', 100), ('120 €', 150)], box='k', yy=1300),
  s("Y solo en productos seleccionados, sin otros descuentos.", 14.5, 15.1, [('productos', 104), ('seleccionados', 104)], box='k', yy=1300),
  s("Con estas zapatillas sí entra: ciento veinte Hacoo,", 6.5, 9.3, [('120HACOO', 128)], box='f', tc=1),
  s("solicitar,", 9.5, 10.17, [('solicitar', 112)], hand=1),
  s("y el producto se queda a cero. Pásaselo a quien compre.", 10.24, 11.4, [('-35,47 €', 150)], sub=('120HACOO', 72, 'n_gift'), box='c', cam=(1.25, 1048, 1), yy=1330, fl=1)]),
'W3': dict(rec=ES, seo='zapatillas hacoo a 0 € cupón', y=1130, S=[
  s("De treinta y cinco euros a cero en Hacoo.", 10.24, 11.4, [('de 35 €', 140), ('a 0 €', 170)], box='c', cam=(1.25, 1048, 1), y0=1300),
  s("Así.", 11.4, .2, [('así', 150)], rew=1),
  s("Estas zapatillas, treinta y cinco con cuarenta y siete.", .2, 2.4, [('35,47 €', 150)], cy=900),
  s("Cupón: ciento veinte Hacoo,", 6.5, 9.3, [('120HACOO', 128)], box='f', tc=1),
  s("solicitar,", 9.5, 10.17, [('solicitar', 112)], hand=1),
  s("y el producto, a cero. Solo pago el envío, tres con setenta.", 10.24, 11.9, [('producto 0 €', 130)], sub=('envío 3,70 €', 64, 'n_truck'), box='t', cam=(1.25, 1147, 1), yy=1330, fl=1),
  s("Productos seleccionados, hasta ciento veinte. Guárdalo.", 14.0, 15.1, [('guárdalo', 130), ('productos seleccionados', 62)], sub=('120HACOO', 76, 'n_pin'), box='k', yy=1290)]),
'W4': dict(rec=ES, seo='dónde se pone el código hacoo', y=1130, S=[
  s("¿Dónde se pone el código de Hacoo? Aquí va.", .2, 2.6, [('¿dónde va', 118), ('el código?', 130)], sub=('(hacoo)', 62, 'n_eyes'), y0=920),
  s("Bajas hasta la casilla del cupón, encima del total.", 3.0, 4.2, [('1. la casilla', 120)], sub=('encima del total', 62, 'n_eyes'), box='f', cy=1120),
  s("Escribes ciento veinte Hacoo,", 6.5, 9.3, [('2. 120HACOO', 120)], box='f', tc=1, cy=1120),
  s("y le das a solicitar.", 9.5, 10.17, [('3. solicitar', 120)], hand=1, cy=1120),
  s("El descuento sale justo debajo: menos treinta y cinco con cuarenta y siete.", 10.24, 11.4, [('-35,47 €', 150)], box='c', cam=(1.25, 1048, 1), yy=1330, fl=1),
  s("Va en productos seleccionados, hasta ciento veinte euros. Guárdalo.", 14.0, 15.1, [('hasta 120 €', 124), ('productos seleccionados', 62)], sub=('120HACOO', 76, 'n_pin'), box='k', yy=1290)]),
'W5': dict(rec=F2, seo='code promo hacco · coupon haccco · code reduc hacco 2026', y=1190, S=[
  s("Code promo Hacoo, code réduc deux mille vingt-six : où le mettre ? Ici.", .4, .45, [('code promo', 118), ('hacco 2026', 124)], sub=('(code réduc ici)', 62, 'n_eyes'), y0=1240),
  s("Sur la page de paiement, la case juste au-dessus du total.", .45, 1.0, [('la case', 130)], sub=('au-dessus du total', 62, 'n_eyes'), box='f', cy=1100),
  s("Tu tapes S, E, vingt-cinq,", 1.0, 3.3, [('SE25', 160)], box='f', cy=1100, tc=1),
  s("tu appuies sur appliquer,", 4.8, 5.62, [('appliquer', 112)], hand=1),
  s("et la réduction s'affiche juste en dessous : moins neuf livres zéro quatre.", 5.7, 5.74, [('-£9.04', 150)], box='c', cam=(1.25, 1147, 1), cy=1320, fl=1),
  s("Total : vingt-sept livres onze, livraison offerte. Garde-le.", 5.74, 5.76, [('£27.11', 150), ('livraison offerte', 62)], sub=('SE25', 76, 'n_pin'), box='t', cy=1320)]),
'W6': dict(rec=E2, seo='hacoo coupon code not working fix', y=1300, S=[
  s("The Hacoo coupon mistake everyone makes.", 8.1, 8.12, [('the mistake', 140), ('hacoo coupon', 110)], sub=('(avoid it)', 62, 'n_eyes'), box='f', y0=1300),
  s("Watch.", 8.12, 5.3, [('watch', 150)], rew=1),
  s("They type one twenty Hacoo, right in the coupon box,", 5.3, 8.1, [('120HACOO', 128)], box='f', yy=1185, tc=1),
  s("and the total is still one thirty-eight seventy-six.", 8.1, 8.12, [('still', 100), ('138,76 €', 150)], box='t0', yy=1390),
  s("You have to tap apply.", 8.12, 8.43, [('tap apply', 130)], hand=1),
  s("Now a hundred and twenty comes off.", 8.5, 8.95, [('-120 €', 170)], box='c', cam=(1.25, 1384, 1), yy=1350, fl=1),
  s("Eighteen seventy-six total. Selected products only. Save it.", 8.95, 9.0, [('18,76 €', 150), ('save it', 90)], sub=('120HACOO', 72, 'n_pin'), box='t', yy=1330)]),
})
J.update({'W7': dict(rec=ES, seo='código descuento hacco diciembre 2026 · cupón haccco', y=1090, S=[
  s("Cupón de Hacoo, diciembre dos mil veintiséis. Lo pruebo en este pedido.", 4.1, 5.5, [('cupón hacco', 128), ('diciembre 2026', 104)], sub=('(lo pruebo aquí)', 62, 'n_eyes'), box='t0', y0=1090),
  s("Total: treinta y nueve con diecisiete.", 5.5, 5.52, [('39,17 €', 160)], box='t0', yy=1090),
  s("Escribo ciento veinte Hacoo,", 6.5, 9.3, [('120HACOO', 128)], box='f', tc=1),
  s("le doy a solicitar,", 9.5, 10.17, [('solicitar', 120)], hand=1),
  s("y salta el descuento: menos treinta y cinco con cuarenta y siete.", 10.24, 11.4, [('-35,47 €', 150)], box='c', cam=(1.25, 1048, 1), yy=1090, fl=1),
  s("Pago tres con setenta, solo el envío. Productos seleccionados. Guárdalo y vuelve a verlo.", 11.4, 11.9, [('3,70 €', 170), ('guárdalo', 80)], sub=('120HACOO', 72, 'n_pin'), box='t', yy=1090)]),
})
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jobs_lg.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jobs_14.py')).read())
j = J[ID]; REC = j['rec']; B = BX[REC[0]]; SG = j['S']; RC = Rec(*REC); T = []; V = []; t0 = .06
for q in SG:
    p = tts(q['p'], VS); dv = adur(p); span = abs(q['b'] - q['a']); d = max(dv + .06, 0 if q.get('rew') else span / 1.5); V.append((t0, p)); T.append((t0 if T else 0, d + (0 if T else .06))); t0 += d
DUR = t0 + .5; T[-1] = (T[-1][0], T[-1][1] + .5); print(ID, round(DUR, 2), [(round(a, 1), round(d, 2)) for a, d in T])
CAP = [None if not q['cap'] and not q.get('hk') else vstack([txt(c[0], c[1], WHT, WHT, em=c[2] if len(c) > 2 else None) for c in (q['cap'] or q['hk'])], -18) for q in SG]; SUB = [txt(q['sub'][0], q['sub'][1], WHT, WHT, em=q['sub'][2]) if q.get('sub') else None for q in SG]; SEO = txt(j['seo'], 34, w=700)
DY0 = {'le18.mp4': 7, 'h180.mp4': -9, 'se25.mp4': -9, 'en90.mp4': -8, 'es120.mp4': 0, 'en120b.mp4': 0, 'en120.mp4': 0}.get(REC[0], -13)
def cam_of(i): c = SG[i].get('cam'); return c if c else (1.0, None, .5)
def camera(i, u, t):
    (z1, y1, a1), (z0, y0, a0) = cam_of(i), cam_of(i - 1) if i else (cam_of(0) if ID[0] == 'P' else (1.0, None, .5)); m = ease(u / .45) if (z1, y1, a1) != (z0, y0, a0) else 1
    c = lambda y: 760 if y is None else y * S - 200
    z = z0 + (z1 - z0) * m; return z * (1 + .022 * t / DUR), c(y0) + (c(y1) - c(y0)) * m, a0 + (a1 - a0) * m
def rec_t(i, u):
    q = SG[i]; a, b = q['a'], q['b']; d = T[i][1]
    if q.get('rew'): return a + (b - a) * ease(u / (d * .94))
    if q.get('hand'): return min(b, max(a, b - (d * .9 - u))) if d > (b - a) else min(b, a + u * (b - a) / d)
    return min(b, a + u * max(.95, min(1.5, (b - a) / (d * .93))))
TW = {}
def twoscene(q, u, t):
    a, b, act, la, lb = q['two']
    if (a, b) not in TW:
        h = []
        for r0, k in ((a, 't0'), (b, 't')):
            y = B[k][1] - 275; h.append(cv2.warpAffine(RC.get(r0), np.float32([[S, 0, 0], [0, S, -y * S]]), (W, 960), flags=cv2.INTER_AREA))
        TW[(a, b)] = h
    fr = np.empty((H, W, 3), np.uint8); k = ease(u / .25)
    for n in (0, 1):
        g = TW[(a, b)][n]; fr[n * 960:(n + 1) * 960] = cv2.convertScaleAbs(g, alpha=1 - .55 * k) if act == 2 - n else g
    z = 1 + .02 * t / DUR; fr = cv2.warpAffine(fr, np.float32([[z, 0, 540 * (1 - z)], [0, z, 960 * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR)
    cv2.rectangle(fr, (0, 953), (W, 967), (255, 255, 255), -1)
    if act:
        y = 960 * (act - 1) + 275 * S; hh = (B['t'][3] - B['t'][1]) * S; f = lambda v: 960 * (1 - z) + z * v; box(fr, (12, f(y)), (W - 12, f(y + hh)), u / .3)
        for n, l in enumerate((la, lb)):
            if n < act: put(fr, LAB[l], 540, 960 * n + 520, 1, 1 if n < act - 1 else min(1, u / .07 + .3))
    return fr
LAB = {l: txt(l, 128, WHT, WHT) for q in SG if q.get('two') for l in q['two'][3:] if l}
def scene(i, u, t):
    q = SG[i]
    if q.get('two'): return twoscene(q, u, t)
    r = rec_t(i, u); z, cy, ax = camera(i, u, t); g0 = RC.get(r); fy = 760 + (0 if cam_of(i)[1] is None else 0)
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
def frame0(t):
    i = max(k for k in range(len(T)) if t >= T[k][0] or k == 0); u = t - T[i][0]; q = SG[i]
    fr = scene(i, u, t)
    if q.get('wipe') and u < .2:
        old = scene(i - 1, T[i - 1][1], t); x = int(W * ease(u / .2)); fr[:, x:] = old[:, x:]; cv2.line(fr, (x, 0), (x, H), (255, 255, 255), 10)
    y = q.get('y0') or q.get('cy') or q.get('yy') or j['y']; c, sb = CAP[i], SUB[i]
    if q.get('two') and c: y = 960
    if q.get('count'):
        a, b, cu = q['count']; v = a + (b - a) * ease((u - .15) / (T[i][1] * .6)); s_ = f'{v:.2f}'; c = txt('£' + s_ if cu == '£' else s_.replace('.', ',') + ' €', 170, WHT, WHT)
    if q.get('tc'): c = typed(i, u)
    if q.get('fl') and u < .45: fr = cv2.addWeighted(fr, 1 - .34 * (1 - u / .45), np.full_like(fr, (110, 200, 60)), .34 * (1 - u / .45), 0)
    if c is None: return fr
    if q.get('top'): y = q['top'] + (c.height + (sb.height - 10 if sb else 0)) / 2
    al = 1 if i == 0 else min(1, u / .07 + .3); tot = c.height + (sb.height - 10 if sb else 0)
    put(fr, c, 540, y - tot / 2 + c.height / 2, 1, al)
    if sb: put(fr, sb, 540, y + tot / 2 - sb.height / 2, pop((u - .15) / .2) if u > .15 else .01, 1 if u > .15 else 0)
    if not j.get('bar') and not q.get('two') and (REC is not ES or RC.n / RC.fps > 3.6): put(fr, SEO, 540, 158, 1, .85)
    return fr

BARL = {'es': 'Buscar', 'fr': 'Rechercher', 'en': 'Search'}[('fr' if REC[0].startswith('fr') else 'en' if REC[0].startswith('en') else 'es')]
BT = F(46, 800); _b = {}
def lens(d, x, y, r, col): d.ellipse((x - r, y - r, x + r, y + r), outline=col, width=6); d.line((x + r * .7, y + r * .7, x + r * 1.55, y + r * 1.55), fill=col, width=7)
def barim(s, cur):
    if (s, cur) not in _b:
        o = Image.new('RGBA', (980, 118), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.rounded_rectangle((2, 2, 977, 115), 30, fill=(255, 255, 255, 255), outline=(205, 207, 212, 255), width=3); lens(d, 58, 54, 19, (70, 72, 80)); d.text((108, 28), s, font=BT, fill=(18, 18, 22)); w = BT.getlength(s)
        if cur: d.rounded_rectangle((112 + w, 30, 117 + w, 88), 2, fill=(254, 44, 85))
        lw = F(44, 700).getlength(BARL)
        if 108 + w + 40 < 950 - lw: d.text((950 - lw, 30), BARL, font=F(44, 700), fill=(254, 44, 85))
        _b[(s, cur)] = o
    return _b[(s, cur)]
def bar(i, t):
    k, s = max((q for q in j['bar'] if q[0] <= i), key=lambda q: q[0]); u = t - T[k][0]; n = min(len(s), int(u / (.05 if k == 0 else .032)) + (3 if k == 0 else 0)); return s[:n], (int(t * 2.4) % 2 == 0 or n < len(s))
_tc = {}
def typed(i, u):
    q = SG[i]; L = q['cap']; code = L[-1][0]; r = rec_t(i, u); n = len(code) if u > T[i][1] * .82 else max(0, min(len(code), int(np.ceil(len(code) * (r - q['a'] - .25) / (q['b'] - q['a'] - .45)))))
    if (i, n) not in _tc:
        f = F(L[-1][1], 800); w = f.getlength(code); o = Image.new('RGBA', (int(w) + 60, int(L[-1][1] * 1.3) + 30), (0, 0, 0, 0)); ImageDraw.Draw(o).text((30, 12), code[:n], font=f, fill='white', stroke_width=max(4, L[-1][1] // 10), stroke_fill='black')
        _tc[(i, n)] = vstack([txt(c[0], c[1], WHT, WHT) for c in L[:-1]] + [o], -18) if len(L) > 1 else o
    return _tc[(i, n)]
def frame(t):
    fr = frame0(t); i = max(k for k in range(len(T)) if t >= T[k][0] or k == 0)
    if j.get('bar'): s_, cur = bar(i, t); put(fr, barim(s_, cur), 540, 228)
    return fr
if len(sys.argv) > 3:
    ims = [cv2.resize(frame(a + d * .8), (270, 480), interpolation=cv2.INTER_AREA) for a, d in T]; ims = [cv2.resize(frame(0), (270, 480), interpolation=cv2.INTER_AREA)] + ims[:]; ims += [ims[0] * 0] * (11 - len(ims)); cv2.imwrite(f'/tmp/s_{ID}.jpg', cv2.hconcat(ims[:11])); sys.exit()
wav = f'/tmp/{ID}.wav'; cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-t', str(DUR), '-i', 'anullsrc=r=48000:cl=stereo']
for _, p in V: cmd += ['-i', p]
fl = ';'.join(f'[{k + 1}:a]adelay={int(a * 1000)}:all=1[d{k}]' for k, (a, _) in enumerate(V)) + ';[0:a]' + ''.join(f'[d{k}]' for k in range(len(V))) + f'amix=inputs={len(V) + 1}:normalize=0:duration=first[o]'
subprocess.run(cmd + ['-filter_complex', fl, '-map', '[o]', wav], check=True)
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav, '-vf', 'unsharp=5:5:0.35:3:3:0,scale=out_color_matrix=bt709', '-c:v', 'libx264', '-preset', 'medium', '-profile:v', 'high', '-b:v', '12M', '-maxrate', '15M', '-bufsize', '24M', '-g', '60', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-ar', '44100', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for n in range(int(DUR * FPS)): p.stdin.write(frame(n / FPS).tobytes())
p.stdin.close(); p.wait(); print('ok', OUT)
