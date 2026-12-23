---
name: medicion
description: Comprueba que formularios y llamadas se cuentan bien antes de gastar en anuncios. Úsala tras publicar la landing.
---

1. Confirma en Google Ads > Objetivos que existen Formulario y Llamada desde la web, y que sus identificadores están en CONFIG.
2. Formulario: la persona abre tagassistant.google.com, conecta la URL publicada con `?gclid=PRUEBA`, acepta cookies y envía el formulario. Pide la captura o el texto del evento.
3. Debe haber UN evento de conversión con el identificador correcto, una fila en la hoja y un correo.
4. Repite rechazando cookies: el contacto se guarda y Google no se carga.
5. Llamada: pulsa el teléfono desde el móvil y comprueba el evento. Mide pulsaciones, no llamadas atendidas; explícalo.
6. Borra los contactos de prueba. Anota fecha y resultado en `ficha.md`. Si algo falla, no se lanza.
