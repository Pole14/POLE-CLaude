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

## Decidir la tanda (CAMBIO 8 DIC: vuelta al checkout)
Análisis del 8 dic: los 4 formatos v2 (error/navidad/tutorial/adivina) se quedaron en 380–930 visitas (solo 1.724 el tutorial de @hacook1ng), igual o peor que los checkouts de antes. Además el se25.mp4 ES estuvo cortado a 6 s el 7–8 dic (no se veía el 53,20 €); ya está arreglado (12,8 s).
Lo que SÍ ha despegado en noviembre-diciembre:
- ángulo "cómo funciona DE VERDAD / las 3 reglas / lo que nadie te dice" (38.645 en @reductionsxhacoo, 3.046 en @hacooesp);
- ahorro concreto propio ("pagué 53€ en vez de 70€", "pedido a 0€"), "regalos de Navidad por 0€" (4.027);
- vídeos cortos de checkout real con descripción corta.
Por eso desde el 9 dic el formato base es el CHECKOUT de engine/v3 (tn5.py: grabación real a pantalla completa, texto TikTok, flecha/círculo, código grande, rectángulo, MÚSICA de fondo estable).
- v2 (error/navidad/tutorial/adivina) queda aparcado: como mucho 1 vídeo de cada 6 como prueba.
- Rota la intro de cada job: hook apilado (C1/C7), payoff (C2/C8), search (C3/F2), logo (C4/F3), split (C5), voucher (C6). Rota los ángulos de arriba.
- Cuando haya datos 24 h de los v3: ~60 % al mejor ángulo+intro, ~25 % al segundo, ~15 % pruebas.
- Si hay un vídeo GANADOR: al día siguiente 3–4 variantes suyas (mismo ángulo e intro, gancho reescrito, otra canción) en otras cuentas.

## Formato v3 (engine/v3/tn5.py)
- Copia el job más parecido de engine/v3/jobs (C1–C8 ES con se25.mp4, F1–F3 FR con fr_se25.mp4), cambia `id` (único), `say` (frase de gancho + "escribe ese, e, veinticinco…", ≤ 11 s de voz), `hook`/`intro.lines`, `end` y `song`. No toques `ev`, `cuts`, `field`, `btn`, `total`.
- `python3 tn5.py jobs/ID.json --still` → mira jobs/ID_sheet.jpg; luego `python3 tn5.py jobs/ID.json` → jobs/ID_HQ.mp4.
- MÚSICA: `song` = una canción de /home/claude/pole-claude/music (NUNCA music/_vetadas). Son temas reales para que TikTok reconozca la canción. ES: coqueta, es666, free, arrochadeira, lolita, trend1–5. FR: ninao, parisienne, fr1–fr6. Ambos idiomas: gone.mp3 (GONE, GONE / THANK YOU) SOLO con volumen bajo: `song_lufs` -28. No repitas canción en la misma cuenta 2 días seguidos. Volumen fijo bajo (song_lufs -24), nunca se baja cuando habla la voz.

## Comprobar cada vídeo
- Hoja de 8 fotogramas: textos que no se pisan, nada tapa el total ni el código, sin teléfono visible.
- faster-whisper del audio: dice SE25 (ese, e, veinticinco). La música se oye de fondo pero no tapa la voz.
- Si algo falla, arréglalo o descarta ese vídeo; no subas nada dudoso.

## Codificar y subir (calidad máxima)
- `./enc.sh in.mp4 /home/claude/pole-claude/videos/s25_<fecha>_<cuenta>_<formato>_<id>.mp4` (1080x1920, 60 fps, H.264 High 16 Mbps, AAC 320k). Nunca recomprimas otra vez.
- git add videos + jobs + used, commit, `git pull --rebase` y push. URL: https://raw.githubusercontent.com/Pole14/pole-claude/main/videos/<archivo>.mp4 (comprueba `curl -sI` = 200).
- createScheduledPost: media = URL; text = descripción; `tiktokData` = {"privacyOption":"PUBLIC_TO_EVERYONE","commercialContentOwnBrand":true,"title":<descripción>,"photoCoverIndex":0,"autoAddMusic":false}; autoPublish true; draft false; timezone Europe/Madrid.
- Descripción: frase de búsqueda al principio + "SE25: -25% + envío gratis" + llamada a guardar/compartir + 4 hashtags (#codigohacoo #cuponhacoo #hacoo + 1 variable). Sin relleno.

## Registrar y avisar
- `claude/test-winners.md` (Projects; léelo y reescríbelo entero): una fila por vídeo (fecha, hora, cuenta, formato, id, gancho, archivo) y luego sus visitas 24 h/48 h. Arriba, tabla "Ranking de formatos" y "Ranking de ganchos" y la lista de GANADORES.
- SendUserMessage a Pol, máximo 5 líneas: cuántos vídeos y para qué cuentas, el formato y el gancho que van ganando con números, y lo que falta (p. ej. grabación FR).
