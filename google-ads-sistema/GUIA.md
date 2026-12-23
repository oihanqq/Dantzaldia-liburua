# Google Ads con Claude: análisis del vídeo y sistema completo

Vídeo: [Claude Code Google Ads Agent: Automate Everything ($730K Earned)](https://youtu.be/G2evmgrxIGQ), de Jono Catliff.

## 0. En qué se basa este análisis

| Fuente | Cobertura |
|---|---|
| **Tu vídeo** (25:18) | **Transcripción completa**, la que me pasaste. Imagen: solo miniatura y 3 fotogramas |
| Su clase base de junio (68 min) | Transcripción completa |
| Su vídeo de la auditoría (19 min) | Transcripción completa |
| Repositorio del agente | Solo su descripción pública |

Todos los minutos de la guía son de **tu vídeo**, salvo que se indique otra cosa. Lo que solo aparece en pantalla y no se dice en voz alta puede faltar.

## 1. La idea en 30 segundos

Un negocio local paga para salir en Google cuando alguien busca su servicio. Gana si **búsqueda = anuncio = página**. Antes se tardaban semanas en montarlo; Claude lo prepara en horas.

**¿Cómo gana dinero el autor?** Con un negocio de DJ de bodas que ya vendió y, hoy, también con una comunidad de pago y una agencia. El vídeo es a la vez clase y escaparate.

### ¿Son reales los 730.000 $?
No lo puedo confirmar, y las cifras piden cautela:
- Son **ingresos que declara él**, no beneficio.
- En tu vídeo (0:49) dice que se generaron «después de que comenzamos a rastrear».
- La miniatura muestra **188.213,98 CA$ gastados** y solo **103.933,56 de valor de conversión** registrado en Google. Los 730.000 $ salen de otro cálculo que no he visto en esa pantalla.
- Si fueran ciertos: 730.000 / 188.214 = **3,9 € ingresados por cada euro gastado**. Con un margen del 30 % (suposición mía) quedarían unos 31.000 tras pagar los anuncios, desde 2018.
- 188.214 / 4.814 conversiones = **39 CA$ por contacto**.

Conclusión: el método es sensato; la cifra del título no es lo que vas a ganar.

## 2. Tu vídeo, paso a paso

| Min. | Qué hace | Qué haces tú | ¿Se paga? |
|---|---|---|---|
| 0:00 | Promete un agente gratis que audita, busca palabras y crea campañas, anuncios y páginas | | |
| 0:44 | Se presenta: 188.000 $ gastados y 730.000 $ generados | Tómalo con cautela (apartado 1) | |
| 1:17 | Beneficios: ahorrar tiempo y dinero; 20 $ frente a una agencia de 5.000 $ | | |
| 2:31 | Las plantillas: comunidad gratuita en Skool > final de la página > GitHub > botón verde «Code» > copiar enlace | Puedes usar las suyas o las de este repositorio | Gratis |
| 3:17 | Instala VS Code | Igual | Gratis |
| 3:51 | «Clone Git Repository», pega el enlace, elige carpeta y ábrela | Igual | |
| 4:25 | Extensiones > «Claude» > Instalar > icono de arriba a la derecha | Igual | **Claude, 20 $/mes** |
| 4:52 | Los comandos están en `.claude/commands` | Aquí, en `.claude/skills` | |
| 5:23 | Google Cloud Console, con **el mismo correo** que Google Ads. Crea un proyecto y habilita Google Ads API | `/conectar` | Gratis |
| 5:56 | Niveles de acceso > Gestionar > Solicitar: primero Explorer, luego Basic | Empieza con Explorer | |
| 6:52 | Pantalla de consentimiento: externo, tu correo, y añádete como usuario de prueba | Mejor **publica la app** (apartado 4) | |
| 7:26 | Credenciales > ID de cliente OAuth > Aplicación de escritorio > descarga el JSON y arrástralo a VS Code | Igual | |
| 7:55 | `/api-setup`; inicia sesión, «app no verificada» > Continuar | `/conectar` | |
| 9:11 | `/audit` con contexto del negocio. **Cuenta nueva: vuelve en un mes**, cuando haya datos | `/auditar` | |
| 9:58 | Nota antes y después; pérdidas seguras (rango bajo) e indirectas (rango alto) | Fíate solo de las seguras | |
| 11:33 | «Soluciona todo lo que encontraste»: negativas, conversiones… | Aprueba por bloques | |
| 12:19 | `/keywords`: ideas agrupadas por servicio y con volumen | `/palabras` | |
| 14:04 | La estrategia: búsqueda = anuncio = página, con servicio y ciudad | Igual | |
| 15:14 | Crea la campaña. **Campaña = ciudad; grupo = servicio** | `/campana` | |
| 17:05 | Ajustes: en pausa, sin redes extra, municipios cercanos, otros países excluidos, «presencia» | Ya incluido, con radio en km | |
| 18:50 | `/write-ads`: 15 títulos y 4 descripciones. Título fijado = búsqueda; sin fijar = oferta | `/campana` | |
| 20:13 | Recursos: llamada, WhatsApp, cotización… para ocupar más espacio | Destacados, enlaces y teléfono | |
| 21:03 | `/landing-page` con un gancho: «una agencia a la que puedes despedir» | `/landing` | |
| 21:45 | Conversiones: prueba el formulario con Google Tag Assistant y pregunta a Claude si se activó | `/medicion` | |
| 23:18 | Las llamadas se comprueban con la web ya publicada | `/medicion` | |
| 23:38 | Cambia la URL final del anuncio por la página real | Aquí la página va antes, así no se olvida | |
| 23:47 | `/publish`: GitHub y Vercel | `/publicar` | **Vercel Pro**: gratis no vale para negocios |
| 24:49 | Vende su comunidad de pago, con 7 días de prueba | Opcional | 70 $/mes |
| *No sale* | Activar la campaña y poner la tarjeta en Google | Apartado 7 | **Anuncios** |

**Detalle confuso:** en 15:24 la transcripción dice que escribe `/keywords` para crear la campaña. Debe de ser otro comando (probablemente uno de campaña), porque acaba de usar `/keywords` para otra cosa.

**Lo mejor del vídeo:** conectar en minutos, que todo quede en pausa y probar las conversiones antes de lanzar.

**Lo que está solo en la versión de junio y merece la pena:** llamar al contacto en un minuto, reseñas en vídeo, volver a impactar a visitantes y unir cada venta con su clic. Este último punto es el que permite saber si ganas dinero, y tu vídeo no lo explica.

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
| Comunidad de pago del autor | 70 $/mes, con 7 días de prueba | **No la compres para empezar** |
| Autónomo, gestoría, textos legales | Según tu caso | Sí, si facturas |

**Para arrancar como agencia:** unos 40-60 €/mes de herramientas, más los gastos de tu actividad.
**Para arrancar con tu propio negocio:** suma la prueba de anuncios, 1.800-2.700 € en tres meses, que puedes perder.

Google suele ofrecer crédito a anunciantes nuevos si gastan cierta cantidad. Míralo en «Promociones» **antes** de gastar.

## 4. Fallos de tu vídeo y cómo los corrige este sistema

| Min. | En el vídeo | Problema | Aquí |
|---|---|---|---|
| — | No calcula si el negocio aguanta | **El fallo más caro** | `/viabilidad` va primero |
| — | No explica cómo saber si vendes | Contactos no son ventas | Hoja de contactos con importe y clic |
| 6:04 | «Hay que llegar a Basic para usar cuentas reales» | **Explorer ya sirve** para cuentas reales. Basic solo hace falta para lo restringido, como buscar palabras automáticamente | Empiezas con Explorer |
| 6:40 | Basic, con otro clic | Google exige antes **verificar la marca** del proyecto | Avisado; alternativa con CSV |
| 7:18 | Añadirse como usuario de prueba y ya | El permiso **caduca a los 7 días** | Se publica la app |
| 11:35 | «Soluciona todo» | Riesgo con dinero real | Validar, enseñar y aprobar por bloques |
| 10:51 | Pérdidas «indirectas» en euros | Son estimaciones, no dinero perdido | Cifras separadas |
| 20:53 | Pruebas A/B «masivas» | Google permite **3 anuncios adaptables activos por grupo**; sin volumen, no se aprende nada | 1-3 anuncios y una prueba al mes |
| 20:59 | Buscar «la mayor cantidad de clics» | Los clics cuestan; importa la venta | Se mide beneficio |
| 21:36 | La plantilla sirve para cualquier servicio | La estructura sí; pruebas, fotos y textos no | Una página por servicio |
| 22:27 | Etiqueta de Google sin hablar de cookies | En España necesitas consentimiento | Bloqueada hasta aceptar |
| 24:00 | «Vercel es gratis» | No para uso comercial | Avisado |
| 24:36 | Sube todos los archivos del proyecto a GitHub | Riesgo de subir claves o datos de clientes | Solo se sube la página |

**Ha cambiado de estrategia.** En junio defendía una sola palabra por grupo. En tu vídeo ya agrupa por servicio las búsquedas parecidas («empresa de SEO», «firma de SEO»). Es lo que recomienda también este sistema.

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
   Basic es opcional: sirve para que `/palabras` busque sola. Google pide antes verificar la marca del proyecto. Déjalo para más adelante y usa mientras el CSV del Planificador.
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
| `/publicar` | Ponerla en internet |
| `/medicion` | Probar formulario y llamadas |
| `/campana` | Crear la campaña en pausa |
| `/auditar` | Revisar una cuenta existente |
| `/negativas` | Bloquear gasto inútil |
| `/informe` | Informe mensual |
| `/prospecto` | Preparar una visita comercial |

## 7. Lanzar la primera campaña

1. `/viabilidad`. Si el caso normal pierde dinero, para.
2. `/palabras`, automático con acceso Basic o con el CSV del Planificador.
3. `/landing`: una página para un servicio y una zona.
4. Crea la hoja de contactos con `landing/apps-script.gs`; las instrucciones están dentro.
5. En Google Ads > Objetivos > Conversiones, crea: **Formulario** (principal), **Llamada desde la web** (principal) y **Venta real** (importación, secundaria al principio).
6. Copia los identificadores en `CONFIG`, al inicio de la landing. Después `/publicar` y `/medicion`.
7. `/campana`.
8. En Google Ads > Facturación, añade la forma de pago. Hasta que actives la campaña no hay gasto.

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
