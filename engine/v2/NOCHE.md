# Tanda de cada noche (desde el 7 dic 2026) — MANDA SOBRE TODO TASK.md

Objetivo de Pol: máximas ventas en diciembre. Cada noche fabricas y programas en Metricool la tanda de MAÑANA (mañana + tarde) en todas las cuentas, y vas testeando formatos y ganchos hasta encontrar ganadores. Tú decides; Pol no revisa antes.

## Reglas fijas
- Códigos: ver "Códigos" en la sección de la receta (desde el 9 dic: HACOO180 ES + 120HACOO FR + algo de SE25).
- No borres ni cambies publicaciones existentes. Máximo 2 por cuenta y día CONTANDO las que ya hay programadas (getScheduledPosts; @hacoocupones y @90hacoo14 tienen la granja del 3 dic hasta ~13 dic: no les añadas nada esos días) (mañana 09:00–11:30 y tarde 18:00–20:30, minutos no redondos, cuentas separadas ≥ 15 min).
- Vídeo distinto en cada cuenta (no subas el mismo mp4 a dos cuentas). Grabación, texto y voz en el mismo idioma.
- Nada falso: el -90 % es la bienvenida de Hacoo, no del código; sin "el mejor", sin urgencia inventada.
- Iconos: SOLO los emojis de Pol de engine/emo (nada dibujado a mano, nada de cruces o confeti hechos con formas).
- Sin SFX inventados. Voz ElevenLabs (clave: ver Preparar).

## Cuentas (getBrandSettings; cualquier marca TikTok nueva también)
ES (grabación se25.mp4): @hacoocupones 7801775, @90hacoo14 7802274, @hacook1ng 8031213, @hacooesp 8634824. (@chinahero01 y @pole14.codes: NO, ver reparto)
FR (OJO 13 dic: fr_se25.mp4 y fr_se25_clean.mp4 NO enseñan £27.11, el total se queda en £36.15 y sale el popup "LIVRAISON OFFERTE + 25 %": nada de precios en FR hasta tener grabación nueva; grabación fr_se25.mp4, livraison £0.00; plantillas jobs/navidad_fr.json y jobs/error_fr.json; tutorial y adivina con `mk.py ... fr`; los 4 formatos): @code.promo.hacoo 7801996, @desc.pole 7968754, @reductionsxhacoo 8634819. FR va mejor por la mañana (07:30–10:00) y por la tarde 18:00–20:30.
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
- NADA de intros: todos los vídeos siguen la receta de abajo. Rota ángulos y ganchos, no adornos.
- Cuando haya datos 24 h de los v3: ~60 % al mejor ángulo+intro, ~25 % al segundo, ~15 % pruebas.
- Si hay un vídeo GANADOR: al día siguiente 3–4 variantes suyas (mismo ángulo e intro, gancho reescrito, otra canción) en otras cuentas.

## Formato v3 = RECETA DE LOS VIRALES (manda desde el 9 dic noche; Pol: "lo demás es slop")
Sale de los virales de Pol (150K/100K/93K/53K/38K, ver claude/analisis-virales-18-nov.md y claude/receta-viral.md):
- 9–13 s. Grabación real a pantalla completa desde el segundo 0. SIN intros (nada de logo, buscador, split, voucher, payoff, tarjetas, nieve).
- Gancho = 3 filas en minúscula, tamaño medio (86), centrado a media pantalla (hook_top ~980 ES / ~1060 FR), la última entre paréntesis con emoji: "cupón de 180€ de hacoo / para navidad / (pedido a 0€ 💸)". La voz dice lo mismo desde el 0,0 s, sin silencio.
- 🎁CÓDIGO🎁 grande mientras se teclea, círculo/flecha en la casilla y en SOLICITAR, sin tapar el campo.
- Final: "de 70,94€ a 0,00€ 🚚" + "guárdalo para tu próximo pedido 📌". Nada de ✅✅.
- Ahorro grande y visible > porcentaje.
- Plantillas: jobs/H1.json (HACOO180 ES, h180.mp4), jobs/K1.json (120HACOO FR, fr120.mp4). Para SE25 usa C7 como base con pre 0 y el mismo estilo de gancho/final.
- Cambia SOLO id, say, hook, end, song (y seo/descr.). `python3 tn5.py jobs/ID.json --still` → mira ID_sheet.jpg → render.
- MÚSICA: `song` de /home/claude/pole-claude/music (nunca _vetadas). gone.mp3 siempre con song_lufs -28. Volumen fijo, nunca se baja con la voz. NO pongas música en la cuenta con 2 strikes de marca (cuando Pol diga cuál es, apúntala aquí).
- Códigos (Pol 9 dic aprobó los vídeos receta de HACOO180 y 120HACOO: "sube de este estilo"): ES → mayoría HACOO180 (plantilla H1) + 2–3 SE25/día; FR → 120HACOO (plantilla K1) + SE25 FR. Si Pol vuelve a decir solo SE25, se hace solo SE25.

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

## REPARTO DE CUENTAS (Pol 12 dic)
Pol 16 dic (00:30): EXCEPCIÓN — por la MAÑANA yo subo (autoPublish) 1 vídeo de cupón grande (focus HACOO180/200; 120HACOO en FR) en las cuentas que NO son del iPhone 15; tarde-noche lo sube Pol.
Pol 14 dic (17:06): UNA SEMANA SIN SUBIR NADA en ninguna cuenta (él sube todo con música). Tanda nocturna desactivada y todo lo programado en borrador. Solo pasarle vídeos en máxima calidad.
Pol 14 dic: la TANDA DE TARDE de TODAS las cuentas de Metricool la sube él; yo solo le paso los vídeos (no programar tarde con autoPublish). — manda sobre todo
- **Pol sube él mismo en @reductionsxhacoo, @codigos_hacoo_ y @chinahero01. Yo NO programo nada ahí.**
- **Pol 14 dic: en @pole14.codes y @hacoocodesdto NO se sube nada más.**
- Pol 13 dic: las de su iPhone 15 las sube él; **las mías las subo yo con autoPublish (publicación automática)**. Formato aprobado: `nativo.py` (checkout a pantalla completa + gancho SEO en el medio + **voz leyendo el gancho**, sin música). Jobs E1–E5 / F1–F2 / C_ES / C_FR.
- Pol 13 dic: **UN solo texto, nada más**: sin recuadros rojos ni señalar nada (t_field/t_total fuera), y la voz **nunca deletrea el código ni dice "code promo…"**: solo una frase natural con el precio/descuento.
- Mías: @hacoocupones, @90hacoo14, @hacook1ng, @hacooesp, @code.promo.hacoo, @desc.pole.
- Pol 12 dic: "te estás cargando las cuentas con slop". La granja vieja (120HACOO, creada el 3 dic) quedó en borrador. No se programa nada nuevo hasta que Pol dé el OK a un formato que iguale las referencias (timings, letra, calidad).

## CUESTIONARIO (Pol 11 dic): antes de cada tanda
- Pol 12 dic: **la canción la pone él** en TikTok → vídeos solo con voz, sin música (nativo2 con song=null).
- Antes de fabricar una tanda, preguntar a Pol con un cuestionario (ganchos, códigos, música, cómo publicar). Si nadie responde (tarea nocturna sin Pol), no se programa nada: se le deja el cuestionario por mensaje y se espera.
- Respuestas del 11 dic para el 12: ganchos precio antes→después / códigos del mes / antes de pagar; **solo SE25 en todo**; música que TikTok detecte como canción (carpeta music/, nunca _vetadas); publicar con **aviso al móvil** (autoPublish false).

## ORDEN DE POL 11 dic (manda sobre todo lo demás)
- **@chinahero01: NO se sube nada más.** Fuera de la tanda.
- **Resto de cuentas: 1 vídeo al día, contando lo ya programado.** Si una cuenta ya tiene uno ese día, no se añade nada.
- Pol 11 dic: lo diseñado (infog, lista3, interactivos) es "slop". Lo que funciona a la competencia (@ceo_d_hko, @hacoo_descuentos): grabación del checkout a pantalla completa, 1 texto blanco con contorno en el centro, y ya. **Formato por defecto: `engine/v2/nativo.py`** (jobs/N1 HACOO180, N2 SE25). Gancho = SEO de las refs: precio antes → después + prueba, en 3 líneas ("pedido de 70,94 € en hacoo / a 0,00 € con este código / (probado) ✅"; FR: "panier de 36 € sur hacoo / à 0 € avec ce code / (testé) ✅"). Descripción igual: frase de búsqueda con precios + código = beneficio + ✅ + 5 hashtags. Cambia solo el texto (gancho distinto cada día), la canción y la grabación. Si un vídeo no está a la altura, no se sube.

## WINNER 10 dic: "3 cupones de Hacoo" (21K visitas, 693 guardados en @codigos_hacoo_)
- Motor: `engine/v2/lista3.py` (jobs/L1, L2). Gancho "3 cupones/códigos de Hacoo para …" con 3 huecos → solo se rellena el 01 (HACOO180) → "los otros dos no te hacen falta" → REQUISITOS (los que salen en la grabación: no vale en rebajados ni especiales, máx. 180 €, válido hasta agosto 2027) → prueba con la grabación real → "¿no te funciona? escríbeme por MD" → guárdalo.
- Idea de Pol: decir siempre los requisitos y mandar al MD si no funciona (un comentario decía "no me funcionó ni uno").
- Pol 10 dic: "enrollas mucho, lento, mucho texto, no es smooth" → guion ~20 s, frases cortas, 2 requisitos, speed 1.17, cámara siempre en movimiento (lista3 ya lo hace). Comprobar con mpdecimate que >80 % de frames son distintos.
- No decir "el mejor": usar "el que más descuento da" (entre los 3).
- Prioridad: 3–4 variantes al día en cuentas ES (gancho reescrito, mismo esquema). FR: mismo esquema con 120HACOO + fr120.mp4 (requisitos de su panel).

## Prioridades tras la revisión 18 (10 dic) — mandan sobre lo de arriba
- Media general bajando (870 → 771 → 683). Los checkouts cortos de 10–14 s están saturados → **mínimo 20 s** (los ≥20 s rinden +34 %).
- Formatos que ganan: **quiz "¿cuánto pago? A, B o C"** y **"el error que todos hacen / no pagues así"** (+10–15 %). Mézclalos con infog7 (grabación real): pregunta + 3 opciones al principio, la grabación responde.
- **@chinahero01: 1 vídeo EN al día** (el EN "tutorial for discounts on hacoo this december" va por 5.148). Saca el texto y el código de ese post en Metricool y haz variantes en inglés (grabación EN de recs/, voz y texto en inglés). El otro, quiz o error en ES.
- FR de mañana 08–10 h (mejor que la tarde). @desc.pole nunca a las 12 h.
- @code.promo.hacoo solo tiene 120HACOO (su código más flojo): añade SE25 FR o POLE14 FR por la mañana.
- @hacook1ng cae a 127–276: dale solo los formatos ganadores (quiz/error/EN no, es ES).

## Interactivos únicos (10 dic, Pol: "todos únicos y mejores")
- NUEVO (10 dic tarde): usar `infog7.py` — el tecleo, el botón y el total salen de NUESTRA grabación (recorte casilla+totales), nada dibujado. Estilos: noche, limpio, amarillo, papel. Plantillas jobs/R1 (noche SE25), R2 (limpio SE25), R3 (amarillo HACOO180). Frases naturales y bien dichas, nada de frases hechas raras. infog6 queda obsoleto.
- Motor: `engine/v2/infog6.py job.json out.mp4` (infog4 + `theme`: crema, azul, rosa, menta, lila).
- Cada interactivo lleva tema, gancho, guion y pegatinas distintos. Nunca el mismo tema dos veces seguidas en una cuenta; nunca repetir un gancho ya usado (apúntalo en el log).
- Plantillas: jobs/U1 (azul, "el botón que nadie toca", SE25), U2 (rosa, "sin código / con código", SE25), U3 (menta, "pedido de Navidad a 0€", HACOO180 con h180.mp4), CI1 (crema, "casilla de cupón"). Para uno nuevo: copia una, cambia theme + script + títulos.
- Revisar siempre: tira de fotogramas + whisper antes de programar.
