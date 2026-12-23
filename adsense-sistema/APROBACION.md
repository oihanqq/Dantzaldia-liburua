# Cómo conseguir que AdSense apruebe la web

Google no publica un mínimo de páginas, visitas ni antigüedad. Lo de «15 o 20 artículos» es costumbre, no una norma. **Nadie puede garantizar la aprobación.** Tampoco encontré un caso comprobable de una web de calculadoras rechazada y después aprobada.

Esto sale de las páginas oficiales de Google.

## 1. Qué pide Google y qué hace la web

| Lo que pide | Cómo está resuelto |
|---|---|
| [Contenido propio y suficiente, en frases completas](https://support.google.com/adsense/answer/81904) | Cada calculadora explica la regla, da un ejemplo, sus límites y sus fuentes. 8 guías |
| [Algo que no ofrezcan otras webs](https://support.google.com/adsense/answer/10015918) | Calculadora de años atrasados y tabla propia de 2026 contra 2027 |
| [Nada de contenido automático sin revisión humana](https://support.google.com/publisherpolicies/answer/11190248) | No se publica hasta que confirmes que lo has leído todo |
| [Menú claro y sin enlaces rotos](https://support.google.com/adsense/answer/7299563) | Menú, pie, ruta en cada página. `auditar.py` revisa cada enlace |
| [Sin texto repetido entre páginas](https://support.google.com/adsense/answer/10015918) | `auditar.py` compara todas las páginas |
| [Terminada, nada «en construcción»](https://support.google.com/adsense/answer/81904) | El generador se niega si faltan datos |
| [Código en la cabecera, https y sin bloquear a Google](https://support.google.com/adsense/answer/12176698) | Código, etiqueta y `ads.txt` automáticos. `auditar.py --web` lo comprueba en vivo |
| [Sin anuncios en páginas de error o sin contenido](https://support.google.com/publisherpolicies/answer/11112688) | Ni en error, contacto, legales ni inicio |
| [Los afiliados, solo una parte pequeña](https://support.google.com/adsense/answer/81904) | Un único aviso, marcado como pagado |
| [Anuncios que no se confundan con botones](https://support.google.com/adsense/answer/1346295) | Un bloque separado, con la etiqueta «Advertisement» |

**Lo que no exige Google, pero ayuda a que la web sea creíble:** quién la lleva, un contacto que funcione, cómo se comprueban las cifras y una persona experta que las firme.

## 2. Antes de pedirla

- [ ] Tienes 18 años o más y [no tienes otra cuenta de AdSense](https://support.google.com/adsense/answer/81904), ni siquiera antigua. Dos cuentas a tu nombre son motivo de rechazo.
- [ ] Dominio propio, no una dirección gratuita `.pages.dev`.
- [ ] Datos reales de titular y correo que contesta.
- [ ] Has leído todas las páginas.
- [ ] `python3 auditar.py --web tudominio.com` termina con «Todo correcto».
- [ ] En Search Console, «Páginas» muestra indexadas las 5 calculadoras y casi todas las guías. **Es mi recomendación**, no una norma.
- [ ] Hay visitas reales, aunque sean pocas. Nada de tráfico comprado ni intercambios de clics.
- [ ] Llevas al menos dos o tres semanas publicado. También es criterio mío: da tiempo a corregir.

## 3. Pedirla, en orden

1. Entra en [adsense.google.com](https://adsense.google.com/) y añade tu dominio, sin `https://`.
2. Copia tu número de editor (`pub-` y 16 cifras) en `adsense_editor`.
3. Ejecuta `python3 construir.py --publicar`, sube la carpeta y pasa la auditoría en vivo.
4. En AdSense, marca que has puesto el código y pulsa **Solicitar revisión**. Sin este clic no la revisan.
5. Espera. Suele tardar unos días y [a veces de 2 a 4 semanas](https://support.google.com/adsense/answer/12169212). No cambies el dominio ni quites el código.

## 4. Cuando la aprueben

1. Verifica tu identidad y tu dirección cuando te lo pida.
2. En «Privacidad y mensajes», activa el mensaje de consentimiento para Europa, Reino Unido y Suiza. [Es obligatorio](https://support.google.com/adsense/answer/13554116?hl=es) para anuncios personalizados.
3. Deja apagados los anuncios automáticos.
4. Crea **un** bloque de display y copia sus 10 cifras en `adsense_bloque`. Publica otra vez.
5. **No pulses nunca tus anuncios** ni pidas a nadie que lo haga.

## 5. Si la rechazan

No vuelvas a pedirla el mismo día sin cambiar nada.

| Mensaje | Qué hacer primero |
|---|---|
| **Contenido de poco valor** | Mira las páginas que Search Console no indexa y mejóralas o únelas. Añade algo que solo tú tengas: tres casos reales anónimos de la gestoría, su firma, dudas reales de visitantes |
| **Sitio no disponible** | `auditar.py --web`, https, `robots.txt` y dominio bien escrito |
| **No se encuentra el código** | Comprueba `adsense_editor`, vuelve a publicar y mira `tudominio.com/ads.txt` |
| **Cuenta duplicada** | Localiza la antigua y ciérrala |
| **Infracción de políticas** | Lee la página exacta que indica. No adivines |

Después pide revisión de nuevo. Mientras tanto, la gestoría sigue pagando.

## 6. Otras redes

| Red | Requisito | Mi consejo |
|---|---|---|
| [Journey](https://www.journeymv.com/) | 5.000 sesiones al mes de EE. UU., Reino Unido, Canadá, Australia, Alemania, Francia o Países Bajos, y 4 meses de dominio | El siguiente paso después de AdSense |
| Media.net, Sovrn | Las fuentes que vi no citan un mínimo | Plan B si AdSense tarda. Confirma sus condiciones |
| Un anunciante directo | El que acordéis | **El mejor plan B:** gestoría, abogado o seguro de la zona, con cuota fija |
| Adsterra, Monetag, PopAds | Aceptan casi todo | **No.** Las ventanas emergentes destruyen la confianza en una web de impuestos |

## 7. No pagues por esto

- «Aprobación garantizada» o cuentas de AdSense ya aprobadas: van contra las normas y puedes perder la cuenta.
- Visitas compradas.
- Comprobadores que dicen acertar el 90 %. Los que vi son de empresas que venden ese servicio.
