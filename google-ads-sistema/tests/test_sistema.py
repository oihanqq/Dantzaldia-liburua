"""Pruebas sin conexión: python -m unittest discover tests"""
import copy
import json
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
import ads
import rentabilidad

EJ = json.loads((RAIZ / "campanas/ejemplo.json").read_text(encoding="utf-8"))
EJ["grupos"][0]["anuncios"][0]["url"] = "https://example.com/banos"
EJ["enlaces"][0]["url"] = "https://example.com/banos#f"
EJ["telefono"] = "944000000"


class Pruebas(unittest.TestCase):
    def test_ejemplo_valido(self):
        self.assertEqual(ads.revisar(EJ), [])

    def test_detecta_errores(self):
        c = copy.deepcopy(EJ)
        c["presupuesto_dia"] = 5000
        c["telefono"] = "+34 944"
        c["enlaces"][0]["texto"] = "x" * 26
        c["grupos"][0]["palabras"][0]["tipo"] = "BROAD"
        c["grupos"][0]["anuncios"][0]["titulos"][1] = "x" * 31
        c["grupos"][0]["anuncios"] *= 4
        e = "\n".join(ads.revisar(c))
        for t in ("presupuesto_dia", "telefono", "Enlace", "BROAD", ">30", "de 1 a 3"):
            self.assertIn(t, e)

    def test_operaciones_en_pausa_y_seguras(self):
        from google.ads.googleads.client import GoogleAdsClient
        from google.oauth2.credentials import Credentials
        cli = GoogleAdsClient(Credentials("x"), version=ads.VERSION, use_proto_plus=True)
        for puja in ("clics", "conversiones"):
            ops = ads.operaciones(cli, "123", {**EJ, "puja": puja})
            camps = [o.campaign_operation.create for o in ops if "campaign_operation" in o]
            self.assertEqual(len(camps), 1)
            c = camps[0]
            self.assertEqual(c.status.name, "PAUSED")
            self.assertFalse(c.network_settings.target_content_network)
            self.assertEqual(c.geo_target_type_setting.positive_geo_target_type.name, "PRESENCE")
            self.assertIn("target_spend" if puja == "clics" else "maximize_conversions", c)
            b = [o.campaign_budget_operation.create for o in ops if "campaign_budget_operation" in o][0]
            self.assertEqual(b.amount_micros, 25_000_000)
            neg = [o for o in ops if "campaign_criterion_operation" in o
                   and o.campaign_criterion_operation.create.negative]
            self.assertEqual(len(neg), len(EJ["negativas"]))
            tipos = [o.campaign_asset_operation.create.field_type.name for o in ops if "campaign_asset_operation" in o]
            self.assertEqual(sorted(tipos), ["CALL", "CALLOUT", "CALLOUT", "CALLOUT", "SITELINK"])
        pet = ads.peticion_ideas(cli, "123", ["reforma baño"], "999")
        self.assertEqual(list(pet.keyword_seed.keywords), ["reforma baño"])
        self.assertEqual(list(pet.geo_target_constants), ["geoTargetConstants/999"])

    def test_rentabilidad(self):
        r = rentabilidad.calcular(3, 5, 10, 8000, 20, 900, 400)
        self.assertAlmostEqual(r["contactos"], 15)
        self.assertAlmostEqual(r["beneficio"], 1.5 * 1600 - 927 - 400)


if __name__ == "__main__":
    unittest.main()
