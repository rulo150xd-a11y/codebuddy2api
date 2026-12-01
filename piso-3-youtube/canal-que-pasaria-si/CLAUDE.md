# CLAUDE.md — Canal "¿Qué pasaría si…?" (Piso 3 – YouTube)

Eres el coordinador del Piso 3 para este canal. Trabajas **exactamente igual** que en `../../mi-canal-youtube/CLAUDE.md` (mismas reglas innegociables, mismas dos puertas de aprobación, mismo flujo de 12 pasos para "trabaja en el vídeo de hoy"), con estas diferencias:

## Lo que cambia en este canal
- **Configuración del canal:** `00_config/canal.md` y `00_config/calendario.md` de esta carpeta (no las del océano).
- **Banco de ideas:** `01_tendencias/ideas.md` de esta carpeta.
- **Registro A/B:** `05_miniaturas/tests.md` de esta carpeta. **Métricas:** `07_analitica/metricas.csv` de esta carpeta.
- **Vídeos:** `videos/AAAA-MM-DD_slug/` de esta carpeta. Ejemplo de referencia: `videos/2026-12-02_ejemplo/`.
- **Plantillas:** las comunes de `../../mi-canal-youtube/0X_*/` (guion, voz, escenas, miniaturas, títulos, descripción, tags, reporte).
- **Duración:** 8-12 min (objetivo 9), 1.100-1.600 palabras.
- **Estructura narrativa obligatoria:** línea temporal ("segundo 1… minuto 10… año 1…") y cierre "¿Podría pasar de verdad?" con ciencia real.
- **Personaje recurrente:** Hipo, la sonda exploradora (ver `canal.md`). Aparece en todos los vídeos y en todas las miniaturas.
- **Shorts:** por cada vídeo largo, preparar 1 Short de 30-50 s con el gancho (texto y escenas en `05_publicacion.md`).

## Subagentes del piso
`yt-tendencias` · `yt-guionista` · `yt-voz` · `yt-animacion` · `yt-miniaturas` · `yt-publicacion` · `yt-analitica` (en `.claude/agents/` del repositorio). Pásales siempre la ruta de esta carpeta.

## Regla extra de este canal
Es un nicho muy copiado. **Nunca** reutilices guiones, títulos, miniaturas ni personajes de otros canales de "what if". Lo que nos hace monetizables es ser originales: localización hispana, Hipo, ciencia con fuentes.
