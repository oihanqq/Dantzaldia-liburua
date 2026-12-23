# El plan completo: idea, web, aprobación, visitas y dinero

Revisado el 23 de diciembre de 2026. Lo marcado como **supuesto** es una estimación mía.

| Si quieres… | Abre |
|---|---|
| Entender la idea y saber qué hacer cada semana | Esta guía |
| Conseguir que AdSense la apruebe | [`APROBACION.md`](APROBACION.md) |
| Conseguir visitas | [`TRAFICO.md`](TRAFICO.md) |
| Copiar mensajes y el acuerdo con la gestoría | [`captacion/`](captacion/) |
| Ver el caso real y los vídeos | [`CASOS-Y-VIDEOS.md`](CASOS-Y-VIDEOS.md) |

## 1. La idea

> **Una web gratuita que dice a los extranjeros con casa en España cuánto les cuesta ponerse al día con Hacienda. Una gestoría paga por los clientes que llegan, y la publicidad suma después.**

La pieza central es la **calculadora de años atrasados**. El visitante marca los años que no presentó y ve el impuesto, el recargo y los intereses de cada uno.

### Por qué es más fuerte que la de antes

| | Antes: vivir de AdSense | Ahora: años atrasados + gestoría + anuncios |
|---|---|---|
| ¿Quién paga? | Google, por visita | Una gestoría, por cliente; después, Google |
| ¿Depende de que Google te apruebe? | Sí | No para cobrar lo primero |
| Visitas necesarias | Muchas | Pocas, pero con un problema urgente |
| ¿Por qué actúa el visitante? | Curiosidad | Cada mes de retraso puede sumar un 1 % |

### En qué me apoyo

- **La ley premia darse prisa.** Quien presenta tarde antes de que le escriba Hacienda paga un recargo: 1 % más 1 % por mes completo, y 15 % más intereses pasados 12 meses. [Ley General Tributaria, art. 27](https://www.boe.es/buscar/act.php?id=BOE-A-2003-23186#a27).
- **Un caso son muchos formularios.** Una pareja con cuatro años sin presentar necesita ocho: uno por persona y año.
- **Hay hueco.** En mi búsqueda aparecieron artículos sobre años atrasados, pero ninguna calculadora. No demuestra que no exista ninguna.
- **El momento es bueno.** En 2027 cambian el formulario, los plazos y la fórmula. [Nota de la Agencia Tributaria](https://sede.agenciatributaria.gob.es/Sede/en_gb/todas-gestiones/impuestos-tasas/impuesto-sobre-renta-no-residentes/modelo-210-irnr______a-no-residentes-permanente_/nota-informativa-general-sobre-modificaciones-2027.html).

**Lo que no sé:** cuánta gente busca esto al mes. Nadie me ha dado ese dato. Por eso el plan mide pronto y tiene fechas para parar.

### Alternativas que descarté

| Idea | Por qué no |
|---|---|
| Vender una calculadora de compra a inmobiliarias | [Foxes](https://foxes.es/calculator-for-your-site/) ya la regala con la marca de la agencia |
| Comisiones de hipotecas | La intermediación hipotecaria está regulada y exige registro |
| Un micro-SaaS | La cifra que encontré es de [unos 500 $ al mes de mediana y 12-18 meses hasta 1.000 $](https://superframeworks.com/articles/best-micro-saas-ideas-solopreneurs) |
| Miles de páginas hechas con IA | Google lo trata como contenido de poco valor. Es el mayor riesgo de rechazo |
| Presentar tú los impuestos | Exige conocimientos y responsabilidad. Que lo haga la gestoría |

## 2. De dónde sale el dinero, por orden

### Primero: una gestoría que paga por cliente

Encontré precios de unos 30 € a 79 € por formulario en servicios en línea ([Spaintaxform](https://spaintaxform.com/en/non-resident-tax-calculator), [Espaytax](https://espaytax.com/en/), [Estity](https://estity.com/en/declare-imputed-income/)). Con 40 €, un caso de ocho formularios son **320 €** para la gestoría. Hay margen para pagarte.

| Forma de cobro | Propuesta para empezar | Cuándo conviene |
|---|---|---|
| **Por cliente que contrata** | 15 % de lo facturado, o 40 € fijos | Al principio: la gestoría no arriesga |
| Cuota mensual | 150 € al mes por ser la única recomendada | Cuando ya le llegan clientes |

Cuentas con 1.000 visitas al mes, todo **supuesto**:

| | Prudente | Medio |
|---|---:|---:|
| Pulsan el enlace de la gestoría | 1 % → 10 | 3 % → 30 |
| Contratan | 15 % → 1 o 2 | 20 % → 6 |
| A 40 € por cliente | **40-80 €** | **240 €** |
| Lo mismo solo con anuncios, a 5 € por 1.000 | 5 € | 5 € |

### Después: publicidad

| Visitas al mes | 5 € por 1.000 | 10 € por 1.000 |
|---:|---:|---:|
| 3.000 | 15 € | 30 € |
| 10.000 | 50 € | 100 € |
| 30.000 | 150 € | 300 € |

Google paga al llegar a 70 €. Con 5.000 sesiones al mes de los países que piden y 4 meses de dominio, prueba [Journey](https://www.journeymv.com/).

### Lo que no te puedo prometer

Ni la aprobación, ni una fecha, ni una cantidad. El primer euro más probable viene de la gestoría, no de Google, y depende de que llames a gestorías y difundas la web.

## 3. La web que ya está hecha

- **5 calculadoras:** años atrasados, impuesto anual, alquiler, venta y compra en 15 comunidades.
- **8 guías** en inglés, cada una con una sola pregunta y sus fuentes.
- **Páginas de confianza:** quiénes somos y método, contacto, privacidad, condiciones y página de error propia.
- **Calculadora para poner en otras webs**, sin anuncios.
- **Alemán y holandés:** solo la calculadora anual. Salen cuando un nativo los revise. **El inglés puede salir ya.**
- Funciona en móvil y ordenador, y no guarda lo que escribe el visitante.

Qué se ha comprobado: 15 grupos de pruebas de cálculo, y las 26 páginas en tres tamaños de pantalla. Los tipos de compra coinciden con los totales que publica [Hacienda](https://www.hacienda.gob.es/sgfal/financiacionterritorial/autonomica/capitulo-iv-tributacion-autonomica-2026.pdf).

**Falta que un profesional lo revise.** Yo he contrastado las normas, pero no soy asesor fiscal. Pídeselo a la gestoría con la que te asocies, con tres casos reales. Si acepta firmar, pon su nombre en `revisor_nombre`.

## 4. Qué haces tú, paso a paso

### Semana 1: publicar

1. **Elige el nombre** y compra el dominio (unos 10-15 € al año, **supuesto**). Antes, búscalo en Google y en la [base de marcas de la OEPM](https://www.oepm.es/). «Casa210» es provisional. **No uses** «Agencia Tributaria», «AEAT» ni nada que parezca oficial.
2. **Crea un correo** con ese dominio.
3. **Dime que rellene `config.json`** o hazlo tú: nombre, dominio, titular, NIF, dirección y correo. Esos datos serán públicos en la página legal. No los subas a un repositorio público.
4. **Lee todas las páginas.** Google [no admite anuncios en contenido automático sin revisión humana](https://support.google.com/publisherpolicies/answer/11190248). Cuando las aceptes, pon `"textos_leidos_por_titular": true`.
5. **Publica:** `python3 construir.py --publicar` y sube la carpeta `publico` a [Cloudflare Pages](https://developers.cloudflare.com/pages/platform/limits/). Conecta el dominio y activa «Always Use HTTPS». No encontré una frase oficial que confirme que el plan gratis admite anuncios: compruébalo en sus condiciones.
6. **Revisa:** `python3 auditar.py --web tudominio.com`.
7. Da de alta la web en [Search Console](https://search.google.com/search-console) y [Bing Webmaster Tools](https://www.bing.com/webmasters), y envía `sitemap.xml`.

### Semanas 1 a 3: cerrar una gestoría

1. Haz una lista de 20 que atiendan en inglés en Alicante, Málaga, Murcia y Baleares.
2. Llama a 5 al día. El guion está en [`captacion/gestorias.md`](captacion/gestorias.md).
3. Firma un acuerdo de prueba de tres meses.
4. Pon `socio_nombre` y `socio_url` en `config.json` y vuelve a publicar. La recomendación aparece sola, marcada como pagada.

### Semanas 2 a 6: visitas y AdSense

1. Sigue el plan semanal de [`TRAFICO.md`](TRAFICO.md).
2. Pide AdSense cuando cumplas la lista de [`APROBACION.md`](APROBACION.md).

### Calendario

| Fecha | Qué pasa |
|---|---|
| Enero de 2027 | Web publicada, primeras llamadas |
| Febrero | Gestoría firmada y AdSense solicitado |
| **1 al 20 de abril** | Pico de alquiler, y abre el plazo del año 2026 |
| Mayo a septiembre | Mejorar lo que Google ya enseña; alemán y holandés |
| **Octubre a diciembre** | Previsible pico principal: el plazo acaba el 31 de diciembre |

## 5. Costes

| Concepto | Coste |
|---|---|
| Dominio | 10-15 € al año (**supuesto**) |
| Alojamiento, Search Console, AdSense | 0 € |
| Claude Pro | [20 $ al mes](https://claude.com/pricing) |
| Revisión de un nativo alemán y otro holandés | Pide presupuesto; puede esperar |
| Cursos, enlaces comprados, «aprobación garantizada» | **0 €. No los compres** |

**Impuestos y autónomos:** antes de cobrar la primera comisión o activar anuncios, habla con una gestoría sobre alta, facturas e IVA. Que sea esporádico o habitual cambia la respuesta. La tarifa plana de 80 € al mes puede comerse los primeros ingresos.

## 6. Cuándo seguir y cuándo parar

Son umbrales míos (**supuestos**):

| Fecha | Señal mala | Qué hacer |
|---|---|---|
| Tras 20 llamadas | Ninguna gestoría acepta ni la prueba gratis | Cambia la oferta a cuota fija o clientes gratis el primer mes |
| 90 días publicada | Menos de 300 visitas y nadie la enlaza | Cambia de canales, no hagas más páginas |
| 31 de mayo de 2027 | Menos de 1.000 visitas al mes y ningún cliente | No inviertas más dinero; mantenla hasta diciembre |
| 31 de diciembre de 2027 | Menos de 200 € al mes entre todo | Cierra, vende o cede la web a la gestoría |

## 7. Riesgos

| Riesgo | Qué está hecho o qué hacer |
|---|---|
| Un dato fiscal erróneo | Fuentes, pruebas, fecha de revisión y aviso. Falta la revisión profesional |
| AdSense la rechaza | La gestoría no depende de eso. Corrige y vuelve a pedirla |
| Google responde sin dar el clic | Cálculo personal, enlaces de otras webs y grupos |
| La gestoría no te dice los clientes que contrata | Enlace propio, resumen mensual y paso a cuota fija |
| Cambia la ley | Revisión mensual (encargo 1) |

## 8. Encargos para mí

> 1. Revisa si la Agencia Tributaria o el BOE han publicado algo nuevo sobre el modelo 210 desde la fecha de `revisado_en`, y si el Supremo ha resuelto el recurso 6741/2025. Solo fuentes oficiales. Enséñame los cambios antes de tocar nada.

> 2. Te paso la exportación de Search Console. Dime las 5 páginas en puestos 8 a 20 con más impresiones, qué busca la gente y qué les falta.

> 3. AdSense ha rechazado la web con este mensaje: «…». Compáralo con `APROBACION.md`, mira la web y dime qué corregir primero.

> 4. Esta es la revisión del nativo alemán. Aplícala a `textos/de.json` y dime si cambia algún dato.

## Comandos

```
python3 construir.py              # vista previa; Google no la indexa
python3 construir.py --publicar   # versión final; avisa si falta algo
python3 auditar.py                # revisa la web antes de pedir AdSense
node --test tests/motor.test.js   # comprueba los cálculos
python3 -m http.server -d publico # verla en http://localhost:8000
```
