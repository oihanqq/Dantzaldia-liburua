# Estilo: mundos imposibles

Mundos 3D de colores imposibles que se atraviesan en un solo viaje: la cámara no para nunca y cada pocos segundos entras en un lugar que no existe. Todo se construye con código nuestro: ni plantillas, ni imágenes de archivo, ni generadores de vídeo.

El primer estilo, papel recortado («La cabra»), quedó **descartado el 24 de diciembre de 2026**: común y sin gancho. No volver a él.

## Las reglas

1. **La primera imagen ya es imposible.** Algo gigante está pasando desde el fotograma uno: una ballena saltando hacia el sol. Sin presentación.
2. **La primera frase dice exactamente eso**, y el golpe llega antes del segundo 3.
3. **Un mundo nuevo cada 3-6 segundos**, unido por movimiento: túneles, bocas, destellos. Nunca un corte seco, salvo para asustar.
4. **Siempre está Chispa**, la criatura blanca de orejas largas y bufanda naranja. Cuenta la historia en primera persona y en presente. Da la escala: ella pequeña, lo demás colosal.
5. **Lo bonito esconde algo.** El final cambia lo que creías haber visto y obliga a verlo otra vez.
6. **Nadie explica el giro.** Se ve y se corta.
7. **De 30 a 40 segundos** y unas 90 palabras.

## Lo que está funcionando ahora (24 de diciembre de 2026)

- Un cuento en español de una criatura que se lleva a alguien de una fila cada mañana hizo [2 millones](https://www.youtube.com/shorts/P6r0ipb_Pvw), 7 veces lo normal en su canal. Engancha con una regla rara dicha en la primera frase y se paga al final.
- Un deseo de cumpleaños que se cumple mal hizo [3,1 millones](https://www.youtube.com/shorts/cIy0ta3irQk) en un canal de 19.000 suscriptores.
- En Instagram y TikTok, lo que más se repite entre los que disparan su media: criatura rara o tamaño imposible en el primer segundo, sin presentación.
- Lo que no copiamos: las novelas de frutas. Están por todas partes.

## Los cinco primeros

| Carpeta | Primer segundo | Giro | ¿Existe ya? |
|---|---|---|---|
| `01-sol` | Una ballena se come el sol | Lo estaba escondiendo | Nada parecido en 15 resultados |
| `02-garra` | Una garra baja del cielo | Somos peluches, y está trucada | La búsqueda no dio resultados |
| `03-mar` | El mar se levanta y anda | Cogía carrerilla | Nada parecido en 10 resultados |
| `04-luna` | Un ojo mira desde dentro de la luna | Lo que pisamos también se agrieta | Nada parecido en 15 resultados; que la luna sea un huevo ya salió en Doctor Who (2014) |
| `05-gigante` | «No le quites ojo al gigante rosa» | Te mueves tú, dentro de una boca | Hay varios de «no parpadees, se acerca», de terror; ninguno de los vistos anuncia este giro |

Son búsquedas cortas en YouTube en español: no prueban que no exista.

## Cómo se ve

- Gelatina, caramelo y cristal: formas redondas que respiran, brillo propio y reflejos de nácar.
- Colores al máximo, pero cada mundo con su pareja: atardecer magenta y naranja, noche azul y violeta, cueva turquesa y fucsia.
- Caras sencillas en cosas que no deberían tenerla: lunas, soles.
- Subtítulos de caramelo, de una a cuatro palabras; la que suena salta y se vuelve dorada. Letra Fredoka.

## La voz

[VoxCPM2](https://huggingface.co/openbmb/VoxCPM2), licencia Apache 2.0 (permite uso comercial). Timbre inventado, no copia a nadie: `mundos/voz/narradora.wav`. Se probaron tres para este estilo y ganó la más natural según un programa, que además pronuncia la «z» de España. **El oído decide**.

## Hacer otro Short

1. Copia `mundos/02-garra/`. En `escenas.json` van las frases y el tono; en `pelicula.js`, el viaje de cámara, atado a las palabras.
2. Mundos disponibles: `cielo`, `tunel`, `lunas`, `ojo` (del 01); `garra`, `maquina` (02); `mar` (03); `luna`, `planeta` (04); `prado`, `boca` (05). **Cada Short estrena al menos dos ambientes.** Un mundo nuevo solo necesita `mapa`, `cielo` y `piel`: la cámara, la luz, la niebla y Chispa salen de `cabeza.glsl` y `marco.glsl`. La primera línea de `pelicula.js` dice cuáles usa: `// mundos: garra maquina`.
3. `node mundos/rodar.js carpeta tiempos.json .35 hoja salida.jpg 0,1,2` saca una hoja con esos segundos. Itera aquí: es rápido.
4. `python produccion/grabar.py mundos/carpeta 3` graba tres tomas por frase (unos 10 minutos). `python mundos/montar.py mundos/carpeta voz` elige y sincroniza; en `escenas.json`, `toma` y `pausa` corrigen a mano.
5. `python mundos/montar.py mundos/carpeta video` rueda el final a 1080×1920 y 30 fps (unos 20 minutos). La música y los efectos de cada historia están en su `sonido.json`: armonía por escena y golpes atados a palabras, como `"baja:lleva-0.25"`.
