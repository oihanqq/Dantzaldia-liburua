---
name: conectar
description: Conecta Claude con Google Ads por primera vez, paso a paso. Úsala al empezar o si falla la conexión.
---

Guía a la persona de una pantalla en una; espera a que confirme cada paso.
1. Comprueba Python 3.10+. Crea `.venv` e instala `requirements.txt`.
2. Pide que siga la sección «Conectar Google» de `GUIA.md`. El archivo descargado va a esta carpeta como `client_secret.json`. No lo leas.
3. Ejecuta `scripts/ads.py conectar client_secret.json`. Se abre el navegador: debe entrar con el correo que ve la cuenta de Google Ads.
4. Ejecuta `scripts/ads.py cuentas` y luego `ajustes --cuenta ID`.

Errores habituales:
- CLOUD_PROJECT_NOT_APPROVED_FOR_PRODUCTION: falta pedir acceso Explorer en Google Cloud.
- invalid_grant a los 7 días: la app sigue en «Testing». Hay que publicarla y repetir la conexión.
- USER_PERMISSION_DENIED: correo equivocado, o falta `--gestor` con el ID de la cuenta de administrador.
