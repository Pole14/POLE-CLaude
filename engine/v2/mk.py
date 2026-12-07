"""Genera jobs de infog4 (tutorial / adivina) con SE25.
Uso: python3 mk.py tutorial ID "GANCHO L1|GANCHO L2" "frase gancho voz" > jobs/ID.json
     python3 mk.py adivina  ID "¿CUÁNTO PAGO|EN HACOO?" "frase gancho voz"
Valores de la grabación se25.mp4: 70,94€ -> 53,20€, envío 0,00€, tarjeta "ENVÍO GRATIS + 25%".
"""
import json, sys
kind, jid, title, hook = sys.argv[1:5]
LANG = sys.argv[5] if len(sys.argv) > 5 else "es"
P0, P1, CODE = "70,94€", "53,20€", "SE25"
FIELD = dict(code=CODE, chunks=["SE", "25"], words=["k1", "k2"], press="t6", ok="res", y=920, title="CASILLA DEL CUPÓN",
             ph="Código de cupón", btn="SOLICITAR", ok_txt="APLICADO", ok_line="ENVÍO GRATIS + 25%")
PHONE = [["t7", 7.6, 12.0]]
END = [{"at": "t9", "type": "nophone"}, {"at": "t9", "type": "clear"},
       {"at": "t9", "type": "chapter", "tag": "GUÁRDALO", "title": "GUÁRDALO|PARA NAVIDAD", "col": "yellow"}, {"at": "t9", "type": "end"},
       {"at": "t9", "type": "stk", "txt": CODE, "col": "red", "x": 540, "y": 1040, "size": 80, "rot": -3},
       {"at": "t9", "type": "stk", "txt": "-25% + ENVÍO 0€", "col": "green", "x": 540, "y": 1180, "size": 80, "rot": 3}]
TOTAL = [{"at": "t7", "type": "nocfield"}, {"at": "t7", "type": "clear"}, {"at": "t7", "type": "chapter", "tag": "EL TOTAL", "title": "EL TOTAL", "col": "black"},
         {"at": "t7", "type": "phone"}, {"at": "t7", "type": "stk", "txt": P0, "col": "white", "fg": "black", "x": 215, "y": 880, "size": 76, "rot": -4, "strike": True},
         {"at": "r2", "type": "stk", "txt": P1, "col": "green", "x": 220, "y": 1010, "size": 110, "rot": 5}]
CF = [{"at": "t5", "type": "clear"}, {"at": "t5", "type": "chapter", "tag": "PASO 2", "title": "CASILLA DEL CUPÓN", "col": "black"},
      dict(at="t5", type="cfield", **FIELD), {"at": "res", "type": "stk", "txt": "APLICADO", "col": "green", "x": 540, "y": 1220, "size": 130, "rot": -4}]
if kind == 'tutorial':
    E = [{"at": "t1", "type": "chapter", "tag": "TUTORIAL", "title": title, "col": "yellow"}, {"at": "t1", "type": "icon"},
         {"at": "t1", "type": "stk", "txt": "-25%", "col": "red", "x": 540, "y": 900, "size": 200, "rot": -5},
         {"at": "t1", "type": "stk", "txt": "CÓDIGO SE25", "col": "white", "fg": "black", "x": 540, "y": 1150, "size": 84, "rot": 4},
         {"at": "t4", "type": "clear"}, {"at": "t4", "type": "chapter", "tag": "PASO 1", "title": "TU CARRITO", "col": "black"},
         {"at": "s1", "type": "stk", "txt": "CARRITO Y PAGAR", "col": "white", "fg": "black", "x": 540, "y": 900, "size": 100, "rot": -3}] + CF + TOTAL + END
    script = (f"[t1]{hook} [t4]Paso uno, [s1]tu carrito, y a pagar. [t5]Paso dos, la casilla del cupón. [tk]Escribe [k1]ese, e, [k2]veinticinco, "
              f"[t6]toca solicitar, [res]aplicado. [t7]Paso tres, mira el total: [r2]cincuenta y tres con veinte, y envío gratis. [t9]Guárdalo para tus compras de Navidad.")
else:
    E = [{"at": "t1", "type": "chapter", "tag": "ADIVINA", "title": title, "col": "yellow"}, {"at": "t1", "type": "icon"},
         {"at": "p1", "type": "stk", "txt": P0, "col": "red", "x": 540, "y": 730, "size": 150, "rot": -4},
         {"at": "t2", "type": "stk", "txt": "A) 61€", "col": "white", "fg": "black", "x": 540, "y": 900, "size": 80, "rot": 3},
         {"at": "a2", "type": "stk", "txt": "B) 53€", "col": "white", "fg": "black", "x": 540, "y": 1010, "size": 80, "rot": -3},
         {"at": "a3", "type": "stk", "txt": "C) 35€", "col": "white", "fg": "black", "x": 540, "y": 1120, "size": 80, "rot": 3},
         {"at": "t3", "type": "stk", "txt": "COMENTA A, B O C", "col": "green", "x": 540, "y": 1245, "size": 66, "rot": -2}] + [dict(e, title="MIRA") if e.get('type') == 'chapter' and e['at'] == 't5' else e for e in CF] + TOTAL + \
        [{"at": "t8", "type": "stk", "txt": "ERA LA B", "col": "red", "x": 220, "y": 1150, "size": 90, "rot": -4}] + END
    script = (f"[t1]{hook} [p1]Setenta con noventa y cuatro. [t2]¿A, sesenta y uno? [a2]¿B, cincuenta y tres? [a3]¿O C, treinta y cinco? [t3]Comenta tu respuesta. "
              f"[t5]Mira, la casilla del cupón. [tk]Escribo [k1]ese, e, [k2]veinticinco, [t6]solicitar, [res]aplicado. [t7]Y el total... [r2]cincuenta y tres con veinte. [t8]Era la B. [t9]Guárdalo para Navidad.")
D = {"id": jid, "rec": "se25.mp4", "code": CODE, "wm": [CODE, "-25%", "HACOO", "NAVIDAD"], "script": script, "phone": PHONE, "events": E}
if LANG == "fr":
    TR = {"70,94€": "£36.15", "53,20€": "£27.11", "CASILLA DEL CUPÓN": "CASE DU COUPON", "Código de cupón": "Code promo", "SOLICITAR": "APPLIQUER", "APLICADO": "APPLIQUÉ",
          "ENVÍO GRATIS + 25%": "LIVRAISON OFFERTE + 25%", "GUÁRDALO": "ENREGISTRE", "GUÁRDALO|PARA NAVIDAD": "ENREGISTRE|POUR NOËL", "-25% + ENVÍO 0€": "-25% + LIVRAISON 0",
          "EL TOTAL": "LE TOTAL", "PASO 1": "ÉTAPE 1", "PASO 2": "ÉTAPE 2", "TU CARRITO": "TON PANIER", "CARRITO Y PAGAR": "PANIER PUIS PAYER", "CÓDIGO SE25": "CODE SE25",
          "TUTORIAL": "TUTO", "ADIVINA": "DEVINE", "MIRA": "REGARDE", "A) 61€": "A) £30", "B) 53€": "B) £27", "C) 35€": "C) £18", "COMENTA A, B O C": "A, B OU C EN COMM", "ERA LA B": "C'ÉTAIT LA B"}
    def tr(o):
        if isinstance(o, dict): return {k: tr(v) for k, v in o.items()}
        if isinstance(o, list): return [tr(v) for v in o]
        return TR.get(o, o) if isinstance(o, str) else o
    D["events"] = tr(E); D["rec"] = "fr_se25.mp4"; D["phone"] = [["t7", 9.5, 11.8]]; D["wm"] = [CODE, "-25%", "HACOO", "NOËL"]
    if kind == "tutorial":
        D["script"] = (f"[t1]{hook} [t4]Étape un, [s1]ton panier, puis payer. [t5]Étape deux, la case du coupon. [tk]Écris [k1]S, E, [k2]vingt-cinq, "
                       f"[t6]appuie sur appliquer, [res]appliqué. [t7]Étape trois, regarde le total : [r2]vingt-sept livres onze, et livraison gratuite. [t9]Enregistre-la pour tes achats de Noël.")
    else:
        D["script"] = (f"[t1]{hook} [p1]Trente-six livres quinze. [t2]A, trente ? [a2]B, vingt-sept ? [a3]Ou C, dix-huit ? [t3]Dis-le en commentaire. "
                       f"[t5]Regarde, la case du coupon. [tk]J'écris [k1]S, E, [k2]vingt-cinq, [t6]appliquer, [res]appliqué. [t7]Et le total... [r2]vingt-sept livres onze. [t8]C'était la B. [t9]Enregistre-la pour Noël.")
print(json.dumps(D, ensure_ascii=False))

