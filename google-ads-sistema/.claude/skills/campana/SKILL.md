---
name: campana
description: Prepara, valida y crea una campaña de búsqueda en pausa con sus anuncios y negativas.
---

1. Lee `ficha.md` y `palabras.csv`. Parte de `campanas/ejemplo.json`.
2. Busca las coordenadas de la zona y confirma el radio. Idiomas: 1003 español. Verifica cualquier otro código en la documentación de Google.
3. Negativas: `datos/negativas-universales.txt` más las del sector. Quita las que choquen con servicios reales.
4. Anuncios: de 1 a 3 por grupo; títulos de hasta 30 caracteres y descripciones de hasta 90. Mezcla servicio + zona, prueba real, oferta, objeción y llamada a la acción. Fija solo el título 1 (lo que busca la persona); los demás son oferta y pruebas. Añade `destacados`, `enlaces` a páginas que existan y `telefono` si contestan.
5. Puja: `clics` con `cpc_max` si no hay historial de conversiones; `conversiones` si ya se miden bien.
6. `revisar`, después `crear` sin `--ejecutar`. Resume y pide aprobación. Solo entonces `--ejecutar`.
7. Recuerda: está en pausa y se activa en la web cuando la lista de lanzamiento de `GUIA.md` esté completa.
