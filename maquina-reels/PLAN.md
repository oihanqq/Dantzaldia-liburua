# Máquina de reels: el plan

Revisado el 23 de diciembre de 2026. Lo marcado como **supuesto** es una estimación mía.

## La idea

**Vídeos cortos que muestran cómo vive España con 100 fichas de parchís. Cada uno deja una pregunta que solo se contesta en la web: «¿y tú, en qué puesto estás?».**

1. Alguien ve el vídeo y se compara.
2. Entra en la web, escribe su sueldo y ve su puesto.
3. Lo comparte.
4. La web gana con anuncios y, más adelante, con un producto propio barato.

## Por qué esta idea

- **Hay un motivo para salir de la red social.** Un vídeo de curiosidades se acaba al verlo. Aquí falta tu dato.
- **Interesa a casi todo el mundo que trabaja**, y se discute en los comentarios.
- **Datos oficiales y gratis**, del INE. Los de salarios de 2025 salieron el 25 de noviembre de 2026.
- **Se hace sin pagar por vídeo.** Tres reels se crean en menos de un minuto.
- **Estilo propio.** Instagram y YouTube castigan lo copiado o hecho en serie.

**Competencia:** elDiario.es ya tiene una calculadora parecida, con datos de 2023. Nuestra ventaja son los vídeos y los datos nuevos, no la calculadora.

**Lo que no está demostrado:** no encontré ningún caso comprobable de una web así que ganara dinero gracias a vídeos cortos. Por eso empezamos con una prueba de 30 días.

## Qué se puede ganar (supuestos)

| Visualizaciones al mes | Entran en la web (0,5 %) | Anuncios a 5 € por 1.000 | Producto de 9 €, compra 1 de cada 200 |
|---:|---:|---:|---:|
| 100.000 | 500 | 2,50 € | 22 € |
| 1.000.000 | 5.000 | 25 € | 225 € |
| 5.000.000 | 25.000 | 125 € | 1.125 € |

**Solo con anuncios, los virales dan muy poco.** El dinero está en vender algo útil. Propuesta: una plantilla sencilla para organizar el sueldo. No la creamos hasta que la web tenga visitas.

## Qué hace cada red

| Red | ¿Lleva gente a la web? | Uso |
|---|---|---|
| Instagram | Sí, enlace en el perfil | Principal |
| Facebook | Sí, enlace en la publicación | Principal |
| Pinterest | Sí, cada pin puede llevar enlace | Principal, a largo plazo |
| TikTok | Enlace en el perfil, normalmente desde 1.000 seguidores | Alcance |
| YouTube Shorts | Los enlaces de descripción y comentarios no se pueden pulsar; el del canal sí | Alcance |

## Cómo se automatiza

| Paso | Quién |
|---|---|
| Buscar datos y escribir 5 guiones | Claude |
| Crear los vídeos | Claude |
| Verlos y decir «sí» | **Tú, 10 minutos a la semana** |
| Programarlos en TikTok, Instagram, Facebook y YouTube | Claude, con vidIQ |
| Subirlos a Pinterest | Tú al principio: vidIQ no lo ofrece |
| Mirar resultados y ajustar | Claude, cada lunes |

Tu «sí» es necesario: sale a tu nombre, no se puede deshacer y un dato mal leído te haría daño.

## Los 10 primeros vídeos

| # | Gancho | Dato (INE) |
|---|---|---|
| 1 | 100 trabajadores en fila. ¿Dónde estás tú? | **Hecho** |
| 2 | Se te rompe la lavadora. ¿Puedes pagarla? | **Hecho** |
| 3 | ¿Dónde hay más sueldos altos? No es Madrid | **Hecho** |
| 4 | ¿Cobras lo normal para tu edad? | Salario por edad |
| 5 | Hombres y mujeres en la misma fila | Salario por sexo |
| 6 | ¿Compensa estudiar? | Salario por estudios |
| 7 | 2020 contra 2025: ¿cobras más o te lo parece? | Salario y precios |
| 8 | ¿Cuántos han dejado de irse de vacaciones? | Condiciones de Vida |
| 9 | Tu comunidad contra la de al lado | Salario por comunidad |
| 10 | Responder al mejor comentario | Según la duda |

**Estructura fija:** pregunta en el primer fotograma, un dato cada 3 a 5 segundos, una sorpresa hacia la mitad y la pregunta final. Menos de 30 segundos, con subtítulos y fuente.

## La prueba de 30 días

- 5 vídeos por semana, 20 en total.
- Coste: dominio, unos 10-15 € al año (**supuesto**). Lo demás, 0 €.

| Resultado tras 20 vídeos | Qué hacemos |
|---|---|
| Alguno pasa de 50.000 visualizaciones y entra gente en la web | Seguimos y creamos el producto |
| Se ven, pero nadie entra | Cambiamos el final y la web |
| Ninguno pasa de 5.000 | Cambiamos de tema; la fábrica sirve igual |

## Normas que respetamos

- Nada de personas falsas que dan consejos de dinero: YouTube no deja ganar dinero con eso.
- Datos, no recomendaciones de inversión.
- Si la red lo pide, se marca que la voz es artificial.
- Cada vídeo lleva la fuente.
- Lo que sale del INE se cita. La voz tiene licencia CC0 y la música la genera la propia fábrica.

## Fuentes

[Salarios 2025, INE](https://www.ine.es/dyngs/Prensa/dsEPA2025.htm) · [Condiciones de Vida 2025, INE](https://www.ine.es/dyngs/Prensa/ECV2025.htm) · [Enlaces en Shorts, YouTube](https://support.google.com/youtube/answer/13748639?hl=en) · [Contenido original, Instagram](https://creators.instagram.com/blog/rewarding-original-creators-on-instagram) · [Contenido poco auténtico en YouTube](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/) · [Enlace en TikTok](https://buffer.com/library/how-to-put-a-link-in-tiktok-bio/) · [Calculadora de elDiario.es](https://www.eldiario.es/economia/calculadora-salarios-espana-2025_1_13026269.html)

## Comandos

```
python3 fabrica/datos.py                      # actualiza los datos del INE
python3 fabrica/crear.py guiones/fila.json    # crea un vídeo en videos/
node --test tests/puesto.test.js              # comprueba la calculadora
```
