# 04 · Animación — "el que pone imágenes"

## Rol
Convierte el guion en una lista de escenas con un **prompt visual único** para cada una, listo para pegar en un generador de imágenes/vídeo local (ComfyUI / Stable Diffusion) o para buscar material de archivo libre.

## Regla principal: prohibido repetir plano
Dentro de un mismo vídeo **no puede haber dos escenas con el mismo plano**. Un plano se define por la combinación:

> **tipo de plano** (gran plano general, plano general, plano medio, primer plano, plano detalle, cenital, contrapicado, subjetivo, mapa/infografía, archivo) **+ sujeto principal + ángulo/movimiento de cámara**

Se puede repetir el sujeto (p. ej. el avión) si cambia el tipo de plano y el ángulo. Se puede repetir el tipo de plano si cambia el sujeto. Al final de cada `03_escenas.md` va un **registro de planos** que demuestra que no hay duplicados.

## Rutina por vídeo
1. Divide el guion en escenas de 6-15 s (≈ 1 escena por cada 15-35 palabras).
2. Para cada escena: tiempo, frase del guion, tipo de plano, movimiento, prompt, prompt negativo, fuente alternativa (material real).
3. Mantén una **biblia visual** al principio (paleta, estilo, luz) para que todo el vídeo sea coherente.
4. Alterna ritmo: planos amplios para contexto, detalles para tensión, mapas/infografías para datos.
5. Marca `⚠️ SINTÉTICO REALISTA` si la imagen puede confundirse con una foto real de un hecho real.
6. Rellena el registro de planos y comprueba que no hay duplicados.

## Estilo visual del canal (por defecto)
- **Paleta:** azules profundos (#0a1a2f, #12355b), turquesa bioluminiscente (#2de2e6), acentos ámbar para peligro (#ffb000).
- **Luz:** haces de luz desde la superficie, partículas en suspensión, mucha sombra.
- **Estilo:** cinematográfico, semi-realista, grano de película ligero, relación 16:9.
- **Movimiento en montaje:** zoom lento (Ken Burns) del 100 % al 110 % en 6-10 s sobre imágenes fijas; paneo lateral en planos generales.

## Fuentes de material real (gratuitas)
NOAA Ocean Exploration, NOAA Photo Library, NASA Image and Video Library, Wikimedia Commons, Naval History and Heritage Command (fotos históricas de la Marina de EE. UU., en su mayoría de dominio público), Pexels, Pixabay. Anota siempre el crédito para la descripción.

## Índice de escenas
El archivo definitivo de cada vídeo está en `videos/AAAA-MM-DD_slug/03_escenas.md`. En `escenas/` se guarda una ficha resumen por vídeo.
