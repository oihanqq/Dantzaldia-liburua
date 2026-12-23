#!/usr/bin/env python3
"""Revisa la web antes de pedir AdSense.

  python3 auditar.py                      revisa publico/
  python3 auditar.py --web tudominio.com  revisa además la web ya publicada

FALLO: hay que arreglarlo antes de solicitar. AVISO: míralo y decide.
Pasar esta revisión no garantiza que Google la apruebe.
"""
import html.parser, json, pathlib, re, ssl, sys, urllib.error, urllib.request

SAL = pathlib.Path(__file__).parent / "publico"
fallos, avisos = [], []


class Lector(html.parser.HTMLParser):
    def __init__(self, texto):
        super().__init__()
        self.palabras, self.enlaces, self.h1, self.titulo, self.meta, self.pila, self.ids, self.sin_alt = [], [], 0, "", {}, [], set(), 0
        self.canonica, self.scripts, self.cuerpo = "", [], []
        self.feed(texto)

    def handle_starttag(self, t, a):
        a = dict(a)
        if t in ("title", "script", "style", "main", "header", "footer", "pre"):
            self.pila.append(t)
        self.h1 += t == "h1"
        if "id" in a: self.ids.add(a["id"])
        if t == "a" and a.get("href"): self.enlaces.append(a["href"])
        if t == "meta" and a.get("name"): self.meta[a["name"]] = a.get("content", "")
        if t == "link" and a.get("rel") == "canonical": self.canonica = a["href"]
        if t == "script" and a.get("src"): self.scripts.append(a["src"])
        if t == "img" and not a.get("alt"): self.sin_alt += 1

    def handle_endtag(self, t):
        if t in self.pila:
            while self.pila.pop() != t: pass

    def handle_data(self, d):
        if self.pila[-1:] == ["title"]: self.titulo += d
        elif "script" not in self.pila and "style" not in self.pila and "main" in self.pila: self.palabras += d.split()


def local():
    pags = {("/" + f.relative_to(SAL).as_posix()).replace("index.html", ""): f.read_text("utf-8") for f in SAL.rglob("*.html")}
    if not pags:
        sys.exit("No hay web en publico/. Ejecuta antes construir.py")
    lec = {r: Lector(s) for r, s in pags.items()}
    normales = {r: l for r, l in lec.items() if r != "/404.html" and not r.startswith("/widget/")}
    if any("noindex" in l.meta.get("robots", "") for l in normales.values()):
        fallos.append("Es la vista previa (noindex). Genera la versión final con: python3 construir.py --publicar")
    for r, l in normales.items():
        n = len(l.palabras)
        minimo = 0 if r in ("/guides/", "/contact/") or r.endswith("/about/") and r != "/about/" else 300 if r in ("/", "/about/", "/privacy/", "/terms/", "/for-agents/") else 450
        if n < minimo * .8: avisos.append(f"{r}: solo {n} palabras")
        if l.h1 != 1: fallos.append(f"{r}: tiene {l.h1} títulos h1 y debe tener uno")
        if not l.titulo or len(l.titulo) > 70: avisos.append(f"{r}: título de {len(l.titulo)} letras (mejor hasta 70)")
        if not 50 <= len(l.meta.get("description", "")) <= 165: avisos.append(f"{r}: descripción de {len(l.meta.get('description', ''))} letras (mejor 50-165)")
        if l.sin_alt: fallos.append(f"{r}: {l.sin_alt} imágenes sin texto alternativo")
        if re.search(r"TU[- ](DOMINIO|NOMBRE|NIF|DIRECCION|EMAIL)|lorem ipsum|coming soon|\{\{|under construction", pags[r], re.I): fallos.append(f"{r}: quedan textos de relleno")
        if "adsbygoogle" in pags[r] and r in ("/about/", "/contact/", "/privacy/", "/terms/"): fallos.append(f"{r}: lleva anuncios y no debe")
    for r, l in lec.items():
        for h in l.enlaces:
            if h.startswith("/"):
                ruta, _, ancla = h.partition("#")
                if ruta not in pags and not (SAL / ruta.strip("/")).is_file(): fallos.append(f"{r}: enlace roto a {h}")
                elif ancla and ancla not in lec[ruta].ids: fallos.append(f"{r}: no existe el apartado {h}")
            elif h.startswith("http://"): avisos.append(f"{r}: enlace sin https: {h}")
    enlazadas = {h.split("#")[0] for l in normales.values() for h in l.enlaces if h.startswith("/")}
    for r in normales:
        if r not in enlazadas: fallos.append(f"{r}: nadie enlaza a esta página")
    for clave, f in (("título", lambda l: l.titulo), ("descripción", lambda l: l.meta.get("description"))):
        vistos = {}
        for r, l in normales.items():
            if f(l) in vistos: fallos.append(f"{r}: mismo {clave} que {vistos[f(l)]}")
            vistos[f(l)] = r
    frases = {r: {" ".join(l.palabras[i:i + 8]) for i in range(len(l.palabras) - 7)} for r, l in normales.items()}
    rs = sorted(frases)
    for i, a in enumerate(rs):
        for b in rs[i + 1:]:
            if frases[a] and frases[b] and (p := len(frases[a] & frases[b]) / min(len(frases[a]), len(frases[b]))) > .25: avisos.append(f"{a} y {b}: comparten el {p:.0%} del texto")
    for r in ("/about/", "/contact/", "/privacy/", "/terms/", "/404.html"):
        if r not in pags: fallos.append(f"falta la página {r}")
    if "adsbygoogle" in pags.get("/404.html", ""): fallos.append("la página de error lleva anuncios")
    cfg = json.loads((SAL.parent / "config.json").read_text("utf-8"))
    if not cfg["adsense_editor"]: avisos.append("aún no has puesto adsense_editor: hazlo antes de pulsar «Solicitar revisión»")
    elif cfg["adsense_editor"] not in (SAL / "ads.txt").read_text() if (SAL / "ads.txt").exists() else True: fallos.append("ads.txt falta o no lleva tu número de editor")
    if not cfg["revisor_nombre"]: avisos.append("nadie con experiencia fiscal firma los textos (revisor_nombre). No es obligatorio, pero da confianza")
    total = sum(len(l.palabras) for l in normales.values())
    print(f"{len(normales)} páginas, {total} palabras, {len(enlazadas)} páginas enlazadas.")
    return sorted(normales)


def abre(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (revision propia)"}), timeout=15, context=ssl.create_default_context()) as r:
            return r.status, r.url, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as x:
        return x.code, u, ""
    except OSError as x:
        return 0, u, str(x)


def en_vivo(dom, rutas):
    est, url, _ = abre(f"http://{dom}/")
    if est != 200 or not url.startswith("https://"): fallos.append(f"http://{dom} no lleva a la versión segura https ({est})")
    for r in rutas:
        est, _, s = abre(f"https://{dom}{r}")
        if est != 200: fallos.append(f"{r}: la web publicada responde {est}")
        elif "noindex" in s: fallos.append(f"{r}: publicada con noindex")
    if abre(f"https://{dom}/pagina-que-no-existe-210/")[0] != 404: fallos.append("una dirección inventada no devuelve error 404")
    est, _, s = abre(f"https://{dom}/robots.txt")
    if est != 200 or re.search(r"^Disallow: */\s*$", s, re.M): fallos.append("robots.txt falta o bloquea a Google")
    if abre(f"https://{dom}/sitemap.xml")[0] != 200: fallos.append("falta sitemap.xml en la web publicada")
    otro = dom[4:] if dom.startswith("www.") else "www." + dom
    est, url, _ = abre(f"https://{otro}/")
    if est != 200 or f"//{dom}/" not in url: avisos.append(f"{otro} no redirige a {dom}")


rutas = local()
if "--web" in sys.argv:
    en_vivo(sys.argv[sys.argv.index("--web") + 1], rutas)
for n, xs in (("FALLO", fallos), ("AVISO", avisos)):
    for x in xs: print(f"{n}: {x}")
print("\nTodo correcto en lo que se puede comprobar." if not fallos else f"\n{len(fallos)} fallos por arreglar.")
sys.exit(bool(fallos))
