#!/usr/bin/env python3
"""Cronometra un guion de Short y comprueba las reglas del método.

Uso: cronometro.py guion.md [palabras por segundo, por defecto 2.7]
"""
import re
import sys
from pathlib import Path


def leer(texto):
    bloque = re.search(r"```guion\n(.*?)```", texto, re.S)
    if not bloque:
        sys.exit("No encuentro el bloque ```guion")
    marca, frases = None, []
    for linea in bloque[1].splitlines():
        if m := re.fullmatch(r"\[(\w+)\]\s*", linea):
            marca = m[1]
        elif voz := re.sub(r"\([^)]*\)", "", linea).strip():
            frases.append((marca, voz))
            marca = None
    return frases


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ritmo = float(sys.argv[2]) if len(sys.argv) > 2 else 2.7
    frases = leer(Path(sys.argv[1]).read_text(encoding="utf-8"))
    t, marcas = 0.0, []
    for marca, voz in frases:
        if marca:
            marcas.append((marca, t))
        print(f"{t:5.1f}  {'[' + marca + ']' if marca else '':<12} {voz}")
        t += len(voz.split()) / ritmo
    total = t

    def cuando(nombre):
        return next((s for m, s in marcas if m == nombre), None)

    juego, respuesta = cuando("JUEGO"), cuando("RESPUESTA")
    novedades = [s for _, s in marcas] + [total]
    hueco = max((b - a for a, b in zip(novedades, novedades[1:])), default=total)
    largas = [f for _, v in frases for f in re.split(r"(?<=[.?!…])\s+", v) if len(f.split()) > 15]
    primera = frases[0][1].lower()
    pruebas = [
        (50 <= total <= 65, f"Dura {total:.0f} s (50-65)"),
        (juego is not None and juego <= 10, f"Lo que está en juego: segundo {juego and round(juego)} (antes del 10)"),
        (sum(m == "GIRO" for m, _ in marcas) >= 3, "Al menos 3 giros"),
        (hueco <= 15, f"Tramo más largo sin novedad: {hueco:.0f} s (máximo 15)"),
        (respuesta is not None and respuesta / total >= 2 / 3,
         f"Respuesta al {(respuesta or 0) / total:.0%} (desde el 67 %)"),
        (not re.match(r"¿?(hola|sab[ií]as|hoy|en este v[ií]deo)", primera), "No empieza con saludo ni «sabías que»"),
        (not re.search(r"suscr[ií]b|dale a like|segunda parte|s[ií]gueme", " ".join(v for _, v in frases).lower()),
         "No pide nada"),
        (len(largas) <= 1, f"Frases de más de 15 palabras: {len(largas)} (máximo 1)"),
    ]
    print(f"\n{sum(len(v.split()) for _, v in frases)} palabras a {ritmo} por segundo")
    for bien, texto in pruebas:
        print("✅" if bien else "❌", texto)
    sys.exit(not all(b for b, _ in pruebas))


if __name__ == "__main__":
    main()
