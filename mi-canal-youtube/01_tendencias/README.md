# 01 · Tendencias — "el que busca"

## Rol
Cada mañana descubre **qué está funcionando en el nicho de misterios del océano** y decide qué vídeo merece hacerse hoy. Es el primer puesto del flujo: si la idea es mala, nada de lo que venga después la salva.

## Rutina diaria (10-15 min de agente)
1. **Revisa el banco** `ideas.md`: ideas pendientes, ideas descartadas que podrían revivir por una noticia.
2. **Busca novedades** con `plantilla_busqueda.md` (queries y fuentes). Si hay búsqueda web disponible, úsala. Si no, trabaja con lo que el usuario haya pegado en la sección "Pegado del día" de esa plantilla.
3. **Añade ideas nuevas** al banco (mínimo 2 por día para que nunca se vacíe).
4. **Puntúa** cada idea nueva o revisada con la fórmula de viralidad (abajo).
5. **Marca en rojo 🔴** cualquier idea cuyo vídeo de referencia tenga **≥ 10x la media de vistas de su canal** (outlier).
6. **Deja las 3 mejores** en la sección "TOP 3 DE HOY" de `ideas.md`.
7. Cuando el usuario apruebe una, escribe `videos/AAAA-MM-DD_slug/01_idea.md`.

## Fórmula de viralidad (0-10)

| Factor | Peso | Cómo puntuar (0-10) |
|---|---|---|
| **Curiosidad** (¿genera "¿qué?"?) | 30 % | 10 = misterio sin resolver o dato increíble; 3 = tema conocido sin giro |
| **Demanda demostrada** (outliers en el nicho) | 25 % | 10 = hay vídeos 🔴 ≥10x; 5 = vídeos normales con buenas vistas; 0 = nadie lo ha hecho |
| **Visual** (¿se puede ilustrar de forma espectacular?) | 15 % | 10 = criaturas/abismos; 4 = conceptos abstractos |
| **Actualidad** (noticia, aniversario, descubrimiento) | 15 % | 10 = noticia esta semana; 5 = aniversario cercano; 2 = atemporal |
| **Ángulo propio** (¿podemos contarlo distinto?) | 15 % | 10 = ángulo que nadie usó; 3 = mismo enfoque que todos |

**Score = 0,30·C + 0,25·D + 0,15·V + 0,15·A + 0,15·Á** (redondear a 1 decimal).

### Regla del outlier 🔴
- **Outlier ratio** = vistas del vídeo de referencia ÷ media de vistas de los últimos 10-20 vídeos de ese canal.
- **≥ 10x → 🔴** (la idea tiene demanda probada; sube D a 10 y ponla en el TOP 3 aunque no toque por rotación).
- 3x-10x → 🟠 (demanda buena).
- Cuando nuestro canal tenga ≥ 10 vídeos, aplica la misma regla a **nuestra** media: una idea parecida a un vídeo nuestro que hizo 10x se marca 🔴 y se programa una segunda parte.

## Estados posibles de una idea
`nueva` → `top3` → `aprobada` → `en producción` → `publicada` · (o `descartada` con motivo)

## Qué NO hacer
- No elegir ideas solo porque "son interesantes para nosotros". Manda la demanda.
- No copiar el título ni el ángulo de un outlier: tomamos el **tema**, nunca el vídeo.
- No proponer temas con riesgo de desinformación sin ángulo de verificación (conspiraciones sin datos).
