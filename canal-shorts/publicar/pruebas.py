"""Prueba el flujo entero contra un YouTube simulado, con cortes de conexión. No toca ningún canal. Uso: python3 pruebas.py"""
import json,re,sys,tempfile,threading,time
from datetime import datetime,timedelta
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import yt
E=dict(datos=b"",cortes=0,video=None,subs=[],mini=None,listas=[],puestos=[],coment=[],altas=0,canal="UCbueno",proceso=0,otros=[],muere=False)
class S(BaseHTTPRequestHandler):
    protocol_version="HTTP/1.1"
    def log_message(s,*a): pass
    def da(s,o=None,c=200,**h):
        b=json.dumps(o).encode() if o is not None else b""; s.send_response(c); [s.send_header(k.replace("_","-"),v) for k,v in h.items()]; s.send_header("Content-Length",str(len(b))); s.end_headers(); s.wfile.write(b)
    def cuerpo(s): return s.rfile.read(int(s.headers.get("Content-Length",0)))
    def do_GET(s):
        r=s.path.split("?")[0].rsplit("/",1)[-1]; v=E["video"]
        if r=="channels": s.da(dict(items=[dict(id=E["canal"],snippet=dict(title="Prueba"),statistics=dict(videoCount="1"),contentDetails=dict(relatedPlaylists=dict(uploads="UU")))]))
        elif r=="playlistItems": s.da(dict(items=[] if "part=id" in s.path else [dict(contentDetails=dict(videoId="viejo"))]))
        elif r=="playlists": s.da(dict(items=E["listas"]))
        elif r=="captions": s.da(dict(items=E["subs"]))
        elif r=="videos":
            if "id=viejo" in s.path: return s.da(dict(items=E["otros"]))
            E["proceso"]+=1; s.da(dict(items=[{**v,"status":{**{k:x for k,x in v["status"].items() if k!="containsSyntheticMedia"},"uploadStatus":"uploaded"},"processingDetails":dict(processingStatus="succeeded" if E["proceso"]>1 else "processing")}]))
        else: s.da({},404)
    def do_POST(s):
        b=s.cuerpo(); r=s.path.split("?")[0]
        if r.endswith("/upload/youtube/v3/videos"): E["altas"]+=1; E["meta"]=json.loads(b); E["datos"]=b""; s.da(c=200,Location=f"http://127.0.0.1:{s.server.server_port}/sesion")
        elif r.endswith("captions"): m=json.loads(re.search(rb"\{.*?\}\}",b)[0]); m["snippet"].update(trackKind="standard",status="serving"); E["subs"].append(m); E["srt"]=b; s.da(m)
        elif r.endswith("thumbnails/set"): E["mini"]=b; s.da({})
        elif r.endswith("playlists"): m=dict(json.loads(b),id="PL1"); E["listas"].append(m); s.da(m)
        elif r.endswith("playlistItems"): E["puestos"].append(json.loads(b)); s.da({})
        elif r.endswith("commentThreads"): E["coment"].append(json.loads(b)); s.da(dict(id="c1"))
    def do_PUT(s):
        b=s.cuerpo(); r=s.headers.get("Content-Range","")
        if s.path!="/sesion": m=json.loads(b); E["video"]["status"].update(m["status"]); return s.da(m)
        tot=int(r.split("/")[1])
        if not r.startswith("bytes */"):
            a=int(re.search(r"bytes (\d+)",r)[1]); assert a==len(E["datos"]),"trozo mal colocado"
            if E["muere"]: return s.da(dict(error=dict(message="x",errors=[dict(reason="forbidden")])),403)
            if a and E["cortes"]<2:   # guarda medio trozo y corta la línea
                E["cortes"]+=1; E["datos"]+=b[:262144]; s.connection.close(); return
            E["datos"]+=b
        if len(E["datos"])==tot: E["video"]=dict(E["meta"],id="nuevo"); s.da(E["video"])
        else: s.da(c=308,**({"Range":f"bytes=0-{len(E['datos'])-1}"} if E["datos"] else {}))
def falla(g,txt):
    try: g()
    except yt.Fallo as e: assert txt in str(e),str(e); return
    raise SystemExit("Tenía que negarse: "+txt)
w=ThreadingHTTPServer(("127.0.0.1",0),S); threading.Thread(target=w.serve_forever,daemon=True).start()
yt.API=f"http://127.0.0.1:{w.server_port}"; yt.token=lambda:"x"; dorm=time.sleep; yt.time=type("T",(),dict(time=time.time,sleep=staticmethod(lambda s:dorm(.02))))
C=yt.canal(); C["id"]="UCbueno"; yt.canal=lambda:C
with tempfile.TemporaryDirectory() as t:
    t=Path(t); yt.PRIVADO=t/"priv"; d=t/"v"; d.mkdir(); dat=bytes(range(256))*4096*20; (d/"v.mp4").write_bytes(dat); (d/"m.jpg").write_bytes(b"jpg"*9); (d/"s.srt").write_text("1\n00:00:00,000 --> 00:00:01,000\nSeñal ñ\n","utf8")
    fi=dict(video="v.mp4",miniatura="m.jpg",subtitulos=[dict(archivo="s.srt",idioma="es-ES")],titulo="Título ñ €",descripcion="Hola\n#a",etiquetas=["uno","dos tres"],listas=["Cuentos"],primer_comentario="¿Y tú?"); (d/"subida.json").write_text(json.dumps(fi),"utf8")
    man=(datetime.now(yt.zona())+timedelta(days=2)).strftime("%Y-%m-%dT18:00")
    E["canal"]="UCmalo"; falla(lambda:yt.subir(d,man),"Canal equivocado"); E["canal"]="UCbueno"
    falla(lambda:yt.subir(d,"2020-01-01T10:00"),"15 minutos")
    E["otros"]=[dict(id="viejo",snippet=dict(title="título Ñ €"))]; falla(lambda:yt.subir(d,man),"con ese título"); E["otros"]=[]
    assert E["altas"]==0
    E["muere"]=True; falla(lambda:yt.subir(d,man),"403"); E["muere"]=False   # el programa se cae a mitad…
    assert yt.subir(d,man) and E["altas"]==1 and E["cortes"]==2              # …y al repetir sigue la misma subida
    assert E["datos"]==dat; m=E["meta"]; e=m["status"]
    assert e["privacyStatus"]=="private" and e["publishAt"]==yt.fecha(man) and e["containsSyntheticMedia"] is True and e["selfDeclaredMadeForKids"] is False and m["paidProductPlacementDetails"]=={"hasPaidProductPlacement":False} and m["snippet"]["defaultAudioLanguage"]=="es-ES" and m["snippet"]["title"]=="Título ñ €"
    assert E["mini"]==b"jpg"*9 and "Señal ñ".encode() in E["srt"] and len(E["subs"])==len(E["puestos"])==1
    falla(lambda:yt.subir(d,man),"Ya se subió"); assert yt.completar(d) and len(E["subs"])==1
    falla(lambda:yt.comentario(d),"Aún no es público"); E["video"]["status"]["privacyStatus"]="public"; yt.comentario(d); falla(lambda:yt.comentario(d),"ya está puesto"); assert len(E["coment"])==1
    assert yt.fecha("2027-07-01T18:00")=="2027-07-01T16:00:00Z" and yt.fecha("2027-01-15T18:00")=="2027-01-15T17:00:00Z"
print("\nTODO BIEN")
