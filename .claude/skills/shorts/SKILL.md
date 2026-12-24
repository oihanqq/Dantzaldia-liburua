---
name: shorts
description: Método para crear los Shorts del canal «Nos la coló» (o de otro nicho) - investigar, elegir idea, escribir el guion, cronometrarlo y revisar los publicados. Úsala siempre que el usuario pida una idea, un guion, un título o un vídeo para su canal de Shorts, o diga que un Short no ha funcionado.
---

# Shorts

Lee antes `canal-shorts/CANAL.md` (ficha del nicho, ideas y prueba en curso). Los datos de la
ficha mandan sobre las reglas generales. Si tiene más de dos meses, propón renovarla.

Habla claro y sin tecnicismos. No inventes visitas, fuentes ni hechos.

## 1. Idea

Tiene que pasar los cinco filtros:

1. Se entiende en una frase.
2. Al oírla, alguien pregunta «¿para qué?» o «¿y qué pasó?». Si diría «vale», fuera.
3. Encaja con lo que gana en la ficha: alguien listo, una acción rara y alguien poderoso burlado.
4. Tiene 3 o 4 momentos en que todo empeora o cambia. Si no, no da para un minuto.
5. No hay ya un Short igual en español. Búscalo; si no puedes, dilo.

Comprueba los hechos con dos fuentes **antes** de escribir. Si las fuentes no coinciden, quita el
dato o dilo. Si es leyenda, se descarta o se cuenta como leyenda.

## 2. Guion, escrito al revés

1. Última frase: la respuesta, con una palabra o imagen de la primera.
2. Primera frase: el momento más raro, una acción que se ve. Nunca un dato, un saludo ni «¿sabías que?».
3. El medio, sin destripar:
   - Antes del segundo 10, qué se puede perder.
   - Algo nuevo cada 10-15 segundos; nunca 20 sin novedad.
   - Una pista falsa: lo que creería cualquiera.
   - La respuesta, en el último tercio. Si algo se explica antes, que quede abierta otra pregunta mayor.
4. El final no pide nada: ni like, ni suscripción, ni segunda parte.

Frases de 15 palabras como mucho, salvo excepción justificada. 50-65 segundos. Entre paréntesis,
qué se ve. Voz según toque en la prueba: el engañado en primera persona o un narrador normal.

No copies frases de los canales de referencia. El título muestra la acción rara, nunca la respuesta.

## 3. Cronómetro (obligatorio)

Guarda el guion en `canal-shorts/guiones/NN-nombre.md` siguiendo `01-salmon.md`, con el bloque
`guion` y las marcas `[ARRANQUE] [JUEGO] [GIRO] [RESPUESTA] [FINAL]`, y ejecuta:

```bash
python3 .claude/skills/shorts/scripts/cronometro.py canal-shorts/guiones/NN-nombre.md
```

Corrige lo que falle. Después comprueba lo que un programa no ve:

- La primera frase, sola, ¿deja una pregunta?
- ¿Se adivina la respuesta antes de tiempo? Si sí, cambia las pistas.
- ¿Sobra alguna frase? ¿Alguna podría estar en cualquier Short?
- ¿Está separado lo real de lo inventado, con fuentes?

Entrega: guion, duración, dos títulos, fuentes y lo que quede por comprobar.

## 4. Revisar uno publicado

Pide el dato de YouTube Studio: en qué segundo se va la gente y «Visto frente a deslizado».
Sin datos, avisa de que es una suposición. Cambia **solo** la parte que falla:

| Qué pasa | Qué falla |
|---|---|
| Deslizan al principio | La primera imagen o frase |
| Se van a mitad | Respuesta temprana o tramo sin novedad |
| Se van al final | No responde, se alarga o pide algo |
| Retiene, pero pocas visitas | La idea o el formato, no el guion |

Apunta el resultado en la tabla de `canal-shorts/CANAL.md` o en una nueva, con la voz usada.
Un solo vídeo no demuestra nada: saca conclusiones por grupos.
