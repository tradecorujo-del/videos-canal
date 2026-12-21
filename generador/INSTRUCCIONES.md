# Generador de Shorts: crímenes e historias reales

Canal de YouTube del usuario. Nicho: **crímenes e historias reales** (atracos, golpes, estafas, misterios), contados en Shorts verticales de 40–60 s con animación de dibujos 2D (personajes redondos con contorno grueso, fondos de colores cálidos, subtítulos grandes palabra a palabra) y voz Kokoro "em_alex" (elegida por el usuario: más animada y natural que la anterior).

## Reglas de contenido
- **Solo hechos comprobados.** Antes de escribir, busca el caso en al menos 2 fuentes fiables y usa solo datos en los que coincidan (fechas, cifras, nombres). Si un dato no está claro, no lo pongas.
- **Preferir casos sin muertes ni violencia gráfica**: atracos, estafas, robos de arte, fugas, misterios. Nada de gore ni detalles morbosos. Respeto a las víctimas.
- **Cuidado con los anacronismos** en los dibujos (nada de móviles en 1913, ni la pirámide del Louvre en 1911...).
- **No repetir casos**: mira `casos-hechos.md` y añade los nuevos al terminar.
- Cada vídeo distinto: varía el gancho, los escenarios y las escenas. Nada de plantilla repetida (política de "contenido no auténtico" de YouTube).
- Estructura: ver la sección **"Gancho, portada y títulos"** de abajo (actualizada el 16/12/2026; manda sobre los ejemplos v2–v5).

## Gancho, portada y títulos (actualizado 16/12/2026)
Diagnóstico de los 11 primeros vídeos: los que se distribuyeron se quedaron en ~1.100–1.400 vistas (la tanda de prueba de YouTube) y **ninguno tiene comentarios**. En el feed de Shorts no se ven ni el título ni la miniatura: lo que decide si un Short pasa de esa tanda es cuánta gente **no desliza** en los primeros segundos y cuánta lo ve entero. Por eso el gancho es lo más importante.

**Gancho (0–3 s)**
- La 1.ª frase dura como mucho ~3 s (8–12 palabras) y dice el detalle más absurdo y concreto del caso, con una cifra si la hay. Nada de fechas ni lugares en la 1.ª frase.
- Fórmulas que funcionan: "Este hombre…" con el personaje en pantalla ("Este hombre vendió la Torre Eiffel… a un chatarrero"), "Si/Cuando…" ("Si hubieras invertido con este hombre en 1920…"), o el error/giro de entrada ("Los pilló un sándwich a medio comer").
- Fotograma 0 = PORTADA: escena en movimiento con el protagonista grande y visible, y el titular de `portada(c, t, "LÍNEA 1", "PALABRA FUERTE")` (en `motor/extra.py`), que está visible desde el fotograma 0, sin animación de entrada. Titular de 2 líneas, ≤ 6 palabras por línea, distinto del título del vídeo y que no destripe el final. Nada de pantallas de título estáticas ni fondos lisos al empezar.
- La 2.ª frase NO puede ser siempre "Ciudad, fecha." Mete el contexto más tarde y en media frase ("…en el París de 1925"), o con un cartel en pantalla sin decirlo.

**Ritmo y duración**
- 35–45 s (9–10 líneas). Corta todo lo que no haga avanzar la historia.
- Cada 3–5 s algo nuevo en pantalla (personaje que entra, objeto, cifra, cambio de plano).
- Protagonista con los pies en y≥1850 y escala ≤1,15 para que la cabeza no quede debajo de los subtítulos (franja 1150–1420).

**Final y comentarios**
- Nada de "Te leo en los comentarios" (0 comentarios en 11 vídeos). Cierra con una pregunta concreta de dos opciones que se responda con una palabra: "¿Genio o idiota?", "¿Lo habrías denunciado: sí o no?".
- Si se puede, la última frase enlaza con la primera para que el vídeo haga bucle.

**Título (≤ 60 caracteres)**
- Gancho, no resumen: protagonista o acción + detalle absurdo + cifra. Ej.: "Vendió la Torre Eiffel a un chatarrero 🗼", "Cortaron la luz de la calle para robar 100 millones 💎".
- Distinto del titular de la portada (se complementan). 1 emoji como mucho, luego " #shorts".
- Descripción: 1.ª línea con el nombre del caso + lugar + año (para búsquedas), 2–3 frases y 3–5 hashtags (#shorts #crimenesreales + el caso).

**Publicación**
- No subas los 3 vídeos a la vez (el 14/12 se subieron 4 en 13 segundos y 2 se quedaron en 1–2 vistas). Sube cada uno con `privacy_status: "private"` y `publish_at` (ISO 8601 con zona horaria) para que se hagan públicos solos, separados unas 4 h, en horas de tarde de España/Latinoamérica (p. ej. 17:00, 21:00 y 01:00 UTC).
- El canal tiene 2 Shorts que no son de crímenes (latas de Monster, "1$ en 24.000$"): confunden a YouTube sobre el público del canal. No subas nada fuera del nicho.

**Miniatura**: `motor/build.sh` guarda `out/portada.jpg` (el fotograma 0,4 s). YouTube solo deja poner miniaturas propias en Shorts a canales del Programa de Partners, y no se ven en el feed de Shorts, así que no hace falta subirla: basta con que el fotograma 0 sea bueno.

## Voz de Nacho (18/12/2026)
Los vídeos 18–22 usan la "voz de Nacho": `motor/voz_nacho.py` (em_alex más rápida, ~1,5 semitonos más aguda y con más compresión). Se activa con `VOZ=nacho motor/build.sh ...`. Primitivas nuevas en `motor/extra2.py` (`from extra2 import *`).

## Cómo se hace un vídeo
1. Instala dependencias: `pip install --break-system-packages kokoro-onnx cairocffi soundfile`
2. Descarga la voz Kokoro (una vez por sesión, ~350 MB), desde esta carpeta `generador/`:
   ```
   mkdir -p modelo && for f in kokoro-v1.0.onnx voices-v1.0.bin; do curl -sL -o modelo/$f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done
   ```
   `motor/voz.py` ya usa la voz `em_alex` con ritmo variable, pausas dramáticas y tratamiento de locutor. No la cambies. Para dar más intención: usa "..." antes de los giros, "¡...!" y preguntas; opcionalmente, una línea de `LINEAS` puede llevar un tercer valor con la velocidad (1.0 lenta – 1.2 rápida).
3. Crea una carpeta de trabajo nueva (p. ej. `/home/claude/trabajo/NOMBRE`) con dos archivos, copiando el estilo de `ejemplos/v2..v5`:
   - `guion.py`: `LINEAS` = lista de (clave_escena, texto hablado con números en letras), 9–10 líneas, total 35–45 s. `SUBS` = misma frase con cifras para los subtítulos (solo para las que llevan números).
   - `escenas.py`: `from extra import *` y una función por clave `def clave(c, t, L)`, más el diccionario `SCENES`. Primitivas disponibles en `motor/render.py` y `motor/extra.py` (person, interior, exterior, vault, night_sky, building, street, plane_outside, parachute, forest, river, wall, frame, monalisa, money, moneybag, diamond, label_box, burst, flag, qmark, police_car, bars...). Tipos de personaje en `KINDS` (medico, traje, poli, falsopoli, guardia, joyero, italiano, pintor, nino, r1–r4). Puedes añadir primitivas nuevas en `extra.py` si hacen falta.
4. Voz + fotogramas de prueba: `cd CARPETA && python3 -W ignore RUTA/motor/voz.py && python3 RUTA/motor/render.py stills`, luego junta los PNG de `out/still_*` en una tira y **míralos** (Read). Corrige textos que se salen, solapes y anacronismos.
5. Render completo: `RUTA/motor/build.sh CARPETA nombre-del-video SEMILLA` (semilla 0–4 cambia la música). Sale `CARPETA/out/nombre-del-video.mp4`. Comprueba 2–3 fotogramas del mp4 final.
6. Copia el mp4 a `videos/NN-nombre.mp4` (siguiente número libre), haz commit y `git -c push.negotiate=true push origin HEAD`. Comprueba que `https://raw.githubusercontent.com/tradecorujo-del/videos-canal/main/videos/NN-nombre.mp4` devuelve 200.
7. Publica con Windsor.ai: conector `youtube`, cuenta `199851`, acción `upload_video` con `video_url` (el enlace raw), `title` (ver "Gancho, portada y títulos"), `description`, `tags`, `privacy_status: "private"` + `publish_at` (programado, separado ~4 h entre vídeos; se hace público solo), `made_for_kids: false`, `category_id: "27"`.
8. Añade el caso a `casos-hechos.md` con el enlace de YouTube y haz commit + push.

Si una subida falla por límite diario de Windsor.ai, no reintentes en bucle: deja el vídeo en `videos/`, apúntalo en `casos-hechos.md` como "pendiente de subir" y avisa en el resumen final.

## Vídeos largos (19/12/2026)
Motor horizontal 1920x1080 en `ejemplos/largo-tontos/` (`render_largo.py`, `escenas.py`, `voz_largo.py` = voz de Nacho algo más lenta, `mezcla_largo.py`, `miniatura.py`). Formato: ranking del menos al más, sin intro, capítulos con nombre, petición de like hacia el minuto 5–6, tontómetro en pantalla. Límite de subida de Windsor: 100 MB → codificar a 2 pasadas (~780 kbps vídeo). Usar el enlace raw con el SHA del commit (el de `main` tarda en actualizarse). La miniatura propia necesita el canal verificado (youtube.com/verify).
Voz para vídeos largos (19/12/2026): el usuario prefiere ElevenLabs, voz **Liam** (`TX3LPaxmHKxFdv7VOQHJ`, multilingual v2, stability 0.4, similarity 0.8, style 0.3, seed 42), vía Composio (~0,08 $ por 1.000 caracteres). Una llamada por línea del guion, descargar los mp3 a `eleven/lNNN.mp3` y montar con `voz_eleven.py`. Kokoro le suena demasiado robótico. Requiere tener permitido el dominio `r2.cloudflarestorage.com`.

## Shorts con voz Liam (21/12/2026)
Desde el 20/12 los Shorts también van con ElevenLabs Liam. Flujo: `guion.py` + `escenas.py` como siempre; TTS por línea en el workbench de Composio (`ELEVENLABS_TEXT_TO_SPEECH`, mismos ajustes que en vídeos largos) → `eleven/lNNN.mp3`; `python3 ejemplos/largo-tontos/voz_eleven.py` en la carpeta (genera voz.wav y tiempos.json); stills; y `motor/build_eleven.sh CARPETA nombre SEMILLA` (no vuelve a generar la voz). Ejemplos: `ejemplos/dioni`, `ejemplos/blood`. Publicar con `category_id "24"`. Coste de voz: ~0,07 $ por Short.
