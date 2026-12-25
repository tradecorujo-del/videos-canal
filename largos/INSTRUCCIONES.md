# Vídeos largos diarios (5–10 min) para los 2 canales — flujo con IA (21/12/2026)

Cada día: **1 vídeo para EDG_Corsa** (crímenes/historias reales, español, ilustración cartoon) y **1 vídeo para Atlas Works** (megaingeniería, inglés, foto-realista).

## 0. Antes de escribir
- Mira qué es viral ahora en el nicho (Nexlev `youtube_search`, `upload_date: month`, `sort_by: views`, `duration: medium`). Fórmulas que funcionan:
  - Atlas: "Why [país] is building [cosa enorme]", "The [obra] that [problema/giro]".
  - EDG: un solo caso con protagonista absurdo + cifra ("El peor portero del mundo atracó 27 bancos").
- No repetir temas: `generador/casos-hechos.md` (EDG) y la lista de vídeos de `atlas/README.md` y de este archivo.
- **Solo hechos comprobados en ≥2 fuentes** (Firecrawl search/scrape). Sin gore. Nada de cifras dudosas: si no coinciden, no se dicen.

## 1. Guion: `/home/claude/work/<proyecto>/guion.py`
```python
TITLE = "..."
STYLE = "sufijo de estilo para las imágenes"
S = [ (texto_hablado, [prompt_img1, prompt_img2, ...], overlay_o_None), ... ]
# overlay = {"big": "17 AÑOS", "small": "DE CONDENA", "frac": 0.3}  (frac = momento dentro de la escena)
```
- 900–1.150 palabras → 6–8 min. 19–26 escenas, 1–3 prompts por escena.
- Estructura: gancho fuerte (detalle absurdo + cifra), 3 preguntas/promesa, CTA de suscripción corto (~escena 4 en Atlas, mitad del vídeo en EDG), historia con giros, cifra ancla que vuelve al final, pregunta final de dos opciones.
- Números en letras en el texto hablado. Nombres raros escritos fonéticamente si hace falta.
- Estilos usados:
  - EDG: `2D cartoon illustration, flat colors, thick black outlines, rounded friendly characters, warm cinematic palette, storybook crime documentary style, <época y lugar>, no text, no letters, no watermark`
  - Atlas: `photorealistic, cinematic documentary photograph, ultra detailed, dramatic natural light, sharp focus, <lugar>, no text, no watermark`

## 2. Trabajos de voz e imágenes
- Genera `jobs.json` = `{proyecto: {"tts": [{"id": "e00", "text": ...}], "img": [{"id": "e00_0", "prompt": prompt + ", " + STYLE}]}}` (prefijo `e` EDG, `a` Atlas), cópialo a `largos/jobs/AAAA-MM-DD.json`, commit + push, y usa el enlace raw **con el SHA del commit** desde el workbench de Composio.
- Workbench de Composio (sesión con `COMPOSIO_SEARCH_TOOLS` primero):
  - Voz: `ELEVENLABS_TEXT_TO_SPEECH`, voz **Liam** `TX3LPaxmHKxFdv7VOQHJ`, `eleven_multilingual_v2`, `voice_settings {stability 0.4, similarity_boost 0.8, style 0.3, use_speaker_boost true}`, `seed 42`. Guardar en `/mnt/files/<día>/tts/<id>.mp3` (descargar `data.file.s3url`).
  - Imágenes: `MINIMAX_GENERATE_IMAGE` (`image-01`, `aspect_ratio 16:9`, `image_count 2`, `response_format url`) → `/mnt/files/<día>/img/<id>_<k>.jpg`.
  - **Límite de 180 s por celda**: lotes de ~20 prompts con `ThreadPoolExecutor(5)`; no uses `contextlib.redirect_stdout` en hilos (rompe la salida). Devuelve resultados con `output = ...` al final.
  - Empaquetar con `zipfile` (ZIP_STORED) en `/home/user/` (no en /mnt/files: da error de E/S) y `upload_local_file` → descargar en local con `curl -L` y descomprimir en `/home/claude/work/assets/` (carpetas `tts/` e `img/`).
- Coste aprox. por día (2 vídeos): voz ~0,95 $ + imágenes ~0,65 $.
- Revisa las imágenes en hojas de contacto y mueve a `img/_drop/` las que tengan texto raro o cosas absurdas.

## 3. Render
```
python3 largos/prep.py /home/claude/work/<proyecto> <prefijo> /home/claude/work/assets
python3 largos/render.py /home/claude/work/<proyecto>      # Ken Burns + fundidos + cifras (overlays.json)
python3 largos/assemble.py /home/claude/work/<proyecto>    # voz + música ambiente generada -> master.mp4
```
Prueba antes una escena con cifra (`render.py <proy> e18`) y mira un fotograma. Con los 2 vídeos en paralelo tarda ~25 min.
Final: `ffmpeg -i master.mp4 -c:v libx264 -preset veryfast -crf 23 -maxrate 2600k -bufsize 5200k -af loudnorm=I=-15:TP=-1.5 -c:a aac -b:a 160k -movflags +faststart final.mp4` (<100 MB).

## 4. Publicar (el usuario quiere TODOS los vídeos públicos a las 14:30 hora de España)
- Copiar a `videos/NN-nombre.mp4` (EDG, numeración de casos-hechos) o `atlas/videos/NN-nombre.mp4` (Atlas), commit + push.
- **EDG_Corsa**: Windsor.ai, conector `youtube`, cuenta `199851`, acción `upload_video` con `video_url` = raw con SHA, `privacy_status: "private"` + `publish_at` (**14:30 hora de España**, `AAAA-MM-DDT14:30:00+01:00`), `category_id "24"`, `made_for_kids false`.
- **Atlas Works** (alternativa si Composio da 429 por cuota): Windsor, conector `youtube`, cuenta `246400` (Atlas Works), `upload_video` igual que EDG pero con `category_id "28"` y `publish_at` → no hace falta `atlas-pendientes.txt`.
- **Atlas Works**: Composio `YOUTUBE_MULTIPART_UPLOAD_VIDEO` con la cuenta `youtube_social-domoid` (¡no la otra, que es EDG_Corsa!), `categoryId "28"`, `privacyStatus "private"`, y añade el ID del vídeo (una línea) a `largos/atlas-pendientes.txt` (commit + push). Una tarea programada diaria a las 14:30 lo hace público con `YOUTUBE_UPDATE_VIDEO` y vacía el archivo (Composio no deja programar `publishAt`). El archivo se sube desde el workbench: descargar el raw por SHA → `upload_local_file` → usar su `s3key`.
- Título ≤ 70 caracteres con gancho + cifra; descripción con 2–3 frases, capítulos no hacen falta, 3–5 hashtags; 10–15 etiquetas.
- Anotar el vídeo en `generador/casos-hechos.md` (EDG) o en la lista de abajo (Atlas), commit + push.

## Vídeos hechos con este flujo
| Fecha | Canal | Tema | Archivo | YouTube |
|---|---|---|---|---|
| 21/12/2026 | EDG_Corsa | El ladrón del whisky (Attila Ambrus) — 6:15 | videos/27-el-ladron-del-whisky.mp4 | https://www.youtube.com/watch?v=ZHpr1hXymcI |
| 21/12/2026 | Atlas Works | Rogfast, el túnel submarino más profundo — 6:45 | atlas/videos/03-rogfast-deepest-tunnel.mp4 | https://youtu.be/vVjMFWU6bOk |
| 22/12/2026 | EDG_Corsa | Robo de las joyas del Louvre (2025) — 6:27 | videos/30-las-joyas-del-louvre.mp4 | https://www.youtube.com/watch?v=ecAM028qMVQ |
| 22/12/2026 | Atlas Works | Jeddah Tower, la torre de 1 km que vuelve a crecer — 5:45 | atlas/videos/04-jeddah-tower.mp4 | https://www.youtube.com/watch?v=kWIeUhrfl8Y (subido por Windsor, cuenta 246400, programado 14:30; Composio dio 429 por cuota diaria) |
| 23/12/2026 | EDG_Corsa | Robo de Navidad en la Sparkasse de Gelsenkirchen (2025) — 6:37 | videos/31-el-robo-de-navidad.mp4 | https://www.youtube.com/watch?v=mTyYk-T7GSg (Windsor, cuenta 199851, programado 14:30) |
| 23/12/2026 | Atlas Works | Al Maktoum, el aeropuerto de 35.000 M$ de Dubái — 5:47 | atlas/videos/05-dubai-mega-airport.mp4 | https://www.youtube.com/watch?v=iZWrKKxDNGo (subido por Windsor, cuenta 246400, programado 14:30; Composio dio 429 por cuota diaria) |
| 24/12/2026 | EDG_Corsa | El gran robo del sirope de arce de Quebec (2011-2012) — 6:05 | videos/32-el-robo-del-sirope.mp4 | https://www.youtube.com/watch?v=Ew-Gs8CrANg (Windsor, cuenta 199851, programado 14:30) |
| 24/12/2026 | Atlas Works | Rogun, la presa más alta del mundo (335 m, Tayikistán) — 5:56 | atlas/videos/06-rogun-tallest-dam.mp4 | https://www.youtube.com/watch?v=KET7M-TKuyw (subido por Windsor, cuenta 246400, programado 14:30; Composio dio 429 por cuota diaria) |
| 26/12/2026 | Atlas Works | Eastern State Penitentiary, la prisión del silencio — 10:09 | atlas/videos/07-eastern-state-penitentiary.mp4 | https://www.youtube.com/watch?v=XvTNZtxzlGU (Windsor, cuenta 246400, programado 14:30) |
| 27/12/2026 | Atlas Works | La mansión Clark de 121 habitaciones y Huguette Clark — 10:22 | atlas/videos/08-clark-mansion-huguette.mp4 | https://www.youtube.com/watch?v=Qk58CPCQ5K8 (Windsor, cuenta 246400, programado 14:30) |
| 28/12/2026 | Atlas Works | Lynnewood Hall, los Widener y el Titanic — 9:35 | atlas/videos/09-lynnewood-hall-widener.mp4 | https://www.youtube.com/watch?v=2XeGpeIEVKw (Windsor, cuenta 246400, programado 14:30) |
