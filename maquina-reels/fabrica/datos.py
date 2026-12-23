#!/usr/bin/env python3
"""Descarga del INE los salarios por decil (EPA) y crea datos/ine.json y web/datos.js."""
import json, pathlib, urllib.request
R = pathlib.Path(__file__).parent.parent
def tabla(t):
    with urllib.request.urlopen(f"https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/{t}?nult=1&tip=A", timeout=90) as r:
        return [(s["Nombre"].strip(), s["Data"][0]) for s in json.load(r) if s["Data"]]
def reparto(t, pos):
    d = {}
    for n, x in tabla(t):
        p = [a.strip() for a in n.rstrip(".").split(". ")]
        if "Porcentaje variable" in p and p[1].isdigit(): d.setdefault(p[pos], {})[int(p[1])] = x["Valor"]
    return {k: [v[i] for i in range(1, 11)] for k, v in d.items() if len(v) == 10 and None not in v.values()}
lim, anio = {}, None
for n, x in tabla(82457):
    if "Límite inferior" in n: lim[int(n.split(".")[0])] = x["Valor"]; anio = x["Anyo"]
out = {"anio": anio, "limites": [lim[i] for i in range(2, 11)], "ccaa": reparto(82336, 0), "edad": reparto(82333, 0)}
for g in ("ccaa", "edad"):
    for k, v in out[g].items(): assert abs(sum(v) - 100) < .6, (k, sum(v))
assert out["limites"] == sorted(out["limites"]) and len(out["limites"]) == 9
(R / "datos/ine.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), "utf-8")
(R / "web/datos.js").write_text("const INE=" + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + ";", "utf-8")
print(anio, out["limites"], len(out["ccaa"]), "zonas,", len(out["edad"]), "edades")
print(sorted(((round(sum(v[7:]), 1), k) for k, v in out["ccaa"].items()), reverse=True)); print(list(out["edad"]))
