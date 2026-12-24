# Subida automática a YouTube

Le dices a Claude **«súbelo y prográmalo»**. Te enseña un resumen, dices que sí y hace el resto. Es gratis: usa la API oficial de YouTube (hasta 100 subidas al día).

## Qué hace solo

- Sube el vídeo y lo programa en hora de España. Si se corta la conexión, sigue por donde iba.
- Pone título, descripción, etiquetas, categoría, idioma, casilla de IA, «sin promoción pagada», «no es para niños», subtítulos, miniatura (también en Shorts) y listas. Luego comprueba que YouTube lo ha guardado.
- Escribe el primer comentario cuando el vídeo ya es público.
- Saca visualizaciones, impresiones, clics, CTR, duración media, retención segundo a segundo y procedencia.
- **Seguro:** no sube nada si las claves no son del canal de `canal.json`, ni dos veces el mismo título.

**A mano en Studio:** fijar el comentario, vídeo relacionado, pantalla final, tarjetas, «Probar y comparar» y ver «Visto frente a deslizado».

## Claves de un canal (una vez, unos 5 minutos si ya tienes el proyecto de Google)

Si aún no tienes ID y secreto de cliente: crea un [proyecto](https://console.cloud.google.com/projectcreate); habilita [Data API](https://console.cloud.google.com/apis/library/youtube.googleapis.com), [Analytics API](https://console.cloud.google.com/apis/library/youtubeanalytics.googleapis.com) y [Reporting API](https://console.cloud.google.com/apis/library/youtubereporting.googleapis.com); en [Google Auth](https://console.cloud.google.com/auth/overview) elige **Externo** y pulsa **Publicar aplicación** (en «Prueba» caduca a los 7 días); y crea un [cliente](https://console.cloud.google.com/auth/clients) de tipo **Aplicación web** con la URI `https://developers.google.com/oauthplayground`.

El ID y el secreto sirven para varios canales. **El token es distinto en cada canal:**

1. Abre [OAuth Playground](https://developers.google.com/oauthplayground) → rueda dentada → **Use your own OAuth credentials** → pega ID y secreto.
2. En el paso 1 pega esto y pulsa **Authorize APIs**:
   `https://www.googleapis.com/auth/youtube.force-ssl https://www.googleapis.com/auth/yt-analytics.readonly`
3. **Elige el canal correcto** en la lista. Si solo pide la cuenta, revisa después el nombre que muestra `yt.py conexion`.
4. **Exchange authorization code for tokens** → copia el **Refresh token**.

Dónde ponerlas: en los ajustes del entorno de nube de Claude, como variables `YT_CLIENT_ID`, `YT_CLIENT_SECRET` y `YT_REFRESH_TOKEN`. Valen para las conversaciones nuevas. Para una sola conversación basta con subir el archivo `.env` al chat.

**Nunca en este repositorio: es público.** Para anularlas: https://myaccount.google.com/permissions

## Opcional: servidor MCP en tu ordenador

Desde Claude en la nube no hace falta. Sirve para subir vídeos que solo están en tu ordenador con Claude Desktop.

1. Descarga la carpeta `publicar` y ejecuta `pip install mcp tzdata`.
2. En Claude Desktop: Ajustes → Desarrollador → Editar configuración:

```json
{"mcpServers": {"youtube": {
  "command": "python",
  "args": ["C:/ruta/publicar/servidor_mcp.py"],
  "env": {"YT_CLIENT_ID": "...", "YT_CLIENT_SECRET": "...", "YT_REFRESH_TOKEN": "..."}
}}}
```

Herramientas: `subir_video_youtube` e `informe_youtube`.

## Si algo falla

`python3 publicar/pruebas.py` ensaya el flujo entero contra un YouTube simulado, sin tocar ningún canal.
