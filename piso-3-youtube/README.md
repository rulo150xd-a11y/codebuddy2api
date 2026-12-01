# 🏢 Piso 3 – YouTube · Oficina Virtual

El tercer piso de la Oficina Virtual: un equipo de **7 puestos** que produce vídeos de YouTube sin presentador en cámara, 1 al día, y hace crecer los ingresos.

## Directorio del piso

| Puesto | Subagente | Qué hace |
|---|---|---|
| 1. Tendencias | `yt-tendencias` | Busca nichos y temas con más vistas, detecta outliers 🔴 (≥10x), puntúa ideas |
| 2. Guionista | `yt-guionista` | Guiones con gancho en el primer segundo, sin relleno, con fuentes |
| 3. Voz | `yt-voz` | Pausas, énfasis, velocidad y emoción por párrafo |
| 4. Animación | `yt-animacion` | Un prompt visual único por escena, sin repetir planos |
| 5. Miniaturas | `yt-miniaturas` | 10 conceptos → 1 principal + 2 reservas + hipótesis de CTR |
| 6. Publicación | `yt-publicacion` | Título, descripción, tags, hora óptima, checklist (nunca sube nada) |
| 7. Analítica | `yt-analitica` | Retención, CTR, avisos al guionista, escenarios de ingresos |

Coordina la skill **`piso-youtube`**. Los subagentes y la skill están en `.claude/agents/` y `.claude/skills/piso-youtube/` del repositorio, así que **funcionan en cualquier sesión de Claude Code abierta en este repositorio**.

## Canales del piso

| Canal | Carpeta | Nicho | Estado |
|---|---|---|---|
| Misterios del océano | [`../mi-canal-youtube/`](../mi-canal-youtube/) | Misterios del mar | Montado + vídeo de ejemplo (Triángulo de las Bermudas) |
| **¿Qué pasaría si…?** | [`canal-que-pasaria-si/`](canal-que-pasaria-si/) | Escenarios hipotéticos con ciencia (alto volumen) | Montado + vídeo de ejemplo (asteroide en el Golfo de México) |

## Estudio de nichos
👉 [`investigacion_nichos.md`](investigacion_nichos.md): comparativa de 9 nichos (vistas, dinero por vista, dificultad, riesgo), por qué se eligió "¿Qué pasaría si…?", requisitos para cobrar y escenarios de ingresos.

## Cómo usarlo

| Dices | Pasa |
|---|---|
| `piso 3, trabaja en el vídeo de hoy del canal qué pasaría si` | Flujo completo con 2 puertas de aprobación (idea y miniatura) |
| `piso 3, trabaja en el vídeo de hoy del canal del océano` | Lo mismo para el canal del océano |
| `piso 3, busca nichos con más vistas` | `yt-tendencias` actualiza el estudio de nichos |
| `aquí tienes los datos de ayer del canal qué pasaría si: …` | `yt-analitica` hace el reporte y avisa si algo falla |
| `¿cuánto ganaría con 1 millón de vistas al mes?` | `yt-analitica` calcula escenarios |

## Tu checklist diario (por canal, 5-10 min)
1. Escribe `piso 3, trabaja en el vídeo de hoy del canal …`.
2. 🚪 Aprueba la idea (elige 1 de 3).
3. 🚪 Aprueba la miniatura (1 principal o una reserva).
4. Monta el vídeo con el guion y las escenas (mejor en lote, 2 días a la semana).
5. Sube a YouTube Studio, pega título/descripción/tags de `05_publicacion.md` y **pulsa publicar**.
6. Al día siguiente, pega los datos de 24 h.

## Reglas del piso
- Nada se sube a YouTube sin ti. Sin APIs de pago. Todo en local y en Markdown.
- **No clonamos canales.** Copiamos nichos y formatos que funcionan, nunca guiones, títulos, miniaturas, personajes ni vídeos. Es lo que mantiene el canal monetizable.
- No se prometen vistas ni ingresos: se dan escenarios con su fuente.

## Añadirlo al plugin "Oficina Virtual"
Si quieres que el Piso 3 aparezca también en tu plugin (con la Recepción turnando hacia él), sigue [`instalar-en-oficina-virtual.md`](instalar-en-oficina-virtual.md).
