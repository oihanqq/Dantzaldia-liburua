---
name: viabilidad
description: Calcula si un negocio puede ganar dinero con Google Ads antes de gastar. Úsala con cada cliente o nicho nuevo.
---

1. Pregunta: servicio, zona, venta media, margen % sin publicidad, % de contactos que compran, capacidad mensual, presupuesto.
2. El CPC sale del Planificador de palabras clave de su zona. Si no lo hay, usa un rango y márcalo como SUPOSICIÓN.
3. Lanza `scripts/rentabilidad.py` tres veces: pesimista, normal y optimista. Conversión de landing nueva: 3 %, 5 % y 8 % como suposiciones.
4. Guarda `clientes/NOMBRE/ficha.md` con datos, origen de cada uno, resultado y decisión.
5. Veredicto: SÍ, PRUEBA o NO. Si el caso normal pierde dinero, di NO y propone servicio de más valor, otra zona o no anunciarse.
