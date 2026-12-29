# Trabajos con las grabaciones nuevas LIL20 / GIL18 (27 dic). Se carga desde formatos9.py
LL = ('lil20.mp4', [(0, 2.75, (150, 195, 900, 262)), (2.751, 7.0, (0, 150, 1180, 1000))])
GG = ('gil18.mp4', [(0, 2.85, (150, 195, 900, 262)), (2.851, 7.0, (0, 150, 1180, 1000))])
BX['lil20.mp4'] = dict(f=(20, 860, 1160, 980), b=(972, 912), t0=(15, 1345, 1165, 1425), t=(15, 1335, 1165, 1415), c=(15, 1245, 1165, 1312), s=(15, 1160, 1165, 1215), k=(35, 945, 1140, 1300), tt=(560, 2320, 1175, 2420))
BX['gil18.mp4'] = dict(f=(20, 860, 1160, 980), b=(972, 800), t0=(15, 1235, 1165, 1315), t=(15, 1225, 1165, 1305), c=(15, 1135, 1165, 1197), s=(15, 1040, 1165, 1105), k=(35, 925, 1140, 1250), tt=(560, 2320, 1175, 2420))
TM = {'L': dict(rec=LL, code='LIL20', cart=2.6, typ=(7.9, 9.6), hand=(10.4, 11.2), c=(11.27, 11.45), t=(13.6, 14.2), k=(15.7, 16.95), cam_c=1280, cam_t=1375, yk=1270, yt=840),
      'G': dict(rec=GG, code='GIL18', cart=2.3, typ=(7.0, 10.0), hand=(11.0, 11.9), c=(12.0, 12.3), t=(13.6, 13.85), k=(15.5, 17.3), cam_c=1166, cam_t=1265, yk=1100, yt=740)}
def mk(r, seo, V, C):
    m = TM[r]; S = [
      s(V[0], .2, 1.4, C[0], sub=C[1], cy=900),
      s(V[1], 1.4, m['cart'], C[2], cy=900),
      s(V[2], m['typ'][0], m['typ'][1], [(m['code'], 140)], box='f', tc=1, cy=1000),
      s(V[3], m['hand'][0], m['hand'][1], C[3], hand=1, cy=1000),
      s(V[4], m['c'][0], m['c'][1], C[4], sub=C[5], box='c', cam=(1.2, m['cam_c'], 1), cy=960, fl=1),
      s(V[5], m['t'][0], m['t'][1], C[6], sub=C[7], box='t', cy=m['yt']),
      s(V[6], m['k'][0], m['k'][1], C[8], sub=C[9], box='k', cy=m['yk'])]
    return dict(rec=m['rec'], seo=seo, y=960, S=S)
J.update({
'L1': mk('L', 'cupón hacoo diciembre 2026 · código descuento hacco', [
  "Cupón Hacoo, diciembre dos mil veintiséis. Funciona.", "Cuatro pares de zapatillas: ciento cuarenta y ocho con cero tres.", "Escribo LIL veinte,", "y le doy a aplicar.",
  "Menos veintinueve con sesenta y uno: un veinte por ciento.", "Total: ciento dieciocho con cuarenta y dos, con envío gratis.", "Hasta treinta euros en productos seleccionados. Guarda este cupón de Hacoo."],
  [[('cupón hacoo', 130), ('diciembre 2026', 100)], ('(funciona)', 64, 'check'), [('4 pares', 100), ('148,03 €', 150)], [('aplicar', 120)], [('-29,61 €', 150)], ('-20 %', 70, 'n_gift'),
   [('118,42 €', 160)], ('envío gratis', 64, 'n_truck'), [('hasta 30 €', 120), ('productos seleccionados', 60)], ('guárdalo', 70, 'n_pin')]),
'G1': mk('G', 'código descuento hacoo 2027 · cupón hacco', [
  "Código descuento Hacoo dos mil veintisiete. Activo.", "Cuatro pares: ciento ochenta y dos con sesenta y siete.", "Pongo el código ge, i, ele, dieciocho en la casilla del cupón,", "aplicar,",
  "y bajan treinta y dos con ochenta y ocho: un dieciocho por ciento.", "Pago ciento cuarenta y nueve con setenta y nueve, envío gratis.", "Hasta cuarenta euros, productos seleccionados. Guarda el código descuento Hacoo."],
  [[('código descuento', 104), ('hacoo 2027', 130)], ('(activo)', 64, 'check'), [('4 pares', 100), ('182,67 €', 150)], [('aplicar', 120)], [('-32,88 €', 150)], ('-18 %', 70, 'n_gift'),
   [('149,79 €', 160)], ('envío gratis', 64, 'n_truck'), [('hasta 40 €', 120), ('productos seleccionados', 60)], ('guárdalo', 70, 'n_pin')]),
'L2': mk('L', 'code promo hacco · coupon haccco · code reduc hacco 2026', [
  "Code promo Hacoo. Ça marche.", "Quatre paires de baskets : cent quarante-huit euros zéro trois.", "Je tape LIL vingt,", "j'appuie sur appliquer,",
  "moins vingt-neuf euros soixante et un : vingt pour cent.", "Total : cent dix-huit euros quarante-deux, livraison gratuite.", "Jusqu'à trente euros sur les produits sélectionnés. Enregistre ce code promo Hacoo."],
  [[('code promo', 130), ('hacco', 150)], ('(ça marche)', 64, 'check'), [('4 paires', 100), ('148,03 €', 150)], [('appliquer', 120)], [('-29,61 €', 150)], ('-20 %', 70, 'n_gift'),
   [('118,42 €', 160)], ('livraison gratuite', 60, 'n_truck'), [("jusqu'à 30 €", 116), ('produits sélectionnés', 60)], ('enregistre-le', 66, 'n_pin')]),
'G2': mk('G', 'code reduc hacco 2026 · coupon haccco · code promo hacco', [
  "Code réduc Hacoo deux mille vingt-six. Vérifié.", "Quatre paires : cent quatre-vingt-deux euros soixante-sept.", "Je mets le code GIL dix-huit dans la case coupon,", "appliquer,",
  "et moins trente-deux euros quatre-vingt-huit : dix-huit pour cent.", "Je paie cent quarante-neuf euros soixante-dix-neuf, livraison gratuite.", "Jusqu'à quarante euros, produits sélectionnés. Garde ce code réduc Hacoo."],
  [[('code réduc', 130), ('hacco 2026', 120)], ('(vérifié)', 64, 'check'), [('4 paires', 100), ('182,67 €', 150)], [('appliquer', 120)], [('-32,88 €', 150)], ('-18 %', 70, 'n_gift'),
   [('149,79 €', 160)], ('livraison gratuite', 60, 'n_truck'), [("jusqu'à 40 €", 116), ('produits sélectionnés', 60)], ('garde-le', 70, 'n_pin')]),
'L3': mk('L', 'hacoo coupon code · hacco discount code 2027', [
  "Hacoo coupon code. It works.", "Four pairs of sneakers: one hundred forty-eight euros.", "I type LIL twenty,", "tap apply,",
  "and twenty-nine sixty-one comes off: twenty percent.", "Total: one hundred eighteen forty-two, free shipping.", "Up to thirty euros on selected products. Save this Hacoo coupon code."],
  [[('hacoo coupon', 120), ('code', 160)], ('(works)', 64, 'check'), [('4 pairs', 100), ('148,03 €', 150)], [('apply', 130)], [('-29,61 €', 150)], ('-20%', 70, 'n_gift'),
   [('118,42 €', 160)], ('free shipping', 64, 'n_truck'), [('up to 30 €', 120), ('selected products', 64)], ('save it', 70, 'n_pin')]),
'G3': mk('G', 'codice sconto hacoo · coupon hacco gennaio 2027', [
  "Codice sconto Hacoo. Funziona.", "Quattro paia di scarpe: centottantadue euro e sessantasette.", "Scrivo il codice GIL diciotto nella casella del coupon,", "applica,",
  "e tolgo trentadue euro e ottantotto: il diciotto per cento.", "Pago centoquarantanove euro e settantanove, spedizione gratuita.", "Fino a quaranta euro sui prodotti selezionati. Salva questo codice sconto Hacoo."],
  [[('codice sconto', 116), ('hacoo', 160)], ('(funziona)', 64, 'check'), [('4 paia', 100), ('182,67 €', 150)], [('applica', 120)], [('-32,88 €', 150)], ('-18%', 70, 'n_gift'),
   [('149,79 €', 160)], ('spedizione gratuita', 60, 'n_truck'), [('fino a 40 €', 120), ('prodotti selezionati', 60)], ('salvalo', 70, 'n_pin')]),
})
J['L4'] = mk('L', 'código promocional hacoo · cupón hacco activo', [
  "Código promocional Hacoo. Activo.", "Mi carrito: ciento cuarenta y ocho con cero tres.", "Pongo LIL veinte en la casilla del cupón,", "aplicar,",
  "y me quitan veintinueve con sesenta y uno.", "Pago ciento dieciocho con cuarenta y dos, sin gastos de envío.", "Veinte por ciento, hasta treinta euros en productos seleccionados. Código promocional Hacoo."],
  [[('código', 130), ('promocional', 120), ('hacoo', 150)], ('(activo)', 64, 'check'), [('mi carrito', 100), ('148,03 €', 150)], [('aplicar', 120)], [('-29,61 €', 150)], ('-20 %', 70, 'n_gift'),
   [('118,42 €', 160)], ('envío 0,00 €', 64, 'n_truck'), [('-20 %', 130), ('hasta 30 €', 80)], ('productos seleccionados', 54, 'n_pin')])
