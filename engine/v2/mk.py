"""Genera jobs de infog4 (tutorial / adivina) con SE25.
Uso: python3 mk.py tutorial ID "GANCHO L1|GANCHO L2" "frase gancho voz" > jobs/ID.json
     python3 mk.py adivina  ID "¿CUÁNTO PAGO|EN HACOO?" "frase gancho voz"
Valores de la grabación se25.mp4: 70,94€ -> 53,20€, envío 0,00€, tarjeta "ENVÍO GRATIS + 25%".
"""
import json, sys
kind, jid, title, hook = sys.argv[1:5]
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
print(json.dumps({"id": jid, "rec": "se25.mp4", "code": CODE, "wm": [CODE, "-25%", "HACOO", "NAVIDAD"], "script": script, "phone": PHONE, "events": E}, ensure_ascii=False))
