# Generador de Shorts: crímenes e historias reales

Canal de YouTube del usuario. Nicho: **crímenes e historias reales** (atracos, golpes, estafas, misterios), contados en Shorts verticales de 40–60 s con animación de dibujos 2D (personajes redondos con contorno grueso, fondos de colores cálidos, subtítulos grandes palabra a palabra) y voz Kokoro "em_alex" (elegida por el usuario: más animada y natural que la anterior).

## Reglas de contenido
- **Solo hechos comprobados.** Antes de escribir, busca el caso en al menos 2 fuentes fiables y usa solo datos en los que coincidan (fechas, cifras, nombres). Si un dato no está claro, no lo pongas.
- **Preferir casos sin muertes ni violencia gráfica**: atracos, estafas, robos de arte, fugas, misterios. Nada de gore ni detalles morbosos. Respeto a las víctimas.
- **Cuidado con los anacronismos** en los dibujos (nada de móviles en 1913, ni la pirámide del Louvre en 1911...).
- **No repetir casos**: mira `casos-hechos.md` y añade los nuevos al terminar.
- Cada vídeo distinto: varía el gancho, los escenarios y las escenas. Nada de plantilla repetida (política de "contenido no auténtico" de YouTube).
- Estructura que funciona: gancho fuerte en la 1.ª frase (cifra + giro) → contexto (lugar y fecha) → cómo lo hicieron → giro/error → desenlace → pregunta final para comentarios.

## Cómo se hace un vídeo
1. Instala dependencias: `pip install --break-system-packages kokoro-onnx cairocffi soundfile`
2. Descarga la voz Kokoro (una vez por sesión, ~350 MB), desde esta carpeta `generador/`:
   ```
   mkdir -p modelo && for f in kokoro-v1.0.onnx voices-v1.0.bin; do curl -sL -o modelo/$f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done
   ```
   `motor/voz.py` ya usa la voz `em_alex` con ritmo variable, pausas dramáticas y tratamiento de locutor. No la cambies. Para dar más intención: usa "..." antes de los giros, "¡...!" y preguntas; opcionalmente, una línea de `LINEAS` puede llevar un tercer valor con la velocidad (1.0 lenta – 1.2 rápida).
3. Crea una carpeta de trabajo nueva (p. ej. `/home/claude/trabajo/NOMBRE`) con dos archivos, copiando el estilo de `ejemplos/v2..v5`:
   - `guion.py`: `LINEAS` = lista de (clave_escena, texto hablado con números en letras), ~11–12 líneas, total 40–58 s. `SUBS` = misma frase con cifras para los subtítulos (solo para las que llevan números).
   - `escenas.py`: `from extra import *` y una función por clave `def clave(c, t, L)`, más el diccionario `SCENES`. Primitivas disponibles en `motor/render.py` y `motor/extra.py` (person, interior, exterior, vault, night_sky, building, street, plane_outside, parachute, forest, river, wall, frame, monalisa, money, moneybag, diamond, label_box, burst, flag, qmark, police_car, bars...). Tipos de personaje en `KINDS` (medico, traje, poli, falsopoli, guardia, joyero, italiano, pintor, nino, r1–r4). Puedes añadir primitivas nuevas en `extra.py` si hacen falta.
4. Voz + fotogramas de prueba: `cd CARPETA && python3 -W ignore RUTA/motor/voz.py && python3 RUTA/motor/render.py stills`, luego junta los PNG de `out/still_*` en una tira y **míralos** (Read). Corrige textos que se salen, solapes y anacronismos.
5. Render completo: `RUTA/motor/build.sh CARPETA nombre-del-video SEMILLA` (semilla 0–4 cambia la música). Sale `CARPETA/out/nombre-del-video.mp4`. Comprueba 2–3 fotogramas del mp4 final.
6. Copia el mp4 a `videos/NN-nombre.mp4` (siguiente número libre), haz commit y `git -c push.negotiate=true push origin HEAD`. Comprueba que `https://raw.githubusercontent.com/tradecorujo-del/videos-canal/main/videos/NN-nombre.mp4` devuelve 200.
7. Publica con Windsor.ai: conector `youtube`, cuenta `199851`, acción `upload_video` con `video_url` (el enlace raw), `title` (≤100 caracteres, gancho + emoji + #shorts), `description` (2–3 frases + hashtags), `tags`, `privacy_status: "public"`, `made_for_kids: false`, `category_id: "27"`.
8. Añade el caso a `casos-hechos.md` con el enlace de YouTube y haz commit + push.

Si una subida falla por límite diario de Windsor.ai, no reintentes en bucle: deja el vídeo en `videos/`, apúntalo en `casos-hechos.md` como "pendiente de subir" y avisa en el resumen final.
