#!/usr/bin/env python3
"""Genera la web en publico/.

  python3 construir.py             vista previa (Google no la indexa)
  python3 construir.py --publicar  versión final; se niega si faltan datos o revisiones
"""
import html, json, pathlib, re, shutil, sys

RAIZ = pathlib.Path(__file__).parent
SALIDA = RAIZ / "publico"
IDIOMAS = ["en", "de", "nl"]
CLAVES_JS = ["locale", "evento", "r_titulo", "r_renta", "r_impuesto", "r_plazo", "r_comp", "r_entre", "r_cal",
             "r_aviso2027", "e_valor", "e_dias", "e_cuota", "e_otros"]

CSS = """:root{color-scheme:light;--t:#17324a;--a:#b5451b;--f:#f7f4ee;--l:#d5cdbf}
*{box-sizing:border-box}body{margin:0;font:17px/1.6 system-ui,sans-serif;color:#1d2830;background:#fff}
header,main,footer{max-width:760px;margin:auto;padding:16px 20px}header{display:flex;flex-wrap:wrap;gap:8px 20px;justify-content:space-between}
header a,footer a{color:var(--t)}.marca{font-weight:700;text-decoration:none}nav a{margin-left:12px}nav a[aria-current]{font-weight:700;text-decoration:none}
h1{font-size:clamp(1.6rem,5vw,2.2rem);line-height:1.2;color:var(--t);text-wrap:balance}h2{color:var(--t);margin-top:2em;line-height:1.3}
form,.res{background:var(--f);border:1px solid var(--l);border-radius:10px;padding:20px;margin:24px 0}
.campo{margin-bottom:18px}label{display:block;font-weight:600}.linea{display:flex;gap:8px;font-weight:400;align-items:flex-start}.linea input{width:20px;height:20px;margin-top:4px;flex:none}
input:not([type=checkbox]),select{width:100%;min-height:46px;font:inherit;padding:8px 10px;border:1px solid #857b6b;border-radius:6px;background:#fff}
small{display:block;color:#4d5a63}button{font:inherit;font-weight:700;min-height:48px;padding:10px 22px;border:0;border-radius:6px;background:var(--a);color:#fff;cursor:pointer}
button.sec{background:var(--t)}:focus-visible{outline:3px solid #1a73e8;outline-offset:2px}.error{color:#a31515;font-weight:600}.total{font-size:1.9rem;font-weight:700;color:var(--t);margin:0}
.res h2{margin-top:0}table{border-collapse:collapse;width:100%}th,td{text-align:left;padding:8px;border-bottom:1px solid var(--l)}.anuncio{margin:40px 0;min-height:310px}.anuncio small{text-align:center}.anuncio ins{display:block;min-height:280px}
.nota,footer{font-size:.92rem;color:#4d5a63}"""

APP = """(function(){"use strict";
var T=JSON.parse(document.getElementById("textos").textContent),f=document.getElementById("calc"),r=document.getElementById("res"),M=window.Motor210;
var eur=function(n){return new Intl.NumberFormat(T.locale,{style:"currency",currency:"EUR"}).format(n)};
var dia=function(s){return new Intl.DateTimeFormat(T.locale,{dateStyle:"long",timeZone:"UTC"}).format(new Date(s+"T00:00:00Z"))};
var rango=function(a,b){return a===b?eur(a):eur(a)+" "+T.r_entre+" "+eur(b)};
var num=function(n){return f.elements[n].value.trim()===""?NaN:Number(f.elements[n].value)};
var p=function(t,c){var e=document.createElement("p");e.textContent=t;if(c)e.className=c;r.appendChild(e);return e};
function ajusta(){var y=Number(f.elements.anio.value);document.getElementById("c-otros").hidden=y<2027;document.getElementById("c-rev").hidden=y>=2027||f.elements.sin.checked}
f.addEventListener("change",ajusta);ajusta();
f.addEventListener("submit",function(ev){ev.preventDefault();r.textContent="";r.hidden=false;
 f.querySelectorAll("[aria-invalid]").forEach(function(e){e.removeAttribute("aria-invalid")});
 var y=Number(f.elements.anio.value),d={anio:y,valor:num("valor"),sinCatastral:f.elements.sin.checked,dias:num("dias"),cuota:num("cuota"),otros:y>=2027?num("otros"):0,tipo:Number(f.elements.tipo.value),revisado:f.elements.rev.value};
 var x=M.calcula(d);
 if(x.error){p(T["e_"+x.error],"error");var c=f.elements[x.error];c.setAttribute("aria-invalid","true");c.focus();return}
 var h=document.createElement("h2");h.textContent=T.r_titulo+" · "+y;r.appendChild(h);
 p(T.r_impuesto);p(rango(x.min,x.max),"total");p(T.r_renta+": "+rango(x.rentaMin,x.rentaMax));
 p(T.r_plazo+": "+dia(x.plazo[0])+" – "+dia(x.plazo[1]));
 if(y===2026){var z=M.calcula(Object.assign({},d,{anio:2027}));p(T.r_comp+": "+rango(x.min,x.max)+" → "+eur(z.min))}
 if(y>=2026)p(T.r_aviso2027,"nota");
 var b=document.createElement("button");b.type="button";b.className="sec";b.textContent=T.r_cal;
 b.addEventListener("click",function(){var a=document.createElement("a"),u=URL.createObjectURL(new Blob([M.calendario(y,T.evento)],{type:"text/calendar"}));a.href=u;a.download="modelo-210-"+y+".ics";a.click();setTimeout(function(){URL.revokeObjectURL(u)},1000)});r.appendChild(b);
});})();"""


def pendientes(cfg):
    faltan = [k for k in ("dominio", "titular", "nif", "direccion", "email") if not cfg[k] or cfg[k].startswith("TU")]
    if cfg["dominio"].startswith("http") or "/" in cfg["dominio"]:
        faltan.append("dominio (sin https:// ni barras)")
    if cfg["adsense_editor"] and not re.fullmatch(r"pub-\d{16}", cfg["adsense_editor"]):
        faltan.append("adsense_editor (formato pub-1234567890123456)")
    if cfg["adsense_bloque"] and not (cfg["adsense_editor"] and re.fullmatch(r"\d{10}", cfg["adsense_bloque"])):
        faltan.append("adsense_bloque (10 cifras, y necesita adsense_editor)")
    faltan += [f"revisión nativa de '{i}'" for i in ("de", "nl") if i not in cfg["idiomas_revisados_por_nativo"]]
    return faltan


def ruta(t, legal=False):
    return "/" + (t["slug"] + "/" if t["slug"] else "") + ("about/" if legal else "")


def pagina(cfg, textos, cod, legal, publicar):
    t, e = textos[cod], html.escape
    base = "https://" + cfg["dominio"]
    alternas = "".join(f'<link rel="alternate" hreflang="{c}" href="{base}{ruta(x, legal)}">' for c, x in textos.items())
    alternas += f'<link rel="alternate" hreflang="x-default" href="{base}{ruta(textos["en"], legal)}">'
    menu = "".join(f'<a href="{ruta(x, legal)}" lang="{c}"{" aria-current=page" if c == cod else ""}>{x["nombre"]}</a>' for c, x in textos.items())
    robots = "" if publicar else '<meta name="robots" content="noindex">'
    ads = ""
    if publicar and cfg["adsense_editor"] and not legal:
        ads = f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-{cfg["adsense_editor"]}" crossorigin="anonymous"></script>'
    if legal:
        datos = {k: e(cfg[k]) for k in ("titular", "nif", "direccion", "email")}
        cuerpo = f'<h1>{e(t["legal"])}</h1>' + t["legal_html"].format(anuncios=t["legal_anuncios"] if cfg["adsense_editor"] else "", **datos)
        cuerpo += f'<p><a href="{ruta(t)}">{e(t["volver"])}</a></p>'
        guion = ""
    else:
        campo = lambda n, control, ayuda="": f'<div class="campo" id="c-{n}"><label for="{n}">{e(t["f_" + n])}</label>{control}' + (f'<small id="a-{n}">{e(t[ayuda])}</small>' if ayuda else "") + "</div>"
        numero = lambda n, extra, ayuda="": f'<input id="{n}" name="{n}" type="number" inputmode="decimal" step="any" {extra}{f" aria-describedby=a-{n}" if ayuda else ""}>'
        opciones = lambda n, ops: f'<select id="{n}" name="{n}">' + "".join(f'<option value="{v}">{e(x)}</option>' for v, x in ops) + "</select>"
        cuerpo = f'<h1>{e(t["h1"])}</h1><p>{e(t["intro"])}</p><form id="calc" novalidate>'
        cuerpo += campo("anio", opciones("anio", [("2026", "2026"), ("2025", "2025"), ("2027", "2027")]))
        cuerpo += campo("valor", numero("valor", 'min="0"', "a"), "a_valor")
        cuerpo += f'<div class="campo"><label class="linea"><input type="checkbox" name="sin"> {e(t["f_sin"])}</label></div>'
        cuerpo += campo("tipo", opciones("tipo", [("0.19", t["o_ue"]), ("0.24", t["o_no"])]))
        cuerpo += campo("rev", opciones("rev", [("nose", t["o_nose"]), ("si", t["o_si"]), ("no", t["o_nor"])]))
        cuerpo += campo("dias", numero("dias", 'min="1" max="365" value="365"'))
        cuerpo += campo("cuota", numero("cuota", 'min="0" max="100" value="100"', "a"), "a_cuota")
        cuerpo += campo("otros", numero("otros", 'min="0" value="0"', "a"), "a_otros")
        cuerpo += f'<button>{e(t["boton"])}</button></form><section class="res" id="res" aria-live="polite" hidden></section>'
        if ads and cfg["adsense_bloque"]:
            cuerpo += (f'<aside class="anuncio"><small>{e(t["anuncio"])}</small><ins class="adsbygoogle" data-ad-client="ca-{cfg["adsense_editor"]}" '
                       f'data-ad-slot="{cfg["adsense_bloque"]}" data-ad-format="rectangle" data-full-width-responsive="false"></ins>'
                       '<script>(adsbygoogle=window.adsbygoogle||[]).push({})</script></aside>')
        cuerpo += "".join(f"<section><h2>{e(h)}</h2>{c}</section>" for h, c in t["secciones"])
        js = json.dumps({k: t[k] for k in CLAVES_JS}, ensure_ascii=False).replace("<", "\\u003c")
        guion = f'<script type="application/json" id="textos">{js}</script><script src="/motor.js"></script><script src="/app.js"></script>'
    titulo = t["legal"] if legal else t["titulo"]
    return f"""<!doctype html><html lang="{cod}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titulo)}</title><meta name="description" content="{e(t["desc"])}">{robots}<link rel="canonical" href="{base}{ruta(t, legal)}">{alternas}<link rel="icon" href="data:,"><link rel="stylesheet" href="/estilo.css">{ads}</head>
<body><header><a class="marca" href="{ruta(t)}">{e(cfg["nombre_web"])}</a><nav>{menu}</nav></header><main>{cuerpo}</main>
<footer><p>{e(t["aviso"])}</p><p>{e(t["revisado"])} {cfg["revisado_en"]}. <a href="{ruta(t, True)}">{e(t["legal"])}</a></p></footer>{guion}</body></html>
"""


def main():
    publicar = "--publicar" in sys.argv[1:]
    cfg = json.loads((RAIZ / "config.json").read_text("utf-8"))
    if publicar and (faltan := pendientes(cfg)):
        sys.exit("No se puede publicar todavía. Falta en config.json:\n- " + "\n- ".join(faltan))
    textos = {i: json.loads((RAIZ / "textos" / f"{i}.json").read_text("utf-8")) for i in IDIOMAS}
    if SALIDA.exists():
        shutil.rmtree(SALIDA)
    SALIDA.mkdir()
    urls = []
    for cod, t in textos.items():
        for legal in (False, True):
            destino = SALIDA / ruta(t, legal).strip("/") / "index.html"
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(pagina(cfg, textos, cod, legal, publicar), "utf-8")
            urls.append(f'<url><loc>https://{cfg["dominio"]}{ruta(t, legal)}</loc><lastmod>{cfg["revisado_en"]}</lastmod></url>')
    (SALIDA / "estilo.css").write_text(CSS, "utf-8")
    (SALIDA / "app.js").write_text(APP, "utf-8")
    shutil.copy(RAIZ / "motor.js", SALIDA / "motor.js")
    if publicar:
        (SALIDA / "robots.txt").write_text(f'User-agent: *\nAllow: /\nSitemap: https://{cfg["dominio"]}/sitemap.xml\n')
        (SALIDA / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(urls) + "</urlset>")
        if cfg["adsense_editor"]:
            (SALIDA / "ads.txt").write_text(f'google.com, {cfg["adsense_editor"]}, DIRECT, f08c47fec0942fa0\n')
    print(f"{'Versión final' if publicar else 'Vista previa'} creada en {SALIDA} ({len(urls)} páginas).")


if __name__ == "__main__":
    main()
