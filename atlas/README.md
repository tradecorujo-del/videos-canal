# Atlas Works (canal de megaingeniería, inglés)

Canal: Atlas Works (UCNLgMhnY9fdivmEhq32OWyA). Conexión de subida: Composio YouTube, cuenta `youtube_social-domoid` (la otra, `youtube_strad-wraf`, es EDG_Corsa).

Flujo usado (20/12/2026):
1. Guion en `vN_tema/script.md` (escenas: `IMG:` prompts + `TEXT:` narración). Fórmula: escena con fecha/lugar, 3 preguntas, número ancla, CTA corto, giro prometido a mitad, vuelta al número, pregunta final para comentarios.
2. Voz: ElevenLabs Liam `TX3LPaxmHKxFdv7VOQHJ` (multilingual v2, stability 0.4, similarity 0.8, style 0.3, seed 42), una llamada por escena desde el workbench de Composio.
3. Imágenes: MiniMax image-01 16:9 (~1 imagen cada 5 s), máx. ~4 llamadas en paralelo (límite por minuto).
4. `render.py vN_tema` (Ken Burns + fundidos + cifras de `overlays.json`) y `assemble.py vN_tema` (narración + música ambiente generada).
5. Final: x264 crf 23, maxrate 2600k, loudnorm -15 LUFS → ~90 MB (cabe en GitHub).
6. Subida: workbench descarga el raw por SHA → `upload_local_file` → `YOUTUBE_MULTIPART_UPLOAD_VIDEO` (categoría 28, privado). Miniatura propia requiere canal verificado.

Vídeos: 01 Huajiang (https://youtu.be/0iV3s8PIt3E), 02 The Line (https://youtu.be/RCvLQR-5R1Q), subidos en privado.
03 Rogfast (https://youtu.be/vVjMFWU6bOk), público 21/12/2026. Desde el 21/12 el flujo diario está en ../largos/INSTRUCCIONES.md.
04 Jeddah Tower (https://www.youtube.com/watch?v=kWIeUhrfl8Y), subido por Windsor (cuenta 246400) y programado 22/12/2026 14:30.
05 Dubai Al Maktoum airport (https://www.youtube.com/watch?v=iZWrKKxDNGo), subido por Windsor (cuenta 246400) y programado 23/12/2026 14:30.
06 Rogun Dam, Tajikistan (https://www.youtube.com/watch?v=KET7M-TKuyw), subido por Windsor (cuenta 246400) y programado 24/12/2026 14:30.
07 Eastern State Penitentiary (https://www.youtube.com/watch?v=XvTNZtxzlGU), Windsor (246400), programado 26/12/2026 14:30.
08 Mansión Clark / Huguette (https://www.youtube.com/watch?v=Qk58CPCQ5K8), Windsor (246400), programado 27/12/2026 14:30.
09 Lynnewood Hall / Widener (https://www.youtube.com/watch?v=2XeGpeIEVKw), Windsor (246400), programado 28/12/2026 14:30.
Los tres con el formato de atlas/historia/README.md. Miniaturas en atlas/miniaturas (hay que ponerlas a mano hasta verificar el canal).
