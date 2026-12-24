# Estilo: el teatrillo de papel

Todo está hecho de papel recortado, con fibra, canto y sombra, y se mueve a 12 poses por segundo, como un stop-motion.

## Por qué este

Se vieron los 132 estilos de [explainer-video](https://github.com/doorlessai/explainer-video) y se probaron seis en vertical:

| Estilo | Veredicto |
|---|---|
| **Collage de papel** (`schooloflife-vintage-collage`) | **Elegido.** Humor serio, personajes que actúan y cualquier objeto sale de cuatro recortes |
| Cuento recortado (`teded-editorial-cutout`) | Precioso, pero demasiado dulce y con mucho dibujo por vídeo |
| Caso ilustrado (`kento-bento-blueprint`) | Bueno para robos; avisa de que hay truco y mata la sorpresa |
| Garabato de oficina (`casually-minimal-doodle`) | Gracioso, pero muy visto |
| Muñecos históricos (`oversimplified-history-stage`) | Recuerda demasiado a otro canal |
| Historia ilustrada (`illustrated-civilization-story`) | Solo encaja con historia antigua |

Los demás son sobre todo mapas, 3D, datos, ciencia o producto: explican cosas, no cuentan enredos entre personas.

Del original quedan la fibra y el recorte irregular. Personajes, paleta, escenas y reglas son nuestros.

## Las reglas que lo hacen nuestro

1. **El naranja es el truco.** `#FF5A1F` solo aparece en lo que forma parte del engaño. En «La cabra», el señor lleva los dedos manchados desde el primer fotograma. No se dice nunca: que lo descubra quien vuelva a verlo.
2. **El engañado es siempre el mismo.** Bigote gris, párpados caídos y cara de lunes. Cambia de oficio y de gorra, nunca de cara.
3. **Nadie sabe que hace gracia.** Caras serias. El chiste está en la situación.
4. **La primera imagen se entiende sin sonido** y la última la repite con un cambio.
5. **Cada frase cambia el plano**, y las cosas aparecen justo cuando se nombran.

## Paleta

Pared rosa `#DDB7A6`, petróleo `#1F5B5A` (el engañado), vino `#7F3546`, lila `#B7A2CC`, oliva `#7C7F4B`, ocre `#CDB06B`, papel `#FFF8EA`, tinta `#241F20`. El ocre nunca debe acercarse al naranja.

Subtítulos en tiras de papel, de una a cuatro palabras, con la letra Londrina Solid. Van por encima de los botones de YouTube.

## La voz

[VoxCPM2](https://huggingface.co/openbmb/VoxCPM2), licencia Apache 2.0: permite uso comercial. El timbre está inventado con una descripción, no copia a nadie, y se guarda en `produccion/voz/vigilante.wav` para que sea siempre el mismo.

Los cuatro modelos dijeron el mismo texto. Un programa comprobó si se entendía, si sonaba la «c» de «cinco» como en España y cuánto variaba el tono:

| Voz | «c» de España | Naturalidad (automática, sobre 5) | Variación del tono |
|---|---|---:|---:|
| **VoxCPM2** | Sí | 3,38 | 4,0 |
| Qwen3-TTS, voz A y B | No | 3,44 y 3,49 | 2,7 y 3,7 |
| Chatterbox España con timbre de Qwen B | Sí | 3,46 | 2,6 |
| Chatterbox España, voz de fábrica | Sí | 3,03 | 5,6 |

Las notas son casi iguales y las pone un programa: **el oído decide**. OmniVoice y Fish Audio se descartaron porque su licencia no es libre para uso comercial.

## Hacer otro Short

1. Copia `produccion/01-cabra/` y cambia `escenas.json` (frases, tono y efectos) y `escenas.js` (dibujos).
2. `python produccion/pruebas.py carpeta` da tiempos provisionales para revisar los dibujos sin voz.
3. `python produccion/grabar.py carpeta 2` graba dos tomas de cada frase. Tarda unos 45 segundos por toma.
4. `python produccion/montar.py carpeta` elige tomas, sincroniza, pone sonido y saca el vídeo.
5. Mira un fotograma de cada escena antes de darlo por bueno.
