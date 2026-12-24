"""Pone nombre, descripción, palabras clave, país, idioma y cabecera al canal fijado en canal.json. Lee ../marca/. Uso: python3 canal_marca.py"""
import json
from pathlib import Path
import yt
M=Path(__file__).parent.parent/"marca"
m=json.loads((M/"canal.json").read_text()); c=yt.canal_seguro()
url=yt.pide("POST",f"{yt.API}/upload/youtube/v3/channelBanners/insert?uploadType=media",(M/"cabecera.jpg").read_bytes(),{"Content-Type":"image/jpeg"})["url"]
def lee(): return yt.yt("GET","channels",part="brandingSettings,snippet",id=c["id"])["items"][0]
b=lee()["brandingSettings"]; b["channel"].update(title=m["nombre"],description=m["descripcion"],keywords=m["claves"],country=m["pais"],defaultLanguage=m["idioma"]); b["image"]=dict(bannerExternalUrl=url)
def pon(b):
    try: yt.yt("PUT","channels",dict(id=c["id"],brandingSettings=b),part="brandingSettings"); return True
    except yt.Fallo as e: print("✗",e); return False
if not pon(b): b["channel"].pop("title"); b["channel"].pop("defaultLanguage"); pon(b)
x=lee(); print(json.dumps(dict(titulo=x["snippet"]["title"],**x["brandingSettings"]),ensure_ascii=False,indent=1))
