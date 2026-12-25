# Atlas Works: documentales de edificios históricos

Formato inspirado en Old Money Allure, Lost British Cities, Solitary Redemption, MegaBuilds y Old Money Dynasty: gancho con cifra y lugar sin saludo, giro, "this is the story of", capítulos con fecha, objeto que vuelve al final y pregunta de dos opciones. Fotos reales de archivo (dominio público, Biblioteca del Congreso), sin imágenes de IA.

Flujo: `s.txt` (guion) → `sc.json` → voz Liam por escena en `tts/` → `loc.txt` + `get.py` (fotos LoC) → `shots.txt` + `mk.py` → `eng.py <v> 0 2` y `1 2` → `mix.py <v> final` → `qa.sh <v>`.
Descartados por el usuario (solo guion, sin voz completa): `palace` (Crystal Palace) y `citi` (Citicorp Center).
