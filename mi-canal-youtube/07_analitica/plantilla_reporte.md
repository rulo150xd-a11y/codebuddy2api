# Plantilla de reporte de analítica

> Guardar como `07_analitica/reportes/AAAA-MM-DD.md`.

## Vídeo
| Campo | Valor |
|---|---|
| Fecha del reporte | |
| Vídeo | |
| Publicado | (fecha y hora) |
| Ventana de datos | 24 h / 48 h / 7 d |

## Números clave
| Métrica | Valor | Objetivo | Estado |
|---|---|---|---|
| Vistas | | media del canal | ✅ / ⚠️ / 🚨 |
| Impresiones | | — | |
| CTR | | ≥ 4 % (bueno ≥ 7 %) | |
| Duración media vista | | — | |
| % medio visto | | ≥ 35 % (bueno ≥ 50 %) | |
| Retención s3 | | ≥ 80 % | |
| Retención s10 | | ≥ 72 % | |
| Retención s30 | | ≥ 65 % | |
| Retención s60 | | ≥ 58 % | |
| Suscriptores ganados | | — | |
| Fuente de tráfico principal | | — | |

## Retención segundo a segundo
| Tramo | Retención | Qué pasa en el guion/escena ahí | Diagnóstico |
|---|---|---|---|
| 0-3 s | | (gancho) | |
| 3-30 s | | (promesa) | |
| Caída 1 (mm:ss) | | | |
| Caída 2 (mm:ss) | | | |
| Pico (mm:ss) | | | (qué gustó → repetir) |
| Final | | (cliffhanger/CTA) | |

## Qué funcionó
- 

## Qué corregir
| Problema | Causa probable | Corrección | Responsable | Aplicar en |
|---|---|---|---|---|
| | | | | |

## Avisos emitidos
- (copiar aquí el aviso al guionista si la retención en s3 < 80 %)

---

## Ejemplo resuelto (formato de referencia, datos ficticios)

| Métrica | Valor | Objetivo | Estado |
|---|---|---|---|
| CTR | 5,8 % | ≥ 4 % | ✅ |
| Retención s3 | 74 % | ≥ 80 % | 🚨 |
| Retención s30 | 61 % | ≥ 65 % | ⚠️ |
| % medio visto | 41 % | ≥ 35 % | ✅ |

| Tramo | Retención | Qué pasa | Diagnóstico |
|---|---|---|---|
| 0-3 s | 100 → 74 % | Plano de mar en calma 2 s antes de la primera frase | Arranque lento, sin pregunta en la cabeza del espectador |
| 2:40 | 58 → 51 % | Escena de contexto histórico larga (40 s sin dato nuevo) | Relleno |
| 6:10 | pico +4 % | Revelación del dato de Lloyd's | La gente rebobina para verlo → repetir formato "dato que desmonta el mito" |

```
🚨 AVISO AL GUIONISTA · ejemplo
Problema: retención s3 = 74 %.
Causa probable: 2 s de mar en calma antes de la voz; primera frase de 14 palabras.
Corrección: voz desde el fotograma 1, primera frase ≤ 8 palabras, primer plano con movimiento (avión, no mar).
Aplicar en: próximo guion. Verificar: s3 ≥ 80 %.
```
