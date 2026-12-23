---
name: palabras
description: Elige y agrupa palabras clave de forma automática o desde el CSV del Planificador de Google. Úsala tras confirmar la viabilidad.
---

1. Consigue datos reales:
   - Con acceso Basic: `ads.py zonas CIUDAD` para el ID y `ads.py ideas "búsqueda 1,búsqueda 2" --zona ID`.
   - Con acceso Explorer (o si Google rechaza la petición): pide el CSV de Herramientas > Planificador de palabras clave, filtrado por zona y en español.
   Nunca inventes volúmenes ni precios.
2. Quita: empleo, formación, bricolaje, materiales, competidores, zonas y servicios que no ofrece.
3. Puntúa la intención: 3 = contratar ya («empresa», «presupuesto», «urgente», servicio + ciudad); 2 = comparar; 1 = informarse. Usa solo 3 al principio.
4. Agrupa por intención. Si dos búsquedas merecen el mismo anuncio y la misma página, van juntas.
5. Descarta grupos sin volumen. Empieza con 1-3 grupos.
6. Guarda `palabras.csv` (grupo; palabra; tipo; búsquedas; CPC; intención) y enséñalo para aprobar.
