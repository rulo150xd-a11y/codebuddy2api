# Herramientas de producción (gratis, en local)

| Script | Qué hace |
|---|---|
| `prod.py` | De `02_guion.md` + `03_escenas.md` saca: locución con voz en español (Piper, local), `subtitulos.srt`, `lista_de_cortes.csv` (cada escena con su minuto exacto) y un `montaje_provisional.mp4` con la voz y un fotograma por escena. |
| `thumbs.py` | Dibuja las miniaturas aprobadas del 1 dic con mapas reales (Natural Earth, dominio público). Sirve de base para las siguientes. |

## Uso
```bash
pip install piper-tts pillow numpy        # una vez; ffmpeg también instalado
# voz es_MX-claude-high (Piper) en herramientas/voices/
python3 prod.py ruta/02_guion.md ruta/03_escenas.md carpeta_salida "Título" "CANAL" "#color_fondo,#color_acento"
SLOW=1.13 python3 prod.py …              # más lento si el vídeo queda por debajo de 8 min
```

## Notas
- La voz sintética es un punto de partida: tu propia voz suele retener mejor.
- Los fotogramas del montaje provisional muestran el plano y el prompt de cada escena: cámbialos por la imagen o el clip real usando los tiempos de `lista_de_cortes.csv`.
- `subtitulos.srt` se sube a YouTube como subtítulos en español.
- Los MP3/MP4 no se guardan en el repositorio (pesan y el repositorio es público).
