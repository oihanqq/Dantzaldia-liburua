#!/usr/bin/env python3
"""¿Sale rentable este negocio con Google Ads? Calcúlalo ANTES de gastar.

  python scripts/rentabilidad.py --cpc 3 --conversion 5 --cierre 10 --ticket 8000 --margen 20 \
      --inversion 900 --cuota 400

conversion = % de clics que dejan contacto | cierre = % de contactos que compran
margen = % que queda tras costes, sin contar publicidad | cuota = lo que cobra quien gestiona
"""
import argparse

RECARGO = 0.03  # costes regulatorios que Google suma en España


def calcular(cpc, conversion, cierre, ticket, margen, inversion, cuota=0):
    v, c, m = conversion / 100, cierre / 100, margen / 100
    clics = inversion / cpc
    contactos = clics * v
    clientes = contactos * c
    anuncios = inversion * (1 + RECARGO)
    margen_venta = ticket * m
    return {
        "clics": clics, "contactos": contactos, "clientes": clientes,
        "coste_contacto": anuncios / contactos, "coste_cliente": anuncios / clientes,
        "coste_cliente_con_cuota": (anuncios + cuota) / clientes,
        "margen_venta": margen_venta,
        "cpc_maximo": margen_venta * v * c / (1 + RECARGO),
        "beneficio": clientes * margen_venta - anuncios - cuota,
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for n in ("cpc", "conversion", "cierre", "ticket", "margen", "inversion"):
        p.add_argument("--" + n, type=float, required=True)
    p.add_argument("--cuota", type=float, default=0)
    a = p.parse_args()
    if min(a.cpc, a.conversion, a.cierre, a.ticket, a.margen, a.inversion) <= 0 or a.cuota < 0:
        p.error("los valores deben ser mayores que cero")
    if max(a.conversion, a.cierre, a.margen) > 100:
        p.error("los porcentajes no pueden pasar de 100")
    r = calcular(**vars(a))
    print(f"Clics al mes:                 {r['clics']:.0f}")
    print(f"Contactos al mes:             {r['contactos']:.1f}")
    print(f"Clientes al mes:              {r['clientes']:.1f}")
    print(f"Coste por contacto:           {r['coste_contacto']:.2f} €")
    print(f"Coste por cliente (anuncios): {r['coste_cliente']:.2f} €")
    print(f"Coste por cliente con cuota:  {r['coste_cliente_con_cuota']:.2f} €")
    print(f"Margen por venta:             {r['margen_venta']:.2f} €")
    print(f"CPC máximo sin perder (sin contar cuota): {r['cpc_maximo']:.2f} €")
    print(f"BENEFICIO MENSUAL DEL NEGOCIO:            {r['beneficio']:.2f} €")
    if r["beneficio"] <= 0:
        print("VEREDICTO: NO. Con estos números el negocio pierde dinero.")
    elif r["coste_cliente_con_cuota"] > r["margen_venta"] * 0.6:
        print("VEREDICTO: JUSTO. Cualquier desviación lo deja en pérdidas.")
    else:
        print("VEREDICTO: SÍ sobre el papel. Confírmalo con una prueba pequeña.")
