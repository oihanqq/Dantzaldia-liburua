#!/usr/bin/env python3
"""Genera la web en publico/.

  python3 construir.py             vista previa (Google no la indexa)
  python3 construir.py --publicar  versión final; se niega si faltan datos o revisiones

El inglés está en contenido/*.html (cabecera «clave: valor», una línea --- y el texto).
Alemán y holandés tienen solo la calculadora (textos/de.json y nl.json) y salen
publicados cuando los apuntas en idiomas_revisados_por_nativo.
"""
import datetime, html, json, pathlib, re, shutil, sys

RAIZ = pathlib.Path(__file__).parent
SALIDA = RAIZ / "publico"
e = html.escape
UE, NO = "EU, Iceland, Norway or Liechtenstein (19%)", "UK, Switzerland, USA or elsewhere (24%)"
TIPO = [("0.24", NO), ("0.19", UE)]
REV = [("nose", "I don't know: show both"), ("si", "Yes (1.1%)"), ("no", "No (2%)")]
REV_P = "Were cadastral values in the municipality revised together since 1 January 2012?"
REGIONES = [("valencia", "Valencian Community (Costa Blanca)"), ("andalucia", "Andalusia (Costa del Sol)"), ("baleares", "Balearic Islands"),
            ("canarias", "Canary Islands"), ("murcia", "Murcia"), ("cataluna", "Catalonia"), ("madrid", "Madrid"), ("galicia", "Galicia"),
            ("asturias", "Asturias"), ("cantabria", "Cantabria"), ("aragon", "Aragon"), ("clm", "Castilla-La Mancha"), ("cyl", "Castilla y León"),
            ("extremadura", "Extremadura"), ("larioja", "La Rioja")]
VC, VC_A = "Cadastral value of the whole property (€)", "Look for “valor catastral” on your IBI bill."
CUOTA = ("cuota", "Your share of ownership (%)", "n", 'min="0" max="100" value="50"', "Do it once per owner.")

# (nombre, etiqueta, clase, atributos u opciones, ayuda)   n = número, d = fecha, s = lista
FORMULARIOS = {
    "atrasados": [("valor", VC, "n", 'min="0" value="90000"', VC_A), ("anios", "Which years did you miss?", "c", range(2021, 2027), "Normally only years still inside the four-year limit are shown."),
                  ("tipo", "Where were you tax resident?", "s", TIPO, ""), ("rev", REV_P, "s", REV, "The guide on cadastral value shows where to check."), CUOTA,
                  ("compra", "Date you bought it, if it was in one of those years", "d", "", "Leave empty if you already owned it."),
                  ("presenta", "Date you expect to file", "d", 'value="2027-01-15" data-hoy="1"', "Waiting can add 1% for each month.")],
    "alquiler": [("ingresos", "Total rent received in 2026, before any deduction (€)", "n", 'min="0" value="14000"', "All owners together, including what the platform kept as commission."),
                 ("gastos", "Costs tied to the letting (€)", "n", 'min="0" value="4500"', "Only the part for the days it was let: agency, cleaning, IBI, insurance, repairs, interest, depreciation."),
                 ("alquilados", "Days it was let in 2026", "n", 'min="1" max="365" value="110"', ""), ("tipo", "Where are you tax resident?", "s", TIPO, ""),
                 ("valor", VC, "n", 'min="0" value="90000"', VC_A), ("rev", REV_P, "s", REV, ""), CUOTA],
    "venta": [("precio", "Sale price (€)", "n", 'min="0" value="310000"', ""), ("gventa", "Selling costs you paid (€)", "n", 'min="0" value="14000"', "Agency, lawyer, plusvalía tax."),
              ("coste", "Price you paid when you bought (€)", "n", 'min="0" value="210000"', ""), ("gcompra", "Costs and taxes when you bought (€)", "n", 'min="0" value="23000"', "Transfer tax or VAT, notary, registry, lawyer."),
              ("mejoras", "Improvements with invoices (€)", "n", 'min="0" value="8000"', "An extension counts. Repainting or repairs do not."), ("amort", "Depreciation if you ever let it (€)", "n", 'min="0" value="0"', "If it was let, a minimum depreciation counts even if you never claimed it."),
              ("cuota", "Your share of ownership (%)", "n", 'min="0" max="100" value="100"', "Enter 100 for a married couple filing one joint return."), ("fecha", "Date of sale", "d", 'value="2027-02-15"', "")],
    "compra": [("region", "Region", "s", REGIONES, "The Basque Country and Navarre set their own taxes and are not included."), ("precio", "Price (€)", "n", 'min="0" value="240000"', "If the Catastro “reference value” is higher, enter that figure for the tax."),
               ("nueva", "Type of home", "s", [("0", "Resale home"), ("1", "New home from a developer")], ""), ("otros", "Notary, registry and lawyer (% of price)", "n", 'min="0" max="20" value="2"', "Our assumption, not an official rate. Replace it with your quotes.")],
}
ERRORES = {"e_ingresos": "Enter the rent you received, above 0.", "e_gastos": "Enter 0 or more.", "e_alquilados": "Enter between 1 and 365 days.", "e_presenta": "Enter a filing date between 2026 and 2031.",
           "e_compra": "Check the purchase date: it must be before the filing date.", "e_anios": "Tick at least one year.", "e_precio": "Enter a price above 0.", "e_coste": "Enter the price you paid, above 0.",
           "e_gventa": "Enter 0 or more.", "e_gcompra": "Enter 0 or more.", "e_mejoras": "Enter 0 or more.", "e_amort": "Enter 0 or more.", "e_fecha": "Enter the date of sale.", "e_otros": "Enter between 0 and 20.",
           "e_region": "Choose a region.", "e_canarias": "New homes in the Canary Islands pay IGIC instead of VAT, with their own rules. We do not calculate that yet."}
FECHAS = [("2026-12-31", "31 December 2026", "last day to file tax year 2025 for a home you use yourself."), ("2027-04-20", "1 to 20 April 2027", "rent received in 2026 (yearly return)."),
          ("2027-12-31", "1 April to 31 December 2027", "tax year 2026 for a home you use yourself."), ("2028-04-20", "1 to 20 April 2028", "rent received in 2027 (yearly return)."),
          ("2028-12-31", "1 April to 31 December 2028", "tax year 2027, the first with the new scale.")]
LOGO = '<svg viewBox="0 0 34 34" aria-hidden="true"><path fill="#fff" d="M0 0h34v34H0z"/><path fill="#1b3c8c" d="M0 0l17 17L0 34zM34 0L17 17l17 17z"/><path fill="#f6c833" d="M17 8l9 9-9 9-9-9z"/></svg>'
CASA = """<svg viewBox="0 0 600 470" role="img" aria-label="White house with a blue door above the sea"><defs><linearGradient id="mar" gradientUnits="userSpaceOnUse" x1="-220" y1="0" x2="90" y2="0"><stop stop-color="#2f69c2" stop-opacity="0"/><stop offset="1" stop-color="#2f69c2"/></linearGradient></defs>
<circle cx="468" cy="96" r="54" fill="#f6c833"/><path d="M-220 262h2400v208H-220z" fill="url(#mar)"/><path d="M-60 262c90-40 188-52 250-20 40-30 84-34 120 20z" fill="#2c57ab"/><path d="M40 300h90M330 292h120M480 330h84M20 352h60" stroke="#8fb8ec" stroke-width="5" stroke-linecap="round"/>
<path d="M505 290l0-62 34 52z" fill="#fff"/><path d="M500 290l-24-6 24-44z" fill="#dfe8fa"/><path d="M468 296h82l-14 16h-54z" fill="#c4512d"/>
<path d="M-1600 480v-44h1400c80 0 140-12 200-28 120-34 250-40 380-18 90 15 160 30 220 34h1600v56z" fill="#e9c877"/><path d="M-1600 480v-22h1400c80 0 140-10 200-22 150-26 330-20 600 14h1600v30z" fill="#d9b25c"/>
<path d="M112 214h250v218H112z" fill="#fff"/><path d="M300 214h62v218h-62z" fill="#d6e0f4"/><path d="M96 214l26-34h232l26 34z" fill="#c4512d"/><path d="M96 214h284v11H96z" fill="#9d3d20"/>
<path d="M226 128h92v86h-92z" fill="#fff"/><path d="M290 128h28v52h-28z" fill="#d6e0f4"/><path d="M216 128l14-20h84l14 20z" fill="#c4512d"/><path d="M252 180v-22a14 14 0 0 1 28 0v22z" fill="#1b3c8c"/>
<path d="M186 432v-92a32 32 0 0 1 64 0v92z" fill="#1b3c8c"/><path d="M218 309v123" stroke="#6f93d8" stroke-width="3"/><circle cx="228" cy="378" r="4" fill="#f6c833"/>
<path d="M132 268h34v48h-34zM312 268h34v48h-34z" fill="#1b3c8c"/><path d="M126 316h46v7h-46zM306 316h46v7h-46z" fill="#c4512d"/><path d="M149 268v48M329 268v48" stroke="#6f93d8" stroke-width="3"/>
<g fill="#d6357c"><circle cx="118" cy="240" r="17"/><circle cx="104" cy="262" r="20"/><circle cx="122" cy="282" r="14"/><circle cx="98" cy="292" r="16"/><circle cx="112" cy="316" r="12"/><circle cx="138" cy="232" r="11"/></g><g fill="#f07aac"><circle cx="112" cy="236" r="6"/><circle cx="98" cy="258" r="7"/><circle cx="94" cy="288" r="5"/></g><path d="M106 300c-8 50-6 90-2 132" stroke="#5b7a35" stroke-width="7" fill="none"/>
<path d="M402 436c4-60 2-120-8-176" stroke="#8a5a2b" stroke-width="13" fill="none" stroke-linecap="round"/><g fill="none" stroke="#3f7a3b" stroke-width="13" stroke-linecap="round"><path d="M394 258c-30-26-62-22-80 6M394 258c-14-38-46-52-74-40M394 258c10-40 42-56 72-42M394 258c32-24 64-16 80 14M394 258c22 8 36 30 34 58"/></g>
<path d="M262 432h42l-6 28h-30z" fill="#c4512d"/><path d="M283 432c-20-18-22-36-14-46 8 8 12 18 14 30 2-18 10-30 22-34 4 18-6 38-22 50z" fill="#3f7a3b"/></svg>"""
MENU = [("missed-years-calculator", "Missed years"), ("modelo-210-calculator", "Yearly tax"), ("rental-tax-calculator", "Renting"), ("selling-calculator", "Selling"), ("buying-costs-calculator", "Buying"), ("guides", "Guides"), ("about", "About")]


def pendientes(cfg):
    faltan = [k for k in ("nombre_web", "dominio", "titular", "nif", "direccion", "email") if not cfg[k] or cfg[k].startswith("TU")]
    if cfg["dominio"].startswith("http") or "/" in cfg["dominio"]:
        faltan.append("dominio (sin https:// ni barras)")
    if cfg["adsense_editor"] and not re.fullmatch(r"pub-\d{16}", cfg["adsense_editor"]):
        faltan.append("adsense_editor (formato pub-1234567890123456)")
    if cfg["adsense_bloque"] and not (cfg["adsense_editor"] and re.fullmatch(r"\d{10}", cfg["adsense_bloque"])):
        faltan.append("adsense_bloque (10 cifras, y necesita adsense_editor)")
    if bool(cfg["socio_nombre"]) != bool(cfg["socio_url"]) or (cfg["socio_url"] and not cfg["socio_url"].startswith("https://")):
        faltan.append("socio_nombre y socio_url (los dos, y la dirección con https://)")
    if not cfg["textos_leidos_por_titular"]:
        faltan.append("textos_leidos_por_titular: ponlo en true cuando hayas leído y aceptado todas las páginas")
    return faltan


class Web:
    def __init__(self, cfg, publicar):
        self.cfg, self.publicar = cfg, publicar
        self.base = "https://" + cfg["dominio"]
        self.idiomas = [i for i in ("de", "nl") if not publicar or i in cfg["idiomas_revisados_por_nativo"]]
        self.t = {i: json.loads((RAIZ / "textos" / f"{i}.json").read_text("utf-8")) for i in ["en"] + self.idiomas}
        self.paginas = {}
        for f in sorted((RAIZ / "contenido").rglob("*.html")):
            cab, cuerpo = f.read_text("utf-8").split("\n---\n", 1)
            p = dict(l.split(": ", 1) for l in cab.splitlines())
            slug = f.relative_to(RAIZ / "contenido").with_suffix("").as_posix()
            p.update(slug="" if slug == "index" else slug, cuerpo=cuerpo)
            self.paginas[p["slug"]] = p
        self.guias = sorted((p for s, p in self.paginas.items() if s.startswith("guides/")), key=lambda p: int(p["orden"]))

    # ---- piezas ----
    def form(self, util, t=None):
        out = [f'<form class="calc" data-util="{util}" novalidate>']
        for n, etiqueta, clase, extra, ayuda in FORMULARIOS[util] if util != "propio" else self.campos_propio(t):
            desc = f' aria-describedby="a-{n}"' if ayuda else ""
            nota = f'<small id="a-{n}">{e(ayuda)}</small>' if ayuda else ""
            if clase == "c":
                marcadas = "".join(f'<label class="linea"><input type="checkbox" name="{n}" value="{y}"{" checked" if y in (2023, 2024, 2025) else ""}> {y}</label>' for y in extra)
                out.append(f'<fieldset><legend>{e(etiqueta)}</legend><div class="casillas">{marcadas}</div>{nota}</fieldset>')
                continue
            if clase == "b":
                out.append(f'<div class="campo"><label class="linea"><input type="checkbox" id="{n}" name="{n}"> {e(etiqueta)}</label></div>')
                continue
            if clase == "s":
                control = f'<select id="{n}" name="{n}"{desc}>' + "".join(f'<option value="{v}">{e(x)}</option>' for v, x in extra) + "</select>"
            elif clase == "d":
                control = f'<input id="{n}" name="{n}" type="date" {extra}{desc}>'
            else:
                control = f'<input id="{n}" name="{n}" type="number" inputmode="decimal" step="any" {extra}{desc}>'
            out.append(f'<div class="campo" id="c-{n}"><label for="{n}">{e(etiqueta)}</label>{control}{nota}</div>')
        T = {k: v for k, v in (t or self.t["en"]).items() if k == "locale" or k == "evento" or k[:2] in ("r_", "e_")}
        if not t:
            T.update(ERRORES if util != "propio" else {})
        datos = json.dumps(T, ensure_ascii=False).replace("<", "\\u003c")
        out.append(f'<button>{e((t or self.t["en"])["boton"])}</button></form>')
        return ('<div class="util">' + "".join(out) + '<section class="res" id="res" aria-live="polite"></section></div>'
                f'<script type="application/json" id="textos">{datos}</script>')

    def campos_propio(self, t):
        return [("anio", t["f_anio"], "s", [(y, y) for y in ("2026", "2025", "2027")], ""), ("valor", t["f_valor"], "n", 'min="0" value="150000"', t["a_valor"]),
                ("sin", t["f_sin"], "b", "", ""), ("tipo", t["f_tipo"], "s", [("0.24", t["o_no"]), ("0.19", t["o_ue"])], ""),
                ("rev", t["f_rev"], "s", [("nose", t["o_nose"]), ("si", t["o_si"]), ("no", t["o_nor"])], ""), ("dias", t["f_dias"], "n", 'min="1" max="365" value="365"', ""),
                ("cuota", t["f_cuota"], "n", 'min="0" max="100" value="100"', t["a_cuota"]), ("otros", t["f_otros"], "n", 'min="0" value="0"', t["a_otros"])]

    def anuncio(self, t):
        c = self.cfg
        if not (self.publicar and c["adsense_bloque"]):
            return ""
        return (f'<aside class="anuncio"><small>{e(t["anuncio"])}</small><ins class="adsbygoogle" data-ad-client="ca-{c["adsense_editor"]}" data-ad-slot="{c["adsense_bloque"]}" '
                'data-ad-format="rectangle" data-full-width-responsive="false"></ins><script>(adsbygoogle=window.adsbygoogle||[]).push({})</script></aside>')

    def socio(self):
        c = self.cfg
        if not c["socio_nombre"]:
            return ('<aside class="clave"><h2>Would you rather have someone file it?</h2><p>Ask two or three gestorías or tax advisers for a written quote. Check four things: the price per person and per year, '
                    'who signs as your representative, that you get the stamped receipt, and that they answer in your language.</p></aside>')
        return (f'<aside class="socio"><small>Paid partner</small><h2>Would you rather have someone file it?</h2><p>{e(c["socio_nombre"])} prepares and files Modelo 210 for non-residents. '
                f'We earn a fee if you contact them through this link. It does not change our figures.</p><a class="btn" href="{e(c["socio_url"])}" rel="sponsored noopener">Ask {e(c["socio_nombre"])} for a quote</a></aside>')

    def barras(self):
        """Impuesto al 24 % antes y después de 2027. Los importes salen de la escala oficial."""
        def esc(b):
            r = d = 0
            for h, p in ((1e5, .011), (5e5, .015), (1e6, .02), (9e9, .03)):
                r += max(0, min(b, h) - d) * p
                d = h
            return r
        out = []
        for v in (50000, 100000, 150000, 250000, 500000):
            filas = "".join(f'<div class="barra"><span>{n}</span><i style="--p:{x / 2400 * 100:.1f}%;--k:{k}">€{x:,.0f}</i></div>'
                            for n, x, k in (("2026 at 1.1%", v * .011 * .24, "#8aa4dc"), ("2026 at 2%", v * .02 * .24, "#c9a227"), ("2027", esc(v) * .24, "#1b3c8c")))
            out.append(f'<div class="g"><b>Cadastral value €{v:,}</b>{filas}</div>')
        return '<div class="barras">' + "".join(out) + "</div>"

    def lista(self, pags):
        return '<ul class="lista">' + "".join(f'<li><a href="/{p["slug"]}/">{e(p["corto"])}</a><p>{e(p["resumen"])}</p></li>' for p in pags) + "</ul>"

    def rellena(self, s, t):
        c = self.cfg
        util = lambda m: self.form(m[1], t if m[1] == "propio" else None)
        s = re.sub(r"\{\{form:(\w+)\}\}", util, s)
        revisor = f'<p>Figures and texts reviewed by {e(c["revisor_nombre"])}, {e(c["revisor_cargo"])}.</p>' if c["revisor_nombre"] else ""
        ads = "" if not c["adsense_editor"] else ("<h2>Advertising</h2><p>This site shows ads from Google AdSense. Google and other vendors use cookies to serve ads based on earlier visits to this and other sites. "
              "In the European Economic Area, the United Kingdom and Switzerland you are asked for your choice first, and you can change it at any time. You can also turn off personalised ads in "
              '<a href="https://adssettings.google.com/">Google Ads Settings</a>. Read <a href="https://policies.google.com/technologies/partner-sites">how Google uses data from sites that use its services</a>.</p>')
        medida = "" if not c["cloudflare_token"] else "<h2>Visitor statistics</h2><p>We count visits with Cloudflare Web Analytics, which does not use cookies or follow you to other sites.</p>"
        valores = {"anuncio": self.anuncio(t), "socio": self.socio(), "barras": self.barras(), "revisor": revisor, "privacidad_anuncios": ads, "privacidad_medida": medida, "casa": CASA,
                   "calculadoras": self.lista([self.paginas[s] for s, _ in MENU[:5]]), "guias": self.lista(self.guias), "guias4": self.lista(self.guias[:4]), "fechas": "".join(f"<p><strong>{d}:</strong> {x}</p>" for f, d, x in FECHAS if f >= datetime.date.today().isoformat()), "dominio": c["dominio"], "nombre": e(c["nombre_web"]),
                   "socio_si": f'<p>Our paid partner at the moment is {e(c["socio_nombre"])}.</p>' if c["socio_nombre"] else "<p>We have no paid partner at the moment.</p>",
                   **{k: e(c[k]) for k in ("titular", "nif", "direccion", "email", "revisado_en")}}
        return re.sub(r"\{\{(\w+)\}\}", lambda m: valores[m[1]], s)

    # ---- páginas ----
    def documento(self, lang, ruta, titulo, desc, cuerpo, t, alternas=(), ads=True, indexar=True, menu=True, clase=""):
        c = self.cfg
        cab = f'<link rel="canonical" href="{self.base}{ruta}">' if indexar else ""
        cab += "".join(f'<link rel="alternate" hreflang="{l}" href="{self.base}{r}">' for l, r in alternas)
        if not self.publicar or not indexar:
            cab += '<meta name="robots" content="noindex">'
        if self.publicar and c["adsense_editor"]:
            cab += f'<meta name="google-adsense-account" content="ca-{c["adsense_editor"]}">'
            if ads and indexar:
                cab += f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-{c["adsense_editor"]}" crossorigin="anonymous"></script>'
        guion = '<script src="/motor.js"></script><script src="/app.js"></script>' if "data-util" in cuerpo else ""
        if self.publicar and c["cloudflare_token"]:
            guion += f"""<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token":"{e(c["cloudflare_token"])}"}}'></script>"""
        cabecera = pie = ""
        if menu:
            aqui = ruta.strip("/")
            if lang == "en":
                enlaces = "".join(f'<a href="/{s}/"{" aria-current=page" if s == aqui else ""}>{n}</a>' for s, n in MENU)
                legal = '<div><b>Site</b><a href="/about/">About and method</a><a href="/contact/">Contact</a><a href="/for-agents/">For agents and advisers</a><a href="/privacy/">Privacy and cookies</a><a href="/terms/">Terms and legal notice</a></div>'
            else:
                enlaces = f'<a href="/{t["slug"]}/">{e(t["inicio"])}</a><a href="/{t["slug"]}/about/">{e(t["legal"])}</a>'
                legal = f'<div><a href="/{t["slug"]}/about/">{e(t["legal"])}</a></div>'
            otros = "".join(f'<a href="{r}" lang="{l}">{self.t[l]["nombre"]}</a>' for l, r in [("en", "/"), *((i, f"/{i}/") for i in self.idiomas)] if l != lang)
            cabecera = (f'<a class="salto" href="#m">{e(t["saltar"])}</a><header class="sitio"><div class="w"><a class="marca" href="{"/" if lang == "en" else "/" + t["slug"] + "/"}">{LOGO}{e(c["nombre_web"])}</a>'
                        f'<nav class="ancha" aria-label="Main">{enlaces}</nav><details><summary>Menu</summary><nav aria-label="Menu">{enlaces}</nav></details></div></header>')
            calc = '<div><b>Calculators</b>' + "".join(f'<a href="/{s}/">{n}</a>' for s, n in MENU[:5]) + "</div>" if lang == "en" else ""
            pie = (f'<div class="azul" aria-hidden="true"></div><footer class="sitio"><div class="w"><div><p><b>{e(c["nombre_web"])}</b></p><p>{e(t["aviso"])}</p><p>{e(t["revisado"])} {c["revisado_en"]}.</p></div>{calc}{legal}'
                   + (f"<div>{otros}</div>" if otros else "") + "</div></footer>")
        return (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(titulo)}</title><meta name="description" content="{e(desc)}">{cab}'
                f'<meta name="theme-color" content="#1b3c8c"><link rel="icon" href="/icono.svg" type="image/svg+xml"><link rel="preload" href="/figtree.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/estilo.css"></head>'
                f'<body class="{clase}">{cabecera}<main id="m" class="{"" if ruta == "/" else "pag w"}">{cuerpo}</main>{pie}{guion}</body></html>\n')

    def escribe(self, ruta, texto):
        destino = SALIDA / ruta.strip("/") / "index.html" if not ruta.endswith(".html") else SALIDA / ruta.strip("/")
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(texto, "utf-8")

    def construye(self):
        en, urls = self.t["en"], []
        alt = [("en", "/modelo-210-calculator/"), *((i, f"/{i}/") for i in self.idiomas), ("x-default", "/modelo-210-calculator/")] if self.idiomas else []
        for slug, p in self.paginas.items():
            ruta = f"/{slug}/" if slug else "/"
            cuerpo = self.rellena(p["cuerpo"], en)
            tipo = p.get("tipo", "legal")
            if tipo in ("guia", "calculadora"):
                padre = '<a href="/guides/">Guides</a> › ' if tipo == "guia" else ""
                cuerpo = f'<p class="miga"><a href="/">Home</a> › {padre}{e(p["corto"])}</p><h1>{e(p["h1"])}</h1><p class="entrada">{e(p["entrada"])}</p>' + cuerpo
                cuerpo += self.rellena('<p class="firma">Written and maintained by {{titular}}. Checked against the official sources on {{revisado_en}}. Found a mistake? <a href="/contact/">Tell us</a>.</p>', en)
                pasos = [("Home", "/")] + ([("Guides", "/guides/")] if tipo == "guia" else []) + [(p["corto"], ruta)]
                ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": self.base + r} for i, (n, r) in enumerate(pasos, 1)]}
                cuerpo += '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("<", "\\u003c") + "</script>"
            elif ruta != "/":
                cuerpo = f'<h1>{e(p["h1"])}</h1>' + cuerpo
            self.escribe(ruta, self.documento("en", ruta, p["titulo"], p["desc"], cuerpo, en, alt if slug == "modelo-210-calculator" else (), ads=tipo in ("guia", "calculadora")))
            urls.append(ruta)
        for i in self.idiomas:
            t = self.t[i]
            cuerpo = f'<h1>{e(t["h1"])}</h1><p class="entrada">{e(t["intro"])}</p>' + self.form("propio", t) + self.anuncio(t) + '<div class="texto">' + "".join(f"<section><h2>{e(h)}</h2>{x}</section>" for h, x in t["secciones"]) + "</div>"
            self.escribe(f"/{i}/", self.documento(i, f"/{i}/", t["titulo"], t["desc"], cuerpo, t, alt))
            datos = {k: e(self.cfg[k]) for k in ("titular", "nif", "direccion", "email")}
            legal = f'<h1>{e(t["legal"])}</h1><div class="texto">' + t["legal_html"].format(anuncios=t["legal_anuncios"] if self.cfg["adsense_editor"] else "", **datos) + "</div>"
            self.escribe(f"/{i}/about/", self.documento(i, f"/{i}/about/", f'{t["legal"]} · {self.cfg["nombre_web"]}', t["legal"] + ". " + self.cfg["nombre_web"] + ", Modelo 210.", legal, t, ads=False))
            urls += [f"/{i}/", f"/{i}/about/"]
        # Calculadora para incrustar en webs de agencias: sin anuncios y sin indexar
        mini = self.form("atrasados") + f'<p><small>Estimate, not tax advice. By <a href="{self.base}/missed-years-calculator/" target="_blank" rel="nofollow noopener">{e(self.cfg["nombre_web"])}</a></small></p>'
        self.escribe("/widget/missed-years/", self.documento("en", "/widget/missed-years/", "Missed years calculator", "Embeddable calculator", mini, en, ads=False, indexar=False, menu=False, clase="mini"))
        self.escribe("/404.html", self.documento("en", "/404.html", "Page not found", "This page does not exist.", '<h1>This page does not exist</h1><p class="entrada">The address may have changed. These are the pages people look for most.</p>' + self.lista([self.paginas[s] for s, _ in MENU[:5]]), en, ads=False, indexar=False))
        return urls


def main():
    publicar = "--publicar" in sys.argv[1:]
    cfg = json.loads((RAIZ / "config.json").read_text("utf-8"))
    if publicar and (faltan := pendientes(cfg)):
        sys.exit("No se puede publicar todavía. Falta en config.json:\n- " + "\n- ".join(faltan))
    if SALIDA.exists():
        shutil.rmtree(SALIDA)
    SALIDA.mkdir()
    urls = Web(cfg, publicar).construye()
    for f in ("estilo.css", "app.js", "figtree.woff2"):
        shutil.copy(RAIZ / "recursos" / f, SALIDA / f)
    shutil.copy(RAIZ / "motor.js", SALIDA / "motor.js")
    (SALIDA / "icono.svg").write_text(LOGO.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1), "utf-8")
    if publicar:
        b = "https://" + cfg["dominio"]
        (SALIDA / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {b}/sitemap.xml\n")
        (SALIDA / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{b}{u}</loc><lastmod>{cfg['revisado_en']}</lastmod></url>" for u in urls) + "</urlset>")
        if cfg["adsense_editor"]:
            (SALIDA / "ads.txt").write_text(f'google.com, {cfg["adsense_editor"]}, DIRECT, f08c47fec0942fa0\n')
    print(f"{'Versión final' if publicar else 'Vista previa'} creada en {SALIDA} ({len(urls)} páginas).")


if __name__ == "__main__":
    main()
