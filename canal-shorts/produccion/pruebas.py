"""Tiempos de mentira (2,7 palabras/s) para revisar los dibujos antes de tener la voz: python pruebas.py <carpeta>"""
import json,sys
from pathlib import Path
d=Path(sys.argv[1]); es=json.loads((d/"escenas.json").read_text())["escenas"]; t=0; E=[];W=[]
for n,e in enumerate(es):
    ini=t; t+=.12
    for w in e["voz"].split():
        W.append(dict(w=w,a=round(t,3),b=round(t+.33,3),e=n)); t+=.37+(.25 if w[-1] in ".»" else 0)
    t+=.1; E.append(dict(id=e["id"],n=n,ini=round(ini,3),dur=round(t-ini,3)))
sys.path.insert(0,str(Path(__file__).parent)); from montar import grupos
(d/"prueba.json").write_text(json.dumps(dict(carpeta=d.name,dur=t,escenas=E,palabras=W,grupos=grupos(W)),ensure_ascii=False))
