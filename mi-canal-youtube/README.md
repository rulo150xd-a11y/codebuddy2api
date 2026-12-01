# 🌊 Oficina del canal — Misterios del océano

Una "oficina" de agentes en carpetas para producir **1 vídeo al día** (6-10 min, en español, sin salir en cámara) sobre misterios del océano. Claude actúa como jefe de oficina y cada carpeta numerada es un puesto de trabajo.

Todo es local y en Markdown. **Nada se sube a YouTube sin que tú lo hagas.**

> Este canal forma parte del **Piso 3 – YouTube** de la Oficina Virtual (ver `../piso-3-youtube/README.md`). Los 7 puestos también existen como subagentes (`yt-tendencias`, `yt-guionista`, …) en `.claude/agents/`.

---

## ✅ Tu checklist diario (5-10 minutos)

Copia esto mentalmente cada día:

1. [ ] **Abre Claude Code en esta carpeta** y escribe: `trabaja en el vídeo de hoy`. *(10 s)*
2. [ ] *(Solo si publicaste ayer)* Pega los datos de ayer de YouTube Studio: vistas, CTR, retención media y % de retención en el segundo 3 y 30. Claude los apunta y te avisa si algo falla. *(2 min)*
3. [ ] **🚪 Aprueba la idea:** Claude te enseña las 3 mejores. Responde con el número (o "decide tú"). *(1 min)*
4. [ ] **🚪 Aprueba la miniatura:** Claude te enseña la principal y 2 reservas. Responde "sí" o elige otra. *(1 min)*
5. [ ] **Revisa el título y la hora** que te propone en `05_publicacion.md`. *(1 min)*
6. [ ] **Sube el vídeo** montado a YouTube Studio, pega título/descripción/tags de `05_publicacion.md`, sube la miniatura (y las 2 reservas en "Probar y comparar" si lo tienes). *(3 min)*
7. [ ] **Programa o pulsa publicar** a la hora indicada. *(10 s)*

> El montaje (voz + imágenes + edición) es la parte que no se puede hacer solo con Markdown. Ver "Producción del vídeo" abajo para hacerlo en lote 1-2 veces por semana y no tener que montar cada día.

---

## 🚀 Primer día (puesta en marcha, una sola vez)

1. Lee `00_config/canal.md` y ajusta el nombre del canal si no te convence el provisional.
2. Revisa `00_config/calendario.md` (hora de publicación por defecto: **14:00 CDMX / 21:00 Madrid**).
3. Abre el ejemplo completo en `videos/2026-12-01_ejemplo/` para ver cómo queda un vídeo de principio a fin.
4. Produce ese vídeo de ejemplo (voz + escenas + montaje) como prueba de flujo.
5. A partir de ahí, cada día: `trabaja en el vídeo de hoy`.

---

## 🏢 Los puestos de la oficina

| # | Puesto | Qué hace | Archivo que entrega |
|---|---|---|---|
| 00 | Configuración | Reglas del canal, calendario, checklist | — |
| 01 | Tendencias | Busca qué funciona en el nicho, puntúa 0-10, marca 🔴 outliers | `01_idea.md` |
| 02 | Guionista | Gancho en el primer segundo, frases cortas, sin relleno | `02_guion.md` |
| 03 | Voz | Pausas, énfasis y velocidad por párrafo | marcas dentro de `02_guion.md` |
| 04 | Animación | Un prompt visual único por escena, sin repetir planos | `03_escenas.md` |
| 05 | Miniaturas | 10 conceptos → 1 principal + 2 reservas + hipótesis CTR | `04_miniaturas.md` |
| 06 | Publicación | Título, descripción, tags, hora óptima, checklist | `05_publicacion.md` |
| 07 | Analítica | Retención segundo a segundo, CTR, avisos al guionista | `metricas.csv` + reportes |

Cada vídeo vive en su carpeta: `videos/AAAA-MM-DD_tema/` con los 5 archivos.

```
mi-canal-youtube/
├── CLAUDE.md                  ← instrucciones permanentes del jefe de oficina
├── README.md                  ← este archivo
├── 00_config/                 ← canal, calendario, checklist de publicación
├── 01_tendencias/             ← banco de ideas y búsqueda diaria
├── 02_guiones/                ← plantilla + índice de guiones
├── 03_voz/                    ← plantilla de locución
├── 04_animacion/              ← plantilla de escena + índice de escenas
├── 05_miniaturas/             ← reglas + registro A/B
├── 06_publicacion/            ← títulos, descripción, tags
├── 07_analitica/              ← reporte + metricas.csv
└── videos/AAAA-MM-DD_tema/    ← un vídeo completo por carpeta
```

---

## 🎬 Producción del vídeo (herramientas gratuitas)

| Paso | Herramienta gratuita recomendada | Notas |
|---|---|---|
| Voz en off | **Tu propia voz** (micro USB + Audacity) o **Piper TTS** (local, open source, voces en español) | Sigue las marcas del guion. Exporta WAV 48 kHz. |
| Imágenes/vídeo IA | **ComfyUI / Stable Diffusion** en local (si tienes GPU) | Usa los prompts de `03_escenas.md` tal cual. |
| Imágenes reales | **NOAA Ocean Exploration**, **NASA**, **Wikimedia Commons**, **Pexels**, **Pixabay** | Revisa la licencia de cada archivo; NOAA y NASA suelen ser dominio público. Anota créditos en la descripción. |
| Montaje | **DaVinci Resolve** (gratis) o **Shotcut** | Zoom lento (Ken Burns) en imágenes fijas, cortes cada 6-15 s. |
| Música | **Biblioteca de audio de YouTube Studio** | Libre de derechos para YouTube. |
| Miniatura | **GIMP** o **Photopea** (web gratuita) | 1280×720, < 2 MB. |

**Truco de sostenibilidad:** produce en lote. Lunes: guiones y escenas de 7 vídeos (`prepara la semana`). Martes y jueves: grabar voces y montar. Así siempre tienes 3-5 vídeos de colchón.

---

## 🔒 Reglas de seguridad

- Sin APIs de pago. Sin subidas automáticas. Tú pulsas publicar.
- Si una imagen IA parece real, activa "contenido alterado o sintético" al subir (Claude te lo recordará en `05_publicacion.md`).
- Cada dato del guion lleva fuente. Las leyendas se cuentan como leyendas.

## 💬 Comandos útiles para Claude

| Dices | Claude hace |
|---|---|
| `trabaja en el vídeo de hoy` | Flujo completo con 2 puertas de aprobación |
| `hazlo todo y pregúntame al final` | Flujo completo con una sola pregunta al final |
| `dame ideas` | Solo tendencias + top 3 |
| `aquí tienes los datos de ayer: …` | Analítica + avisos al guionista |
| `prepara la semana` | 7 vídeos preparados en lote |
| `resultado del test de miniaturas: …` | Actualiza el registro A/B y saca conclusiones |
