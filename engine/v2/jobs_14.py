# 29 dic: vídeos del 14 % real con las grabaciones originales (a14, b14, d14). Sin carrito (fotos de producto) y miniaturas tapadas.
_k = dict(k=(35, 935, 1140, 1278), f=(20, 860, 1160, 980))
BX['a14.mp4'] = dict(_k, b=(972, 912), t0=(15, 1345, 1165, 1425), t=(15, 1335, 1165, 1415), c=(15, 1245, 1165, 1312))
BX['b14.mp4'] = dict(_k, b=(972, 800), t0=(15, 1345, 1165, 1425), t=(15, 1225, 1165, 1305), c=(15, 1132, 1165, 1200))
BX['d14.mp4'] = dict(_k, b=(972, 912), t0=(15, 1345, 1165, 1425), t=(15, 1612, 1165, 1697), c=(15, 1520, 1165, 1588))
R14 = {'A': dict(rec=('a14.mp4', [(9.9, 14.55, (20, 1745, 1160, 2012))]), code='LIL20', t0=(7.15, 7.25), typ=(7.3, 9.7), hand=(10.4, 11.25), c=(13.2, 13.8), t=(13.8, 14.5), k=(16.82, 16.98), yc=1300, yt0=1330),
       'B': dict(rec=('b14.mp4', [(10.95, 14.02, (20, 1635, 1160, 1905))]), code='GIL18', t0=(6.6, 6.7), typ=(7.3, 10.1), hand=(11.0, 11.95), c=(13.9, 13.96), t=(13.96, 14.02), k=(17.29, 17.33), yc=1190, yt0=1330),
       'D': dict(rec=('d14.mp4', [(8.45, 9.94, (20, 1755, 1160, 2022)), (9.941, 12.78, (20, 2020, 1160, 2234))]), code='GIL18', t0=(5.6, 5.7), typ=(5.8, 8.2), hand=(9.0, 9.9), c=(11.85, 12.3), t=(12.3, 12.75), k=(13.36, 13.43), yc=1575, yt0=1330)}
def m14(r, seo, scenes):
    m = R14[r]; S = []
    for sc in scenes:
        kind, voz, cap = sc[:3]; sub = sc[3] if len(sc) > 3 else None; a, b = m[kind]; o = dict(cy=1130)
        if kind == 'typ': cap = [(m['code'], 150)]; o.update(box='f', tc=1, cam=(1.0, 920, .5), cy=985)
        elif kind == 'hand': o.update(hand=1, cam=(1.0, 920, .5), cy=985)
        elif kind == 'k': o.update(box='k', cam=(1.0, 1106, .5), cy=1150)
        elif kind == 't0': o.update(box='t0', cam=(1.0, m['yt0'], .5))
        else: o.update(box=kind, cam=(1.0, m['yc'], .5))
        if sub: o['sub'] = sub
        S.append(s(voz, a, b, cap, **o))
    return dict(rec=m['rec'], seo=seo, y=1130, S=S)
J.update({
'P1': m14('A', 'código descuento hacoo 2027 · cupón hacco', [
  ('t', "¿Cuánto descuenta de verdad un código de Hacoo?", [('código hacoo', 128), ('¿cuánto descuenta?', 98)], ('(comprobado)', 64, 'check')),
  ('t0', "Mi pedido sale a ciento cuarenta y ocho con cero tres.", [('148,03 €', 160)], ('sin código', 64, None)),
  ('typ', "Escribo el código en la casilla del cupón,", None),
  ('hand', "le doy a aplicar,", [('aplicar', 130)]),
  ('c', "y se restan catorce euros.", [('-14,00 €', 165)]),
  ('k', "¿Por qué catorce? Es un catorce por ciento, con un tope de catorce euros.", [('14 %', 170), ('máximo 14 €', 100)]),
  ('k', "Es para el primer pedido, y en productos seleccionados.", [('primer pedido', 116), ('productos seleccionados', 64)]),
  ('t', "Total, ciento treinta y cuatro con cero tres, y el envío a cero. Guárdalo, y ya sabes.", [('134,03 €', 160)], ('envío 0,00 €', 64, 'n_truck'))]),
'P2': m14('B', 'cupón hacoo solo me quita 14 € · código hacco', [
  ('c', "¿Por qué el cupón de Hacoo solo me quita catorce euros?", [('cupón hacoo', 128), ('¿solo me quita', 92), ('14 €?', 140)], ('(explicado)', 64, 'check')),
  ('k', "Porque es un catorce por ciento, y el máximo son catorce euros.", [('14 %', 170), ('máximo 14 €', 100)]),
  ('k', "En un pedido de cincuenta, te quita siete.", [('pedido de 50 €', 96), ('-7 €', 165)]),
  ('k', "En uno de cien, los catorce enteros.", [('pedido de 100 €', 96), ('-14 €', 165)]),
  ('typ', "Se pone aquí, en la casilla del cupón,", None),
  ('hand', "aplicar,", [('aplicar', 130)]),
  ('t', "y el mío baja de ciento ochenta y dos a ciento sesenta y ocho.", [('182,67 €', 104), ('168,67 €', 160)], ('envío 0,00 €', 64, 'n_truck')),
  ('c', "Pásaselo a quien siempre pregunta.", [('pásaselo a quien', 92), ('siempre pregunta', 92)], ('primer pedido', 60, 'n_pin'))]),
'P3': m14('D', 'code promo hacco · coupon haccco · code reduc hacco 2027', [
  ('t', "Code promo Hacoo : les trois règles à connaître.", [('code promo hacco', 100), ('les 3 règles', 130)], ('(vérifié)', 64, 'check')),
  ('k', "Un : c'est quatorze pour cent, avec un maximum de quatorze euros.", [('1. -14 %', 150), ('maximum 14 €', 92)]),
  ('k', "Deux : c'est pour la première commande, sur les produits sélectionnés.", [('2. première', 118), ('commande', 118)], ('produits sélectionnés', 58, None)),
  ('t0', "Trois : tu le mets avant de payer.", [('3. avant', 130), ('de payer', 130)]),
  ('typ', "Tu tapes le code dans la case coupon,", None),
  ('hand', "tu appuies sur appliquer,", [('appliquer', 130)]),
  ('c', "et voilà, moins quatorze euros.", [('-14,00 €', 165)]),
  ('t', "Total : cent quatre-vingt-dix-sept euros cinquante et un, livraison à zéro. Enregistre-la avant ta commande.", [('197,51 €', 160)], ('livraison 0,00 €', 60, 'n_truck'))]),
'P4': m14('A', 'code reduc hacco 2027 · code promo hacco', [
  ('c', "Un code réduc Hacoo, ça enlève combien en vrai ?", [('code reduc hacco', 100), ('combien en vrai ?', 98)], ('(testé)', 64, 'check')),
  ('t0', "Ma commande est à cent quarante-huit euros zéro trois.", [('148,03 €', 160)], ('sans code', 64, None)),
  ('typ', "Je mets le code dans la case coupon,", None),
  ('hand', "j'applique,", [('appliquer', 130)]),
  ('t', "et je passe à cent trente-quatre euros zéro trois.", [('134,03 €', 165)]),
  ('k', "Quatorze pour cent, mais jamais plus de quatorze euros.", [('-14 %', 165), ('maximum 14 €', 92)]),
  ('k', "Pour une première commande de cent euros, tu as donc la remise complète.", [('commande de', 92), ('100 €', 150)], ('= remise complète', 60, 'n_gift')),
  ('c', "Envoie ça à quelqu'un qui se demande encore.", [("envoie-la à", 104), ("quelqu'un", 104)], ('-14 €', 80, 'n_pin'))]),
'P5': m14('B', 'hacoo discount code 2027 · hacoo coupon code', [
  ('t', "How much does a Hacoo discount code really take off?", [('hacoo code', 140), ('how much off?', 110)], ('(tested)', 64, 'check')),
  ('t0', "My order is one hundred eighty-two sixty-seven.", [('182,67 €', 160)], ('no code', 64, None)),
  ('typ', "I type the code in the coupon box,", None),
  ('hand', "tap apply,", [('tap apply', 130)]),
  ('c', "and fourteen euros come off.", [('-14,00 €', 165)]),
  ('k', "It's fourteen percent, capped at fourteen euros.", [('14% off', 150), ('max 14 €', 104)]),
  ('k', "First order, and selected products only.", [('first order', 124), ('selected products', 72)]),
  ('t', "I pay one sixty-eight sixty-seven, with free shipping. Save this, so you know.", [('168,67 €', 160)], ('free shipping', 64, 'n_truck'))]),
'P6': m14('D', 'cupón hacoo cuánto pedir para aprovecharlo', [
  ('c', "¿Cuánto hay que pedir en Hacoo para aprovechar el cupón?", [('cupón hacoo', 128), ('¿cuánto pedir', 98), ('para aprovecharlo?', 84)], ('(tutorial)', 64, 'check')),
  ('k', "El cupón quita un catorce por ciento, con un tope de catorce euros.", [('14 %', 170), ('tope 14 €', 104)]),
  ('t0', "Este pedido es de doscientos once con cincuenta y uno.", [('211,51 €', 160)]),
  ('typ', "Pongo el código,", None),
  ('hand', "aplicar,", [('aplicar', 130)]),
  ('c', "y me quita catorce euros. Ni uno más.", [('-14,00 €', 165)]),
  ('t', "Con un pedido de cien, el descuento sería el mismo.", [('con 100 €', 124), ('descuentas igual', 90)], ('-14 €', 84, 'n_gift')),
  ('k', "Así que en tu primer pedido, apunta a cien euros. Guárdalo antes de llenar el carrito.", [('tu primer pedido', 96), ('unos 100 €', 130)], ('guárdalo', 68, 'n_pin'))]),
})
if os.environ.get('MUDO'):   # sin voz: silencio con duración de lectura, para poner canción en TikTok
    def tts(p, vs=1.0):
        d = max(1.3, min(3.2, len(p) / 17)); f = f'/tmp/mudo_{d:.2f}.wav'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-t', f'{d:.2f}', '-i', 'anullsrc=r=48000:cl=mono', f], check=True); return f
