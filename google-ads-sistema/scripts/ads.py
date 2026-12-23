#!/usr/bin/env python3
"""Conecta con Google Ads: consulta, valida y crea campañas SIEMPRE en pausa.

  python scripts/ads.py conectar client_secret.json
  python scripts/ads.py cuentas
  python scripts/ads.py informe  --cuenta 1234567890 --dias 30
  python scripts/ads.py terminos --cuenta 1234567890 --dias 30
  python scripts/ads.py ajustes  --cuenta 1234567890
  python scripts/ads.py zonas Bilbao --cuenta 1234567890
  python scripts/ads.py ideas "reforma baño,reformar baño" --zona ID --cuenta 1234567890  (acceso Basic)
  python scripts/ads.py crear campanas/ejemplo.json --cuenta 1234567890             (solo valida)
  python scripts/ads.py crear campanas/ejemplo.json --cuenta 1234567890 --ejecutar  (crea EN PAUSA)
  python scripts/ads.py negativas lista.txt --campana ID --cuenta 1234567890 [--ejecutar]
  python scripts/ads.py revisar campanas/ejemplo.json   (sin conexión)

No existe ningún comando para activar anuncios ni subir presupuesto: eso lo hace
una persona en la web de Google Ads.
"""
import argparse
import csv
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CONFIG = RAIZ / "google-ads.yaml"
VERSION = "v26"
PRESUPUESTO_MAX_DIA = 100  # € al día. Freno de seguridad: cámbialo a mano si lo necesitas.


def micros(euros):
    """Google trabaja en millonésimas y exige múltiplos de un céntimo."""
    return round(float(euros) * 100) * 10_000


# ---------- Revisión local ----------

def revisar(c):
    """Devuelve la lista de errores de un archivo de campaña."""
    err = []
    for campo in ("nombre", "presupuesto_dia", "ubicacion", "idioma", "grupos"):
        if not c.get(campo):
            err.append(f"Falta '{campo}'")
    if err:
        return err
    if not 0 < c["presupuesto_dia"] <= PRESUPUESTO_MAX_DIA:
        err.append(f"presupuesto_dia debe estar entre 0 y {PRESUPUESTO_MAX_DIA} €")
    puja = c.get("puja", "clics")
    if puja not in ("clics", "conversiones"):
        err.append("puja debe ser 'clics' o 'conversiones'")
    if puja == "clics" and not c.get("cpc_max"):
        err.append("Con puja 'clics' hay que poner cpc_max (tope por clic)")
    for campo in ("lat", "lon", "radio_km"):
        if campo not in c["ubicacion"]:
            err.append(f"ubicacion: falta '{campo}'")
    if not c.get("negativas"):
        err.append("Faltan palabras negativas")

    vistas = set()
    for g in c["grupos"]:
        n = g.get("nombre", "?")
        if not g.get("palabras"):
            err.append(f"[{n}] sin palabras clave")
        for p in g.get("palabras", []):
            clave = (p["texto"].lower(), p["tipo"])
            if clave in vistas:
                err.append(f"[{n}] palabra repetida: {p['texto']}")
            vistas.add(clave)
            if p["tipo"] not in ("PHRASE", "EXACT"):
                err.append(f"[{n}] '{p['texto']}': solo PHRASE o EXACT, no {p['tipo']}")
        if not 1 <= len(g.get("anuncios", [])) <= 3:
            err.append(f"[{n}] debe tener de 1 a 3 anuncios (máximo de Google por grupo)")
        for a in g.get("anuncios", []):
            if not a.get("url", "").startswith("https://"):
                err.append(f"[{n}] la url debe empezar por https://")
            if "TU-DOMINIO" in a.get("url", ""):
                err.append(f"[{n}] cambia TU-DOMINIO por la landing real")
            tit, desc = a.get("titulos", []), a.get("descripciones", [])
            if not 3 <= len(tit) <= 15:
                err.append(f"[{n}] de 3 a 15 títulos (hay {len(tit)})")
            if not 2 <= len(desc) <= 4:
                err.append(f"[{n}] de 2 a 4 descripciones (hay {len(desc)})")
            if len(set(tit)) != len(tit) or len(set(desc)) != len(desc):
                err.append(f"[{n}] hay textos repetidos")
            err += [f"[{n}] título de {len(t)} (>30): {t}" for t in tit if len(t) > 30]
            err += [f"[{n}] descripción de {len(d)} (>90): {d}" for d in desc if len(d) > 90]
            if a.get("fijar_titulo_1") and a["fijar_titulo_1"] not in tit:
                err.append(f"[{n}] fijar_titulo_1 no está en la lista de títulos")
    err += [f"Texto destacado de {len(t)} (>25): {t}" for t in c.get("destacados", []) if len(t) > 25]
    for e in c.get("enlaces", []):
        if not e.get("url", "").startswith("https://") or "TU-DOMINIO" in e["url"]:
            err.append(f"Enlace '{e.get('texto')}': pon una url real con https://")
        if not 1 <= len(e.get("texto", "")) <= 25:
            err.append(f"Enlace '{e.get('texto')}': el texto debe tener de 1 a 25 caracteres")
        if len(e.get("lineas", [])) != 2 or any(not 1 <= len(x) <= 35 for x in e["lineas"]):
            err.append(f"Enlace '{e.get('texto')}': pon 2 líneas de hasta 35 caracteres")
    if c.get("telefono") and not re.fullmatch(r"\d{9}", c["telefono"]):
        err.append("telefono: 9 cifras seguidas, sin prefijo")
    return err


# ---------- Construcción de operaciones ----------

def operaciones(cli, cid, c):
    """Construye toda la campaña como una única operación atómica: o entra todo o nada."""
    ops, sig = [], iter(range(-1, -100000, -1))
    E = cli.enums

    def nueva(tipo):
        op = cli.get_type("MutateOperation")
        ops.append(op)
        return getattr(op, tipo).create

    pres = nueva("campaign_budget_operation")
    pres.resource_name = f"customers/{cid}/campaignBudgets/{next(sig)}"
    pres.name = f"{c['nombre']} | presupuesto {dt.datetime.now():%Y%m%d%H%M%S}"
    pres.amount_micros = micros(c["presupuesto_dia"])
    pres.explicitly_shared = False

    camp = nueva("campaign_operation")
    camp.resource_name = f"customers/{cid}/campaigns/{next(sig)}"
    camp.name = c["nombre"]
    camp.campaign_budget = pres.resource_name
    camp.status = E.CampaignStatusEnum.PAUSED
    camp.advertising_channel_type = E.AdvertisingChannelTypeEnum.SEARCH
    camp.contains_eu_political_advertising = (
        E.EuPoliticalAdvertisingStatusEnum.DOES_NOT_CONTAIN_EU_POLITICAL_ADVERTISING)
    camp.network_settings.target_google_search = True
    camp.network_settings.target_search_network = False
    camp.network_settings.target_content_network = False
    camp.geo_target_type_setting.positive_geo_target_type = E.PositiveGeoTargetTypeEnum.PRESENCE
    if c.get("puja", "clics") == "clics":
        camp.target_spend.cpc_bid_ceiling_micros = micros(c["cpc_max"])
    else:
        # Asignar el mensaje vacío activa "maximizar conversiones" sin objetivo de coste
        cli.copy_from(camp.maximize_conversions, cli.get_type("MaximizeConversions"))

    crit = nueva("campaign_criterion_operation")
    crit.campaign = camp.resource_name
    u = c["ubicacion"]
    crit.proximity.geo_point.latitude_in_micro_degrees = round(u["lat"] * 1e6)
    crit.proximity.geo_point.longitude_in_micro_degrees = round(u["lon"] * 1e6)
    crit.proximity.radius = u["radio_km"]
    crit.proximity.radius_units = E.ProximityRadiusUnitsEnum.KILOMETERS

    for idioma in c["idioma"]:
        crit = nueva("campaign_criterion_operation")
        crit.campaign = camp.resource_name
        crit.language.language_constant = f"languageConstants/{idioma}"

    for texto in dict.fromkeys(c["negativas"]):
        negativa(cli, nueva("campaign_criterion_operation"), camp.resource_name, texto)

    def recurso(tipo):
        a = nueva("asset_operation")
        a.resource_name = f"customers/{cid}/assets/{next(sig)}"
        enlace = nueva("campaign_asset_operation")
        enlace.campaign, enlace.asset = camp.resource_name, a.resource_name
        enlace.field_type = E.AssetFieldTypeEnum[tipo]
        return a

    for texto in c.get("destacados", []):
        recurso("CALLOUT").callout_asset.callout_text = texto
    for e in c.get("enlaces", []):
        a = recurso("SITELINK")
        a.final_urls.append(e["url"])
        a.sitelink_asset.link_text = e["texto"]
        a.sitelink_asset.description1, a.sitelink_asset.description2 = e["lineas"]
    if c.get("telefono"):
        a = recurso("CALL")
        a.call_asset.country_code, a.call_asset.phone_number = "ES", c["telefono"]

    for g in c["grupos"]:
        gr = nueva("ad_group_operation")
        gr.resource_name = f"customers/{cid}/adGroups/{next(sig)}"
        gr.name, gr.campaign = g["nombre"], camp.resource_name
        gr.status = E.AdGroupStatusEnum.ENABLED
        gr.type_ = E.AdGroupTypeEnum.SEARCH_STANDARD
        for p in g["palabras"]:
            k = nueva("ad_group_criterion_operation")
            k.ad_group = gr.resource_name
            k.status = E.AdGroupCriterionStatusEnum.ENABLED
            k.keyword.text = p["texto"]
            k.keyword.match_type = E.KeywordMatchTypeEnum[p["tipo"]]
        for a in g["anuncios"]:
            an = nueva("ad_group_ad_operation")
            an.ad_group = gr.resource_name
            an.status = E.AdGroupAdStatusEnum.ENABLED  # no sale: la campaña está en pausa
            an.ad.final_urls.append(a["url"])
            for t in a["titulos"]:
                x = cli.get_type("AdTextAsset")
                x.text = t
                if t == a.get("fijar_titulo_1"):
                    x.pinned_field = E.ServedAssetFieldTypeEnum.HEADLINE_1
                an.ad.responsive_search_ad.headlines.append(x)
            for d in a["descripciones"]:
                x = cli.get_type("AdTextAsset")
                x.text = d
                an.ad.responsive_search_ad.descriptions.append(x)
    return ops


def negativa(cli, crit, campana, texto):
    crit.campaign = campana
    crit.negative = True
    crit.keyword.text = texto
    crit.keyword.match_type = cli.enums.KeywordMatchTypeEnum.PHRASE


# ---------- Conexión ----------

def conectar(ruta):
    from google_auth_oauthlib.flow import InstalledAppFlow
    datos = json.loads(Path(ruta).read_text())
    if "installed" not in datos:
        sys.exit("El cliente OAuth debe ser de tipo 'Aplicación de escritorio'.")
    flujo = InstalledAppFlow.from_client_secrets_file(
        ruta, scopes=["https://www.googleapis.com/auth/adwords"])
    cred = flujo.run_local_server(port=0, access_type="offline", prompt="consent")
    if not cred.refresh_token:
        sys.exit("Google no ha devuelto el permiso permanente. Repite el proceso.")
    valores = {"client_id": cred.client_id, "client_secret": cred.client_secret,
               "refresh_token": cred.refresh_token, "use_proto_plus": True}
    fd = os.open(CONFIG, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.writelines(f"{k}: {json.dumps(v)}\n" for k, v in valores.items())
    print(f"Conectado. Permiso guardado en {CONFIG.name}. No lo compartas nunca.")


def cliente():
    from google.ads.googleads.client import GoogleAdsClient
    if not CONFIG.exists():
        sys.exit("Aún no hay conexión. Ejecuta primero: python scripts/ads.py conectar client_secret.json")
    return GoogleAdsClient.load_from_storage(str(CONFIG), version=VERSION)


def consultar(cli, cid, gaql):
    for bloque in cli.get_service("GoogleAdsService").search_stream(customer_id=cid, query=gaql):
        yield from bloque.results


def enviar(cli, cid, ops, ejecutar):
    pet = cli.get_type("MutateGoogleAdsRequest")
    pet.customer_id = cid
    pet.mutate_operations.extend(ops)
    pet.validate_only = not ejecutar
    cli.get_service("GoogleAdsService").mutate(request=pet)


def peticion_ideas(cli, cid, semillas, zona, idioma="1003"):
    pet = cli.get_type("GenerateKeywordIdeasRequest")
    pet.customer_id = cid
    pet.language = f"languageConstants/{idioma}"
    pet.geo_target_constants.append(f"geoTargetConstants/{int(zona)}")
    pet.keyword_plan_network = cli.enums.KeywordPlanNetworkEnum.GOOGLE_SEARCH
    pet.keyword_seed.keywords.extend(semillas)
    return pet


def periodo(dias):
    ayer = dt.date.today() - dt.timedelta(days=1)
    return f"segments.date BETWEEN '{ayer - dt.timedelta(days=dias - 1)}' AND '{ayer}'"


def tabla(cabecera, filas):
    w = csv.writer(sys.stdout, delimiter=";")
    w.writerow(cabecera)
    w.writerows(filas)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="orden", required=True)
    s.add_parser("conectar").add_argument("archivo")
    s.add_parser("cuentas")
    s.add_parser("revisar").add_argument("archivo")
    for n in ("informe", "terminos", "ajustes", "crear", "negativas", "zonas", "ideas"):
        q = s.add_parser(n)
        q.add_argument("--cuenta", required=True)
        q.add_argument("--gestor", help="ID de tu cuenta de administrador, si accedes a través de ella")
        if n in ("informe", "terminos"):
            q.add_argument("--dias", type=int, default=30)
        if n in ("crear", "negativas"):
            q.add_argument("archivo")
            q.add_argument("--ejecutar", action="store_true")
        if n == "negativas":
            q.add_argument("--campana", required=True)
        if n == "zonas":
            q.add_argument("nombre")
        if n == "ideas":
            q.add_argument("semillas", help="de 1 a 20 búsquedas separadas por comas")
            q.add_argument("--zona", required=True, help="ID que devuelve el comando zonas")
    a = p.parse_args()

    if a.orden == "conectar":
        return conectar(a.archivo)
    if a.orden in ("revisar", "crear"):
        c = json.loads(Path(a.archivo).read_text(encoding="utf-8"))
        errores = revisar(c)
        if errores:
            sys.exit("NO VÁLIDA:\n- " + "\n- ".join(errores))
        print("Revisión local correcta.")
        if a.orden == "revisar":
            return

    cli = cliente()
    if a.orden == "cuentas":
        for r in cli.get_service("CustomerService").list_accessible_customers().resource_names:
            print(r.split("/")[1])
        return

    cid = re.sub(r"\D", "", a.cuenta)
    if a.gestor:
        cli.login_customer_id = re.sub(r"\D", "", a.gestor)

    if a.orden == "crear":
        enviar(cli, cid, operaciones(cli, cid, c), a.ejecutar)
        print("Creada EN PAUSA. Revísala y actívala tú en la web." if a.ejecutar
              else "Google la acepta. No se ha creado nada. Añade --ejecutar para crearla en pausa.")
    elif a.orden == "negativas":
        lineas = Path(a.archivo).read_text(encoding="utf-8").splitlines()
        palabras = dict.fromkeys(x.strip() for x in lineas if x.strip() and not x.startswith("#"))
        ops = []
        for t in palabras:
            op = cli.get_type("MutateOperation")
            negativa(cli, op.campaign_criterion_operation.create,
                     f"customers/{cid}/campaigns/{int(a.campana)}", t)
            ops.append(op)
        enviar(cli, cid, ops, a.ejecutar)
        print(f"{len(ops)} negativas {'añadidas' if a.ejecutar else 'validadas; no se ha cambiado nada'}.")
    elif a.orden == "zonas":
        pet = cli.get_type("SuggestGeoTargetConstantsRequest")
        pet.locale, pet.country_code = "es", "ES"
        pet.location_names.names.append(a.nombre)
        res = cli.get_service("GeoTargetConstantService").suggest_geo_target_constants(request=pet)
        tabla(["id", "zona", "tipo"], ([g.id, g.canonical_name, g.target_type]
              for x in res.geo_target_constant_suggestions for g in [x.geo_target_constant]))
    elif a.orden == "ideas":
        semillas = [x.strip() for x in a.semillas.split(",") if x.strip()]
        if not 1 <= len(semillas) <= 20:
            sys.exit("Pon de 1 a 20 búsquedas separadas por comas.")
        res = cli.get_service("KeywordPlanIdeaService").generate_keyword_ideas(
            request=peticion_ideas(cli, cid, semillas, a.zona))
        tabla(["palabra", "búsquedas_mes", "competencia", "puja_baja", "puja_alta"],
              ([r.text, m.avg_monthly_searches, m.competition.name,
                round(m.low_top_of_page_bid_micros / 1e6, 2), round(m.high_top_of_page_bid_micros / 1e6, 2)]
               for r in res for m in [r.keyword_idea_metrics]))
    elif a.orden == "informe":
        filas = consultar(cli, cid, f"""SELECT campaign.id, campaign.name, campaign.status,
            metrics.cost_micros, metrics.impressions, metrics.clicks, metrics.conversions,
            metrics.conversions_value FROM campaign WHERE {periodo(a.dias)}
            ORDER BY metrics.cost_micros DESC""")
        tabla(["id", "campaña", "estado", "coste", "impresiones", "clics", "conversiones",
               "coste_por_conversion", "valor", "roas"],
              ([r.campaign.id, r.campaign.name, r.campaign.status.name, round(k, 2), m.impressions,
                m.clicks, round(m.conversions, 1),
                round(k / m.conversions, 2) if m.conversions else "", round(m.conversions_value, 2),
                round(m.conversions_value / k, 2) if k else ""]
               for r in filas for m in [r.metrics] for k in [m.cost_micros / 1e6]))
    elif a.orden == "terminos":
        filas = consultar(cli, cid, f"""SELECT search_term_view.search_term, campaign.id, campaign.name,
            ad_group.name, metrics.cost_micros, metrics.clicks, metrics.conversions
            FROM search_term_view WHERE {periodo(a.dias)} AND metrics.clicks > 0
            ORDER BY metrics.cost_micros DESC LIMIT 1000""")
        tabla(["término", "campaña_id", "campaña", "grupo", "coste", "clics", "conversiones"],
              ([r.search_term_view.search_term, r.campaign.id, r.campaign.name, r.ad_group.name,
                round(r.metrics.cost_micros / 1e6, 2), r.metrics.clicks, round(r.metrics.conversions, 1)]
               for r in filas))
    elif a.orden == "ajustes":
        filas = consultar(cli, cid, """SELECT campaign.id, campaign.name, campaign.status,
            campaign.advertising_channel_type, campaign.bidding_strategy_type,
            campaign.geo_target_type_setting.positive_geo_target_type,
            campaign.network_settings.target_search_network,
            campaign.network_settings.target_content_network, campaign_budget.amount_micros
            FROM campaign WHERE campaign.status != 'REMOVED'""")
        tabla(["id", "campaña", "estado", "tipo", "puja", "ubicación", "socios_búsqueda", "display", "€/día"],
              ([k.id, k.name, k.status.name, k.advertising_channel_type.name, k.bidding_strategy_type.name,
                k.geo_target_type_setting.positive_geo_target_type.name,
                k.network_settings.target_search_network, k.network_settings.target_content_network,
                r.campaign_budget.amount_micros / 1e6] for r in filas for k in [r.campaign]))
        print("\nACCIONES DE CONVERSIÓN")
        tabla(["nombre", "tipo", "estado", "principal"],
              ([k.name, k.type_.name, k.status.name, k.primary_for_goal] for r in consultar(cli, cid,
                """SELECT conversion_action.name, conversion_action.type, conversion_action.status,
                   conversion_action.primary_for_goal FROM conversion_action""")
               for k in [r.conversion_action]))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        fallo = getattr(e, "failure", None)
        if fallo is None:
            raise
        sys.exit("Google ha rechazado la petición:\n- " + "\n- ".join(x.message for x in fallo.errors))
