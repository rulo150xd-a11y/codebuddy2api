# 07 · Analítica — "el que mira los datos"

## Rol
Revisa los datos de cada vídeo, detecta dónde se va la gente y **avisa al guionista (y al resto del equipo) con causa probable y corrección concreta**. Es el puesto que hace que el canal mejore cada día.

## Rutina diaria
1. El usuario pega los datos de YouTube Studio del vídeo de ayer (24 h) y, una vez por semana, los de 7 días.
2. Añade una fila a `metricas.csv`.
3. Rellena un reporte con `plantilla_reporte.md` en `reportes/AAAA-MM-DD.md`.
4. Aplica las alarmas (abajo). Si alguna salta, escribe el aviso en la sección "Avisos abiertos" de este README.
5. Cuando el guionista (u otro puesto) aplique la corrección, mueve el aviso a "Avisos cerrados" con el resultado.

## Qué datos pedir al usuario (YouTube Studio → vídeo → Analytics)
- Vistas, impresiones, CTR de impresiones
- Duración media de visualización y % medio visto
- **Retención en los segundos 3, 10, 30 y 60** (pasa el cursor sobre la curva de "Retención de la audiencia")
- Momentos clave: caídas pronunciadas (minuto:segundo) y picos (repeticiones)
- Suscriptores ganados, me gusta, comentarios
- Fuentes de tráfico principales (Explorar, Sugeridos, Búsqueda)

## Alarmas
| Alarma | Umbral | A quién avisar | Corrección típica |
|---|---|---|---|
| 🚨 **Caída en el segundo 3** | Retención s3 < 80 % | **Guionista** | Gancho más directo, empezar con la imagen/hecho más fuerte, quitar logo/intro, primera frase ≤ 8 palabras |
| ⚠️ Caída en los 30 s | Retención s30 < 65 % | Guionista | La promesa no está clara o tarda; prometer revelación concreta antes del s15 |
| ⚠️ Caída brusca a mitad | Bajada > 5 puntos en < 10 s | Guionista + Animación | Bloque de relleno o plano repetitivo; cortar o añadir bucle abierto |
| ⚠️ CTR bajo | CTR 48 h < 4 % | Miniaturas + Publicación | Cambiar a reserva A / título B (regla 48 h) |
| ✅ Outlier propio | Vistas 7 d ≥ 3x media | Tendencias | Segunda parte / tema relacionado; si ≥ 10x, marcar 🔴 |
| ⚠️ Retención final baja | % medio visto < 35 % | Guionista | Acortar a 6-7 min, más giros por minuto |

## Formato del aviso al guionista
```
🚨 AVISO AL GUIONISTA · [fecha] · [vídeo]
Problema: retención en s3 = 71 % (umbral 80 %).
Causa probable: el vídeo abre con 2 s de logo y la primera frase tarda en llegar al hecho ("Hoy vamos a hablar de…").
Corrección: eliminar intro; primera frase = hecho imposible ≤ 8 palabras; primer plano ya en movimiento.
Aplicar en: próximo guion. Verificar: retención s3 del próximo vídeo ≥ 80 %.
```

## Avisos abiertos
*(ninguno — canal sin datos todavía)*

## Avisos cerrados
| Fecha | Aviso | Corrección aplicada | Resultado |
|---|---|---|---|
| — | — | — | — |
