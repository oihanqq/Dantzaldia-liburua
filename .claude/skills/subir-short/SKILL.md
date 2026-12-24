---
name: subir-short
description: Sube y programa en YouTube los vídeos de este repositorio (canal-shorts) con todo puesto - título, descripción, etiquetas, miniatura, casilla de IA, promoción, público infantil, idioma, subtítulos y listas. Úsala aquí cuando digan "súbelo", "sube el vídeo", "prográmalo" o "publica", en lugar de otras skills de subida que trabajen con /mnt/project-files.
---

# Subir un Short

Herramienta: `python3 -B canal-shorts/publicar/yt.py` (API oficial, gratis; no uses vidIQ ni otros servicios). Guía y claves: `canal-shorts/publicar/LEEME.md`.
El repositorio es **público**: nunca guardes claves en él ni repitas sus valores.

1. **Ficha.** Cada vídeo lleva `subida.json` en su carpeta (modelo: `canal-shorts/mundos/01-sol/`). Si falta, créala con el guion:
   título de menos de 60 caracteres que no destripe el final, descripción de 2-3 frases, 3 hashtags como mucho, unas 10 etiquetas y un primer comentario que invite a responder.
   Los subtítulos salen solos de `tiempos.json`. Lo fijo del canal está en `canal.json`. La descripción dice que es un cuento o cita la fuente si es real.
   Miniatura vertical sin subtítulos: `node canal-shorts/mundos/rodar.js CARPETA CARPETA/tiempos.json 1 foto CARPETA/miniatura.jpg SEGUNDO`. Mírala antes de usarla.
   Si hay patrocinio o producto pagado, `promocion_pagada` va en `true`; si dudas, pregunta.
2. **Comprueba:** `conexion` y `ficha CARPETA`. Si el canal no coincide o faltan claves, para y dilo. No cambies `canal.json` sin que el usuario confirme el canal por su nombre.
3. **Fecha:** la que diga, en hora de España. Si no dice, `hueco CARPETA`: respeta la `hora` de su ficha y las cinco horas del canal.
4. **Un único sí.** Enseña en un mensaje corto: canal, título, descripción, miniatura, fecha, IA, promoción, público infantil, idioma, subtítulos, listas y primer comentario. Sube solo después del sí; ese sí cubre también el comentario.
5. **Sube:** `subir CARPETA AAAA-MM-DDTHH:MM` con el tiempo máximo del comando. Si se corta, repite el mismo comando: sigue por donde iba. Si el vídeo ya está y falta algo, `completar CARPETA`.
   Con alguna ✗, arréglalo o dilo. Guarda `subido.json` en git.
6. **Al publicarse:** programa un aviso 10 minutos después de la hora; entonces `comprobar` y `comentario`.
7. **Respuesta:** enlace, fecha y lo que queda a mano: fijar el comentario y, si quiere, el vídeo relacionado.

**Nunca pruebes contra el canal real.** Abrir una subida ya crea un vídeo vacío, aunque no se envíe el archivo. Para probar, `publicar/pruebas.py`, que usa un YouTube simulado.
