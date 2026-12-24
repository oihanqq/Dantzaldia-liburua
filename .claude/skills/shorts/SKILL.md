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
3. Encaja con el rumbo actual (`ESTILO.md`): una imagen imposible y enorme desde el primer fotograma,
   mucho en juego y **un final que cambia lo que creías haber visto**.
4. Tiene 3 o 4 momentos en que todo empeora o cambia. Si no, no da para un minuto.
5. No está quemada. Busca en YouTube en español; con vidIQ cuesta 5 créditos y hay 150 al mes, así que
   mira antes el saldo. Si hay varios Shorts recientes parados en 1.000-1.500 visitas, descártala.
   Las anécdotas famosas de internet casi siempre lo están. Si no puedes buscar, dilo.

Puede ser cuento propio o historia real. El cuento se marca como cuento en la descripción y no imita
chistes ni guiones de otros canales. En lo real, comprueba los hechos con dos fuentes **antes** de escribir. Si las fuentes no coinciden, quita el
dato o dilo. Si es leyenda, se descarta o se cuenta como leyenda.

## 2. Guion, escrito al revés

1. Última frase: la respuesta, con una palabra o imagen de la primera.
2. Primera frase: el momento más raro, una acción que se ve. Nunca un dato, un saludo ni «¿sabías que?».
3. El medio, sin destripar:
   - Antes del segundo 10, qué se puede perder.
   - Algo nuevo cada 10-15 segundos; nunca 20 sin novedad.
   - Falta siempre el para qué o el cómo. Si a mitad ya se saben los dos, el Short se ha acabado.
   - Una pista falsa: lo que creería cualquiera.
   - La respuesta, en el último tercio. Si algo se explica antes, que quede abierta otra pregunta mayor.
4. El final no pide nada: ni like, ni suscripción, ni segunda parte.

Frases de 15 palabras como mucho, salvo excepción justificada. 50-65 segundos. Entre paréntesis,
qué se ve. Lo cuenta siempre el engañado, en primera persona.

No copies frases de los canales de referencia. El título muestra la acción rara, nunca la respuesta.

## 3. Cronómetro (obligatorio)

Guarda el guion en `canal-shorts/guiones/NN-nombre.md` siguiendo `01-cabra.md`, con el bloque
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

## 4. Producir el vídeo

Lee `canal-shorts/ESTILO.md`: mundos imposibles en 3D, un viaje sin cortes, siempre con Chispa y con un giro final.
Parte de `canal-shorts/mundos/01-sol/`. El usuario rechazó el estilo de papel y las historias cotidianas: no los uses. Las frases de `escenas.json` son las del guion, sin cambios.

Antes de entregar: transcribe el audio final y compáralo con el guion, mira al menos tres fotogramas de cada
escena, y comprueba que la primera imagen se entiende sin sonido y que ningún subtítulo tapa lo importante.
No puedes oír la voz: dilo y pide que la escuche una persona.

## 5. Revisar uno publicado

Pide el dato de YouTube Studio: en qué segundo se va la gente y «Visto frente a deslizado».
Sin datos, avisa de que es una suposición. Cambia **solo** la parte que falla:

| Qué pasa | Qué falla |
|---|---|
| Deslizan al principio | La primera imagen o frase |
| Se van a mitad | Respuesta temprana o tramo sin novedad |
| Se van al final | No responde, se alarga o pide algo |
| Retiene, pero pocas visitas | La idea o el formato, no el guion |

Apunta el resultado en `canal-shorts/CANAL.md`, indicando si era cuento o historia real.
Un solo vídeo no demuestra nada: saca conclusiones por grupos.
