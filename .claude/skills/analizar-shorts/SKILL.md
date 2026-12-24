---
name: analizar-shorts
description: Analiza los vídeos del canal de este repositorio (canal-shorts) - visualizaciones, impresiones, clics, CTR, duración media, porcentaje visto, retención y procedencia - y dice qué cambiar. Úsala aquí cuando digan "cómo va el vídeo", "analiza el canal" o pidan estadísticas, en lugar de otras skills de análisis que trabajen con /mnt/project-files.
---

# Analizar los Shorts

1. `python3 -B canal-shorts/publicar/yt.py informe` (10 últimos), o añade carpetas o ID.
2. Cruza `mayores_caidas` con `tiempos.json` y `pelicula.js` de su carpeta: di qué se oía y se veía en ese segundo.
3. Entrega una tabla corta, el problema principal en una frase y como mucho 3 cambios para el próximo. Apunta el resultado en `canal-shorts/CANAL.md`.

Cómo leerlo en un Short:
- **Manda la retención, no el CTR.** En el feed nadie pulsa una miniatura: impresiones y clics cuentan casi solo búsqueda, inicio y canal.
- `vistas_con_interes` frente a `vistas` orienta sobre cuánta gente se queda. El dato exacto, «Visto frente a deslizado», solo está en Studio: pídeselo.
- `retencion_3s` baja: falla la primera imagen o frase. Caída a mitad: respuesta temprana o tramo sin novedad. `porcentaje_visto` por encima de 100: lo repiten.
- Con menos de 100 visualizaciones, di que son pocos datos.
- Los datos llegan con 2 o 3 días de retraso, salvo `vistas_en_directo`. No inventes cifras: lo que venga vacío, dilo.
- Umbrales y comparaciones con otros canales son orientativos, no reglas de YouTube.
- La primera vez que haya CTR, pide compararlo con Studio.
