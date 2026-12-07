# Tanda de cada noche (desde el 7 dic 2026) — MANDA SOBRE TODO TASK.md

Objetivo de Pol: máximas ventas en diciembre. Cada noche fabricas y programas en Metricool la tanda de MAÑANA (mañana + tarde) en todas las cuentas, y vas testeando formatos y ganchos hasta encontrar ganadores. Tú decides; Pol no revisa antes.

## Reglas fijas
- SOLO cupón SE25 (-25 % + envío gratis; la grabación muestra el envío a 0,00 €). Nada de 120/180/POLE14 en vídeos nuevos. Lo que ya estaba programado de 120 se deja tal cual.
- No borres ni cambies publicaciones existentes. Máximo 2 por cuenta y día CONTANDO las que ya hay programadas (getScheduledPosts; @hacoocupones y @90hacoo14 tienen la granja del 3 dic hasta ~13 dic: no les añadas nada esos días) (mañana 09:00–11:30 y tarde 18:00–20:30, minutos no redondos, cuentas separadas ≥ 15 min).
- Vídeo distinto en cada cuenta (no subas el mismo mp4 a dos cuentas). Grabación, texto y voz en el mismo idioma.
- Nada falso: el -90 % es la bienvenida de Hacoo, no del código; sin "el mejor", sin urgencia inventada.
- Iconos: SOLO los emojis de Pol de engine/emo (nada dibujado a mano, nada de cruces o confeti hechos con formas).
- Sin SFX inventados. Voz ElevenLabs (clave: ver Preparar).

## Cuentas (getBrandSettings; cualquier marca TikTok nueva también)
ES (grabación se25.mp4): @hacoocupones 7801775, @90hacoo14 7802274, @hacook1ng 8031213, @chinahero01 8634780, @hacooesp 8634824, @pole14.codes 8634834.
FR (grabación fr_se25.mp4: £36.15 → £27.11, livraison £0.00; plantillas jobs/navidad_fr.json y jobs/error_fr.json; tutorial y adivina con `mk.py ... fr`; los 4 formatos): @code.promo.hacoo 7801996, @desc.pole 7968754, @reductionsxhacoo 8634819. FR va mejor por la mañana (07:30–10:00) y por la tarde 18:00–20:30.
@codigos_hacoo_ (marca 8634717 "Codigos_hacoo"; Pol conecta su TikTok el 7-8 dic). Es LA CUENTA FUERTE de Pol: aquí solo van WINNERS.
  - Cuando tenga TikTok en getBrandSettings: 2/día (mañana y tarde, ES).
  - Cada vídeo = el formato con mejor mediana normalizada + el gancho ganador reescrito (nunca un mp4 ya subido en otra cuenta; fabrica uno nuevo).
  - Si aún no hay ganador claro (menos de 3 vídeos medidos por formato), usa el formato con mejores visitas a 24 h del día anterior y revisa 2 veces los fotogramas.
  - Nada experimental aquí: las pruebas van al resto de cuentas.

## Preparar
1. add_repo Pole14/POLE-CLaude (push) y `git clone https://github.com/Pole14/pole-claude /home/claude/pole-claude` (la ruta importa: los motores leen fuentes y emojis de ahí).
2. `pip install --break-system-packages opencv-python-headless numpy pillow faster-whisper soundfile` si falta algo.
3. Clave de ElevenLabs: Google Drive, archivo `el_key_privada_NO_COMPARTIR.txt` (id 176yCr71X-8PQ_xtgVzdx0lZZDvgCNH2_) → descárgalo a /tmp/el_key y `export EL_KEY_FILE=/tmp/el_key`. NUNCA escribas la clave en mensajes, logs, commits ni en el repo.

## Medir (antes de fabricar)
- Para cada cuenta, Metricool getAnalyticsDataByMetrics (TikTok: TKPO02 visitas, TKPO05–TKPO10) de los últimos 7 días.
- Cruza cada vídeo con su línea en el doc del proyecto `claude/test-winners.md` (herramienta Projects) por cuenta + hora. Apunta visitas, likes, compartidos y guardados a 24 h y 48 h.
- Puntuación por FORMATO y por GANCHO = mediana de visitas a 24 h normalizada por la mediana de la cuenta (así una cuenta grande no tapa a las pequeñas).
- GANADOR: vídeo ≥ 3× la mediana de su cuenta o ≥ 10.000 visitas. Formato/gancho ganador: mediana normalizada ≥ 1,5 con ≥ 3 vídeos.

## Decidir la tanda (exploit / explore)
- Sin datos aún: reparte los 4 formatos por igual y un gancho distinto en cada vídeo.
- Con datos: ~60 % de los huecos al mejor formato (con variaciones del gancho ganador, nunca el mismo texto), ~25 % al segundo, ~15 % a pruebas nuevas (gancho nuevo, ángulo nuevo o variante de formato).
- Si hay un vídeo GANADOR: al día siguiente 3–4 variantes suyas (mismo formato y ángulo, gancho reescrito) en otras cuentas.
- Un formato que queda último 3 noches seguidas se aparca una semana.

## Formatos (motores en engine/v2, todos con la grabación real se25.mp4)
1. `error` → `err.py jobs/<id>.json out.mp4` (plantilla jobs/error.json: "el error que todos cometen", error 1/2 y la buena manera).
2. `navidad` → `xmrec.py` (plantilla jobs/navidad.json: grabación grande en tarjeta, fondo navideño, título que cambia por paso).
3. `tutorial` → `python3 mk.py tutorial ID "TÍTULO L1|L2" "frase de gancho" > jobs/ID.json` y `infog4.py jobs/ID.json out.mp4`.
4. `adivina` → `python3 mk.py adivina ID "TÍTULO|L2" "frase de gancho"` + infog4.py (comentarios A/B/C).
Para un vídeo nuevo copia la plantilla, cambia SOLO `id` (único, nunca reutilizar: la caché de voz va por id), el gancho (frase [t1]/[h] del script y su título) y, si quieres, el cierre. No toques tiempos de la grabación (anchors, views, rects, blur) salvo que revises fotogramas.
Ganchos: frase corta con "hacoo" y la palabra de búsqueda (código/cupón/descuento) al principio; varía ángulo (error, navidad, ahorro, tutorial, pregunta, "no pagues", "pocos lo saben" solo si no es falso). Mira `claude/ganchos-top20.md` y `claude/banco-ganchos.md`.

## Comprobar cada vídeo
- Hoja de 8 fotogramas: textos que no se pisan, nada tapa el total ni el código, sin teléfono visible.
- faster-whisper del audio: dice SE25 (ese, e, veinticinco) y 53,20.
- Si algo falla, arréglalo o descarta ese vídeo; no subas nada dudoso.

## Codificar y subir (calidad máxima)
- `./enc.sh in.mp4 /home/claude/pole-claude/videos/s25_<fecha>_<cuenta>_<formato>_<id>.mp4` (1080x1920, 60 fps, H.264 High 16 Mbps, AAC 320k). Nunca recomprimas otra vez.
- git add videos + jobs + used, commit, `git pull --rebase` y push. URL: https://raw.githubusercontent.com/Pole14/pole-claude/main/videos/<archivo>.mp4 (comprueba `curl -sI` = 200).
- createScheduledPost: media = URL; text = descripción; `tiktokData` = {"privacyOption":"PUBLIC_TO_EVERYONE","commercialContentOwnBrand":true,"title":<descripción>,"photoCoverIndex":0,"autoAddMusic":false}; autoPublish true; draft false; timezone Europe/Madrid.
- Descripción: frase de búsqueda al principio + "SE25: -25% + envío gratis" + llamada a guardar/compartir + 4 hashtags (#codigohacoo #cuponhacoo #hacoo + 1 variable). Sin relleno.

## Registrar y avisar
- `claude/test-winners.md` (Projects; léelo y reescríbelo entero): una fila por vídeo (fecha, hora, cuenta, formato, id, gancho, archivo) y luego sus visitas 24 h/48 h. Arriba, tabla "Ranking de formatos" y "Ranking de ganchos" y la lista de GANADORES.
- SendUserMessage a Pol, máximo 5 líneas: cuántos vídeos y para qué cuentas, el formato y el gancho que van ganando con números, y lo que falta (p. ej. grabación FR).
