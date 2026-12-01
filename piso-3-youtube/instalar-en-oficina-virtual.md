# Cómo añadir el Piso 3 a tu plugin "Oficina Virtual"

El plugin `oficina-virtual` (Recepción, Piso 1 y Piso 2) es un plugin de tu cuenta, no de este repositorio, así que no puedo modificarlo desde aquí. Mientras tanto, **el Piso 3 ya funciona en cualquier sesión abierta en este repositorio** (subagentes y skill en `.claude/`).

Para tenerlo dentro del plugin, en todas partes:

## 1. Copiar los archivos al plugin
En la carpeta del plugin (la del repositorio o marketplace donde mantienes `oficina-virtual`):
- Copia los 7 archivos de `.claude/agents/yt-*.md` a `oficina-virtual/agents/`.
- Copia `.claude/skills/piso-youtube/` a `oficina-virtual/skills/piso-youtube/`.

## 2. Añadir el piso al directorio de la Recepción
En `oficina-virtual/skills/recepcion/SKILL.md`, debajo de la tabla del Piso 2, añade:

```markdown
**Piso 3 – YouTube** (coordina la skill `piso-youtube`)
| Trabajador (subagente) | Función |
|---|---|
| `yt-tendencias` | Nichos y temas con más vistas, outliers, puntuación de ideas |
| `yt-guionista` | Guiones con gancho en el primer segundo y fuentes |
| `yt-voz` | Marcas de locución: pausas, énfasis, velocidad |
| `yt-animacion` | Escenas con prompt visual único, sin repetir planos |
| `yt-miniaturas` | 10 conceptos, principal + 2 reservas, tests A/B |
| `yt-publicacion` | Título, descripción, tags, hora óptima, checklist |
| `yt-analitica` | Retención, CTR, avisos al guionista, ingresos |
```

Y en "Cómo turnar", punto 3, añade `piso-youtube` a la lista de skills coordinadoras.

## 3. Actualizar el README y la versión del plugin
- En `oficina-virtual/README.md`, en "Pisos", añade:
  `**Piso 3 – YouTube** · Tendencias · Guionista · Voz · Animación · Miniaturas · Publicación · Analítica`
- En `oficina-virtual/.claude-plugin/plugin.json`: sube `version` (p. ej. a `0.3.0`), añade "Piso 3 YouTube" a la descripción y `"youtube"` a `keywords`.

## 4. Recargar
Reinstala o actualiza el plugin en Claude Code. Comprueba que escribir "oficina, quiero hacer un vídeo de YouTube" te turna al Piso 3.

> Si quieres, dime dónde está el repositorio del plugin y lo hago yo (lo añado a la sesión y aplico estos cambios).
