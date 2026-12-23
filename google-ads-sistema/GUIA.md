# Google Ads con Claude: análisis del vídeo y sistema completo

Vídeo: [Claude Code Google Ads Agent: Automate Everything ($730K Earned)](https://youtu.be/G2evmgrxIGQ), de Jono Catliff.

## 0. Qué he podido ver y qué no

| Fuente | Cobertura |
|---|---|
| Tu vídeo (versión de otoño de 2026) | Título, miniatura y **3 fotogramas**. YouTube bloquea la descarga desde mi servidor y vidIQ no tiene créditos. **No lo he visto fotograma a fotograma.** |
| Su vídeo base de junio (68 min), mismo método | **Transcripción literal completa** |
| Su vídeo de la auditoría, septiembre (19 min) | **Transcripción literal completa** |
| Repositorio del agente | Solo la descripción pública; no lo he abierto |

Lo que sigue marca con 🆕 lo que cambia en tu vídeo. Los minutos son del vídeo de **junio**.

## 1. La idea en 30 segundos

Un negocio local paga para salir en Google cuando alguien busca su servicio. Gana si **búsqueda = anuncio = página**. Antes se tardaban semanas en montarlo; Claude lo prepara en horas.

**¿Cómo gana dinero el autor?** Con un negocio de DJ de bodas que ya vendió y, hoy, también con una comunidad de pago y una agencia. El vídeo es a la vez clase y escaparate.

### ¿Son reales los 730.000 $?
No lo puedo confirmar, y las cifras piden cautela:
- Son **ingresos que declara él**, no beneficio.
- La miniatura muestra **188.213,98 CA$ gastados** y solo **103.933,56 de valor de conversión** registrado en Google. Los 730.000 $ salen de otro cálculo que no he visto en esa pantalla.
- Si fueran ciertos: 730.000 / 188.214 = **3,9 € ingresados por cada euro gastado**. Con un margen del 30 % (suposición mía) quedarían unos 31.000 tras pagar los anuncios, desde 2018.
- 188.214 / 4.814 conversiones = **39 CA$ por contacto**.

Conclusión: el método es sensato; la cifra del título no es lo que vas a ganar.

## 2. El vídeo, paso a paso

| Min. | Qué hace | Qué haces tú | ¿Se paga? |
|---|---|---|---|
| 0:00 | Enseña su cuenta y promete 4 estrategias | Nada | |
| 2:27 | Ignorar la «puntuación de optimización» y a los gestores de Google | Desactiva las recomendaciones automáticas | |
| 4:00 | Elegir palabras con intención de compra | «reforma baño bilbao» sí; «curso fontanería» no | |
| 5:00 | Concordancia: evita la amplia, usa la de frase | Igual | |
| 6:21 | Planificador de palabras clave, filtrado por ciudad | Descarga el CSV | Gratis |
| 9:08 | Tabla de servicios × ciudades | Descarta las que no tienen búsquedas | |
| 9:41 | Una palabra = un grupo = un anuncio = una página | Mejorado en el apartado 4 | |
| 11:09 | Instala VS Code y la extensión Claude Code | Igual | Claude de pago |
| 13:50 | Conecta con Google | 🆕 **Ya no hace falta token ni cuenta de administrador** | Gratis |
| 20:48 | Claude crea la campaña: solo Búsqueda, horario, ciudad y 50 km | `/campana` | |
| 25:44 | Ubicación «presencia», no «interés» | Ya incluido | |
| 29:25 | Puja: primero conversiones, después ventas | Mejorado en el apartado 4 | **Aquí empieza el gasto en anuncios** |
| 33:10 | Anuncios en bloque; fija la palabra en el título 1 | `/campana` | |
| 40:17 | Lista universal de palabras negativas | Incluida en español | |
| 42:32 | Página con Next.js copiando un diseño de Dribbble | `/landing`, sin copiar diseños | |
| 45:40 | Reseñas en vídeo, formulario visible, vídeo del dueño, llamar en 60 s | Igual | |
| 48:03 | Etiqueta de Google y volver a impactar a visitantes | Con permiso de cookies | |
| 53:34 | Panel y auditoría | `/auditar` e `/informe` | |
| 56:17 | Unir cada venta con el clic que la trajo | Hoja de contactos incluida | |
| 59:47 | Buscar gasto inútil y bloquearlo | `/negativas` | |
| 1:02:57 | Publica con GitHub y Vercel | Ojo a la licencia (apartado 3) | Dominio |
| 1:05:27 | Guarda todo como comandos | Ya hechos | |
| 1:06:53 | Vende su comunidad y su agencia | Opcional | 70 $/mes |

🆕 **Tu vídeo** convierte esto en 8 comandos. En los fotogramas se ve cómo clona `ads-test-drive` en VS Code y la diapositiva «Command 1 of 8: /api-setup». Los públicos que he encontrado son `/api-setup`, `/audit`, `/write-ads`, `/landing-page` y `/publish`; no he podido confirmar los otros tres.

## 3. Qué hay que pagar

| Concepto | Coste | ¿Obligatorio? |
|---|---|---|
| Claude Pro, incluye Claude Code | 20 $/mes (17 $ si pagas el año) | **Sí** |
| Claude Max | 100 $/mes | No. Solo si te quedas sin uso |
| VS Code, GitHub, Google Cloud para esta API, Planificador | 0 € | Sí |
| Dominio | unos 10-15 €/año (estimación) | Sí |
| Alojamiento | Vercel gratis es **solo no comercial**; Pro cuesta 20 $/mes | Sí, Vercel Pro u otro que permita uso comercial |
| Hoja de contactos | 0 € | Sí |
| **Anuncios** | 600-900 €/mes recomendado para una prueba | **Sí**; en una agencia los paga el cliente |
| Recargo de Google en España | **+3 %** sobre los anuncios | Sí |
| Comunidad de pago del autor | 70 $/mes | **No la compres para empezar** |
| Autónomo, gestoría, textos legales | Según tu caso | Sí, si facturas |

**Para arrancar como agencia:** unos 40-60 €/mes de herramientas, más los gastos de tu actividad.
**Para arrancar con tu propio negocio:** suma la prueba de anuncios, 1.800-2.700 € en tres meses, que puedes perder.

Google suele ofrecer crédito a anunciantes nuevos si gastan cierta cantidad. Míralo en «Promociones» **antes** de gastar.

## 4. Fallos del vídeo y cómo los corrige este sistema

| En los vídeos | Problema | Aquí |
|---|---|---|
| 200 anuncios para probar | Google permite **3 anuncios adaptables activos por grupo**, y sin muchos clics la prueba no dice nada | 1-3 anuncios por grupo |
| Una palabra por grupo | Google ya junta búsquedas con el mismo significado; reparte los datos en trozos | Un grupo por **intención** |
| Optimizar a conversiones desde el día 1 | Sin historial, Google no tiene de qué aprender | Clics con tope de precio y luego conversiones |
| Token y cuenta de administrador (junio) | **Retirado el 9-9-2026** | Conexión nueva |
| App de Google en modo prueba | El permiso **caduca a los 7 días** | Se publica la app |
| «Vercel es gratis» | No para uso comercial | Avisado |
| Etiqueta de Google sin aviso | En España necesitas consentimiento | Bloqueada hasta aceptar |
| Subir ventas a Google por API | Esa vía se cerró a nuevos usuarios en 2026 | Hoja de Google + Data Manager |
| Copiar un diseño de Dribbble | Puede ser plagio | Plantilla propia |
| «Aprueba y que lo cambie todo» | Riesgo con dinero real | Validar, enseñar, aprobar y crear en pausa |
| No calcula si el negocio aguanta | **El fallo más caro** | `/viabilidad` va primero |
| «8,4 veces más clics en Maps», «4 veces más ventas» | No da la fuente | No los uso para calcular |

## 5. Cómo ganar dinero: el camino que te recomiendo

**Agencia pequeña para un solo tipo de negocio de ticket alto en tu zona.** Cobras montaje y cuota, y el cliente paga los anuncios. Arriesgas tiempo, no miles de euros. Si ya tienes un negocio con buen margen, prueba primero con él.

### Por qué importa tanto elegir el sector
Mismo sistema, dos negocios (cifras de ejemplo, no reales):

| | Avería de fontanería | Reforma de baño |
|---|---|---|
| Venta media / margen | 350 € / 50 % | 8.000 € / 20 % |
| Anuncios + tu cuota | 600 + 350 € | 900 + 400 € |
| CPC / contacto / cierre | 3 € / 8 % / 30 % | 3 € / 5 % / 10 % |
| Clientes al mes | 4,8 | 1,5 |
| **Beneficio del cliente** | **−128 €** | **+1.073 €** |

El primero te dejará a los dos meses. El segundo se queda.

### Qué puedes ingresar
Con 450 €/mes de cuota y 700 € de montaje. Objetivos, no promesas; antes de impuestos y cuotas:

| Clientes | Cuotas al mes | Tu tiempo aproximado |
|---|---|---|
| 3 | 1.350 € | 5-6 h/semana |
| 6 | 2.700 € | 10-12 h/semana |
| 10 | 4.500 € | 18-20 h/semana |
| 15 | 6.750 € | Necesitas ayuda |

El límite no es la tecnología, es **vender y conservar clientes**. En España se ven cuotas de unos 200-800 € (autónomos) y 400-1.500 € (agencias).

**Después de 3 clientes estables:** sube precios, añade fichas de Google y web, y crea páginas propias para vender contactos. Esto último da más margen, pero los anuncios los arriesgas tú.

## 6. Montaje técnico (una tarde)

### Instalar
1. Contrata Claude Pro en claude.ai.
2. Instala [VS Code](https://code.visualstudio.com) y [Python](https://www.python.org/downloads/) 3.10 o superior. En Windows marca «Add to PATH».
3. En VS Code: Extensiones > «Claude Code» > Instalar > entra con tu cuenta.
4. Descarga este repositorio y abre con **Archivo > Abrir carpeta** la carpeta `google-ads-sistema`. Tiene que ser esa, o no aparecerán los comandos.

### Conectar Google
1. Crea la cuenta en [ads.google.com](https://ads.google.com). Si te empuja a crear una campaña, busca la opción de crear la cuenta sin campaña.
2. En [console.cloud.google.com](https://console.cloud.google.com) crea un proyecto, por ejemplo `mis-anuncios`.
3. Busca **Google Ads API** y pulsa **Habilitar**.
4. En la página **Google Ads API Overview** abre «Upgrade access level» y solicita **Explorer**. Suele ser automático y da 2.880 operaciones al día.
5. Pantalla de consentimiento (Google Auth Platform): tipo **Externo**, tu correo y nombre de la app.
6. En **Audiencia**, pulsa **Publicar aplicación**. Si se queda en «Testing», caduca cada 7 días. Al entrar verás un aviso de app sin verificar: es la tuya.
7. **Clientes > Crear cliente > Aplicación de escritorio**. Descarga el JSON.
8. Guárdalo en la carpeta como `client_secret.json`. No se lo pases a nadie.
9. En Claude escribe `/conectar`.

### Tus comandos

| Comando | Para qué |
|---|---|
| `/conectar` | Primera conexión |
| `/viabilidad` | ¿Sale rentable? **Siempre primero** |
| `/palabras` | Elegir y agrupar búsquedas |
| `/landing` | Crear la página |
| `/campana` | Crear la campaña en pausa |
| `/auditar` | Revisar una cuenta existente |
| `/negativas` | Bloquear gasto inútil |
| `/informe` | Informe mensual |
| `/prospecto` | Preparar una visita comercial |

## 7. Lanzar la primera campaña

1. `/viabilidad`. Si el caso normal pierde dinero, para.
2. `/palabras`, con el CSV del Planificador.
3. `/landing`: una página para un servicio y una zona.
4. Crea la hoja de contactos con `landing/apps-script.gs`; las instrucciones están dentro.
5. En Google Ads > Objetivos > Conversiones, crea: **Formulario** (principal), **Llamada desde la web** (principal) y **Venta real** (importación, secundaria al principio).
6. Copia los identificadores en `CONFIG`, al inicio de la landing, y publícala.
7. `/campana`.

### Lista antes de pulsar «Activar»
- [ ] Envié el formulario desde el móvil: llegó a la hoja y al correo
- [ ] El teléfono se pulsa y llama
- [ ] La conversión de prueba aparece en Google Ads
- [ ] Privacidad, aviso legal y cookies publicados
- [ ] Título del anuncio = título de la página
- [ ] Ubicación: «Presencia». Socios de búsqueda y Display: desactivados
- [ ] Presupuesto diario correcto. Google puede gastar **hasta el doble en un día**, y lo compensa en el mes
- [ ] Hay una persona para llamar a los contactos en minutos

### Rutina
| Cuándo | Qué |
|---|---|
| Días 1-3 | Mira gasto y búsquedas a diario; no cambies todo |
| Cada semana (20 min) | `/negativas` y apunta las ventas en la hoja |
| Con unas 15-30 conversiones fiables al mes | Prueba a cambiar la puja a conversiones |
| Cada mes | `/informe` y una sola prueba: título, oferta o formulario |
| Con ventas suficientes | Conecta la hoja «Ventas Google» en Administrador de datos |

### Cuándo parar
- **0 contactos y gasto de 3 veces** el coste por contacto que te puedes permitir: pausa y revisa página y búsquedas.
- **Hay contactos pero no ventas:** revisa rapidez al llamar y precio antes de tocar anuncios.
- **3 meses con coste por cliente mayor que el margen:** se cierra. Sube el presupuesto un 20 % como mucho cada 1-2 semanas, y solo si hay beneficio.

## 8. Plan de 90 días

**Semana 1.** Elige un sector y una zona. Instala todo. Crea una landing de muestra con un negocio inventado y claramente marcado como ejemplo.
**Semana 2.** Lista de 50 negocios. Prepara 10 con `/prospecto`. Habla con 20 conocidos.
**Semanas 3-4.** 10 visitas por semana. Objetivo: 4 llamadas y **1 cliente** a precio de prueba.
**Semanas 5-8.** Entrega impecable. Sigue con 10 visitas por semana. Objetivo: 3 clientes.
**Semanas 9-12.** Primer caso real con permiso. Pasa al precio normal. Objetivo: 4-5 clientes.

**Señal de cambio:** si tras 40 conversaciones reales nadie compra, cambia la oferta o el sector, no las herramientas.

Guiones, precios y contrato: [`negocio/captacion-y-venta.md`](negocio/captacion-y-venta.md).

## 9. Lo que debes confirmar tú
- **Gestoría:** alta de autónomo, IVA y facturas de Google desde Irlanda (operaciones intracomunitarias).
- **Profesional legal:** privacidad, cookies, contrato de datos y contacto comercial.
- **Conexión real:** he probado el código sin conexión y la página en un navegador, pero **no contra una cuenta de Google Ads ni con el Apps Script publicado**. La primera vez, usa siempre la validación sin `--ejecutar`.

## Fuentes
**El autor:** [vídeo de junio](https://moderncreator.app/2026-06-07-jono-catliff-claude-code-google-ads-how-i-made-730k-steal-this) · [auditoría de septiembre](https://moderncreator.app/2026-09-16-jono-catliff-claude-code-google-ads-audit-fix-your-account-in-one-prompt) · [comunidad](https://www.skool.com/automatable/about)
**Google:** [fin del developer token](https://developers.google.com/google-ads/api/docs/api-policy/developer-token) · [niveles de acceso](https://developers.google.com/google-ads/api/docs/api-policy/access-levels) · [límites de cuenta](https://support.google.com/google-ads/answer/6372658?hl=en) · [caducidad de permisos](https://developers.google.com/identity/protocols/oauth2) · [recargo en España](https://support.google.com/google-ads/answer/9750227?hl=es) · [concordancias](https://support.google.com/google-ads/answer/7478529?hl=en) · [ventas sin conexión](http://ads-developers.googleblog.com/2026/05/changes-to-offline-click-conversion.html)
**Precios:** [Claude](https://claude.com/pricing) · [uso comercial de Vercel](https://vercel.com/docs/limits/fair-use-guidelines) · [tarifas de agencias en España](https://adstralis.agency/blog/cuanto-cobra-agencia-google-ads-espana/)
**Ley:** [LSSI, art. 21](https://boe.es/buscar/pdf/2002/BOE-A-2002-13758-consolidado.pdf)
