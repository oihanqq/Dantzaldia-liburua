"""Sube, programa y analiza vídeos con la API oficial de YouTube. Gratis y sin instalar nada (solo Python 3.9+).

  yt.py conexion                          a qué canal dan acceso las claves
  yt.py canal ID                          fija el canal permitido (seguro contra subidas al canal equivocado)
  yt.py hueco [CARPETA]                   próxima fecha libre
  yt.py ficha CARPETA                     revisa subida.json sin subir nada
  yt.py subir CARPETA AAAA-MM-DDTHH:MM    sube y programa (hora de España). También: ahora | privado
  yt.py completar CARPETA                 repite miniatura, subtítulos y listas sin volver a subir el vídeo
  yt.py comprobar CARPETA                 mira qué ha guardado YouTube
  yt.py comentario CARPETA                publica el primer comentario (el vídeo debe ser público)
  yt.py informe [CARPETA|ID ...]          visualizaciones, clics, duración media y retención
"""
import csv,io,json,mimetypes,os,re,sys,time,urllib.error,urllib.parse,urllib.request
from datetime import datetime,timedelta,timezone
from pathlib import Path
from zoneinfo import ZoneInfo

AQUI=Path(__file__).resolve().parent; PRIVADO=Path.home()/".config/yt"
API=os.environ.get("YT_API","https://www.googleapis.com"); ANA="https://youtubeanalytics.googleapis.com/v2/reports"; REP="https://youtubereporting.googleapis.com/v1"
NOMBRES=("YT_CLIENT_ID","YT_CLIENT_SECRET","YT_REFRESH_TOKEN"); TROZO=8*1024*1024
class Fallo(Exception): pass

# ---------- configuración y claves ----------
def canal(): return json.loads((AQUI/"canal.json").read_text("utf8"))
def zona(): return ZoneInfo(canal()["zona"])

def claves():
    """Juegos de claves posibles, del más de fiar al menos. Nunca se guardan en el repositorio."""
    def lee(t): return {k:v.strip().strip("\"'") for k,v in re.findall(r"(?m)^\s*(?:export\s+)?(YT_[A-Z_]+)\s*=\s*(.+?)\s*$",t)}
    c=[lee((PRIVADO/".env").read_text())] if (PRIVADO/".env").exists() else []
    c.append({k:os.environ.get(k,"") for k in NOMBRES})
    sub=Path.home()/".claude/uploads"
    if sub.exists():
        for f in sorted((f for f in sub.rglob("*env*") if f.is_file() and f.stat().st_size<5000),key=lambda f:-f.stat().st_mtime): c.append(lee(f.read_text(errors="ignore")))
    return [x for x in c if all(x.get(k) for k in NOMBRES)]

_t={}
def token():
    if _t.get("fin",0)>time.time(): return _t["v"]
    c=claves(); porque="no hay claves"
    for k in ([_t["k"]] if "k" in _t else c):
        d=urllib.parse.urlencode(dict(client_id=k[NOMBRES[0]],client_secret=k[NOMBRES[1]],refresh_token=k[NOMBRES[2]],grant_type="refresh_token")).encode()
        try: r=json.load(urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token",data=d),timeout=30))
        except urllib.error.HTTPError as e: porque=json.loads(e.read() or b"{}").get("error","error"); continue
        _t.update(v=r["access_token"],fin=time.time()+r["expires_in"]-120,k=k); return _t["v"]
    raise Fallo(f"Google no acepta las claves ({porque}). Pasos en canal-shorts/publicar/LEEME.md")

def pide(metodo,url,datos=None,cab=None,crudo=False,intentos=5,tope=120):
    cuerpo=json.dumps(datos).encode() if isinstance(datos,(dict,list)) else datos
    for n in range(intentos):
        h={"Authorization":"Bearer "+token(),**({"Content-Type":"application/json; charset=UTF-8"} if isinstance(datos,(dict,list)) else {}),**(cab or {})}
        try:
            with urllib.request.urlopen(urllib.request.Request(url,data=cuerpo,headers=h,method=metodo),timeout=tope) as r:
                b=r.read(); return (r.status,r.headers,b) if crudo else (json.loads(b) if b else {})
        except urllib.error.HTTPError as e:
            b=e.read()
            if crudo and e.code==308: return 308,e.headers,b
            try: er=json.loads(b)["error"]; msg=er.get("message",""); raz=(er.get("errors") or [{}])[0].get("reason","")
            except Exception: msg,raz=b.decode(errors="ignore")[:200],""
            # solo se repite lo que es seguro repetir: crear cosas (POST) no, salvo que Google diga que ni lo miró
            if (e.code in(500,502,503,504) and metodo!="POST" or e.code==429 or raz=="rateLimitExceeded") and n<intentos-1: time.sleep(2**n); continue
            f=Fallo(f"YouTube responde {e.code} {raz}: {re.sub('<[^>]+>','',msg)}"); f.codigo=e.code; f.razon=raz; raise f
        except (urllib.error.URLError,TimeoutError,ConnectionError) as e:
            if metodo=="POST" or n==intentos-1: raise Fallo(f"Sin conexión con YouTube: {e}")
            time.sleep(2**n)
def yt(metodo,ruta,datos=None,**q): return pide(metodo,f"{API}/youtube/v3/{ruta}?"+urllib.parse.urlencode(q),datos)
def todo(ruta,**q):
    pag=None
    while True:
        r=yt("GET",ruta,maxResults=50,**q,**({"pageToken":pag} if pag else {})); yield from r.get("items",[]); pag=r.get("nextPageToken")
        if not pag: return

def mi_canal():
    i=yt("GET","channels",part="snippet,statistics,contentDetails",mine="true").get("items")
    if not i: raise Fallo("La cuenta de estas claves no tiene ningún canal")
    return i[0]
def canal_seguro():
    c=mi_canal(); quiero=canal()["id"]
    if quiero and c["id"]!=quiero:   # puede haber claves de varios canales: busca las buenas
        for k in claves():
            if k==_t.get("k"): continue
            viejo=dict(_t); _t.clear(); _t["k"]=k
            try:
                x=mi_canal()
                if x["id"]==quiero: return x
            except Fallo: pass
            _t.clear(); _t.update(viejo)
    if not quiero: raise Fallo(f"Falta confirmar el canal. Las claves abren «{c['snippet']['title'].strip()}» ({c['id']}). Si es el bueno: yt.py canal {c['id']}")
    if c["id"]!=quiero: raise Fallo(f"Canal equivocado: las claves abren «{c['snippet']['title'].strip()}» y este proyecto publica en «{canal()['nombre']}» ({quiero}). No se ha tocado nada")
    return c
def ultimos(c): return videos([i["contentDetails"]["videoId"] for i in yt("GET","playlistItems",part="contentDetails",playlistId=c["contentDetails"]["relatedPlaylists"]["uploads"],maxResults=50).get("items",[])])
def videos(ids,partes="snippet,status,statistics,contentDetails"):
    r=[]
    for i in range(0,len(ids),50): r+=yt("GET","videos",part=partes,id=",".join(ids[i:i+50])).get("items",[])
    return r

# ---------- la ficha ----------
def srt(carpeta):
    """Crea subtítulos a partir de tiempos.json, por si no hay un .srt propio."""
    G=json.loads((carpeta/"tiempos.json").read_text("utf8")); L=[]; g=[]
    for i,p in enumerate(G["palabras"]):
        g.append(p); s=G["palabras"][i+1] if i+1<len(G["palabras"]) else None; n=len(" ".join(x["w"] for x in g))
        if not s or n+1+len(s["w"])>40 or p["w"][-1] in ".?!…" or p["w"][-1]=="," and n>14: L.append(g); g=[]
    h=lambda t:"%02d:%02d:%02d,%03d"%(t//3600,t//60%60,int(t)%60,round(t%1*1000)%1000)
    r=[]
    for i,g in enumerate(L):
        fin=min(g[-1]["b"]+.4,L[i+1][0]["a"]-.02 if i+1<len(L) else G["dur"]); r.append(f"{i+1}\n{h(g[0]['a'])} --> {h(max(fin,g[0]['a']+.3))}\n{' '.join(p['w'] for p in g)}\n")
    f=carpeta/"subtitulos.srt"; f.write_text("\n".join(r),"utf8"); return f

def ficha(carpeta):
    """Lee subida.json, rellena lo fijo del canal y devuelve (ficha, problemas)."""
    d=Path(carpeta).resolve()
    if not (d/"subida.json").exists(): raise Fallo(f"No existe {d/'subida.json'}")
    f={**canal()["por_defecto"],**json.loads((d/"subida.json").read_text("utf8"))}; mal=[]; f["carpeta"]=d
    ruta=lambda x:(d/x).resolve()
    if not f.get("subtitulos") and (d/"tiempos.json").exists(): f["subtitulos"]=[{"archivo":srt(d).name,"idioma":f["idioma"]}]
    t=f.get("titulo","").strip(); de=f.get("descripcion",""); et=f.get("etiquetas",[])
    if not t: mal.append("falta el título")
    if len(t)>100: mal.append(f"título de {len(t)} caracteres (máximo 100)")
    if len(de.encode())>5000: mal.append("descripción demasiado larga (máximo 5.000 bytes)")
    if re.search("[<>]",t+de): mal.append("el título y la descripción no admiten < ni >")
    n=sum(len(x)+(2 if " " in x else 0) for x in et)+max(0,len(et)-1)
    if n>500: mal.append(f"las etiquetas suman {n} caracteres (máximo 500)")
    if any(re.search("[<>,]",x) for x in et): mal.append("una etiqueta lleva < > o coma")
    if len(re.findall(r"#\w",t+de))>15: mal.append("más de 15 hashtags: YouTube podría ignorarlos todos")
    if not f.get("video") or not ruta(f["video"]).is_file(): mal.append("no encuentro el vídeo")
    else: f["video"]=ruta(f["video"])
    if f.get("miniatura"):
        f["miniatura"]=ruta(f["miniatura"])
        if not f["miniatura"].is_file(): mal.append("no encuentro la miniatura")
        elif f["miniatura"].stat().st_size>50e6 or f["miniatura"].suffix.lower() not in(".jpg",".jpeg",".png"): mal.append("la miniatura debe ser JPG o PNG de menos de 50 MB")
    for s in f.get("subtitulos",[]):
        s["ruta"]=ruta(s["archivo"])
        if not s["ruta"].is_file(): mal.append(f"no encuentro {s['archivo']}")
        elif "-->" not in s["ruta"].read_text("utf8","ignore"): mal.append(f"{s['archivo']} no parece un archivo de subtítulos")
    for k in("contenido_ia","promocion_pagada","para_ninos"):
        if not isinstance(f.get(k),bool): mal.append(f"{k} tiene que ser true o false")
    return f,mal

def fecha(x):
    """'2026-12-26T18:00' en hora de España -> ISO en UTC. 'ahora' y 'privado' se devuelven tal cual."""
    if x in("ahora","privado"): return x
    try: d=datetime.fromisoformat(x)
    except ValueError: raise Fallo("Fecha no válida. Ejemplo: 2026-12-26T18:00")
    d=d if d.tzinfo else d.replace(tzinfo=zona()); u=d.astimezone(timezone.utc)
    if u<datetime.now(timezone.utc)+timedelta(minutes=15): raise Fallo("La fecha tiene que ser al menos 15 minutos posterior a ahora")
    return u.strftime("%Y-%m-%dT%H:%M:%SZ")
def bonita(iso):
    d=datetime.fromisoformat(iso.replace("Z","+00:00")).astimezone(zona()); return ["lunes","martes","miércoles","jueves","viernes","sábado","domingo"][d.weekday()]+d.strftime(" %d/%m/%Y a las %H:%M (hora de España)")

def cuerpo(f,cuando):
    est=dict(privacyStatus="public" if cuando=="ahora" else "private",selfDeclaredMadeForKids=f["para_ninos"],containsSyntheticMedia=f["contenido_ia"],embeddable=True,publicStatsViewable=True,license="youtube")
    if cuando not in("ahora","privado"): est["publishAt"]=cuando
    return dict(snippet=dict(title=f["titulo"].strip(),description=f["descripcion"],tags=f.get("etiquetas",[]),categoryId=str(f["categoria"]),defaultLanguage=f["idioma"],defaultAudioLanguage=f.get("idioma_audio",f["idioma"])),status=est,paidProductPlacementDetails=dict(hasPaidProductPlacement=f["promocion_pagada"]))

# ---------- subir ----------
def sube_archivo(f,cuando):
    """Subida reanudable: si se corta, el mismo comando sigue por donde iba."""
    v=f["video"]; total=v.stat().st_size; PRIVADO.mkdir(parents=True,exist_ok=True); marca=PRIVADO/f"subida-{re.sub(r'[^A-Za-z0-9]','_',str(v))[-80:]}.json"
    huella=[total,v.stat().st_mtime_ns,cuerpo(f,cuando),canal()["id"]]; url=None; hecho=0
    if marca.exists():
        m=json.loads(marca.read_text())
        if m["huella"]==huella: url=m["url"]
    def estado():
        s,h,b=pide("PUT",url,b"",{"Content-Range":f"bytes */{total}","Content-Length":"0"},crudo=True)
        return (json.loads(b),total) if s in(200,201) else (None,int(h["Range"].split("-")[1])+1 if h.get("Range") else 0)
    if url:
        try:
            r,hecho=estado()
            if r: marca.unlink(); return r
            print(f"Sigo la subida por el {100*hecho//total} %")
        except Fallo as e:
            if getattr(e,"codigo",0) not in(404,410): raise
            url=None; hecho=0
    if not url:
        q=urllib.parse.urlencode(dict(uploadType="resumable",part="snippet,status,paidProductPlacementDetails",notifySubscribers=str(f["avisar_suscriptores"]).lower()))
        _,h,_=pide("POST",f"{API}/upload/youtube/v3/videos?{q}",cuerpo(f,cuando),{"X-Upload-Content-Length":str(total),"X-Upload-Content-Type":mimetypes.guess_type(v.name)[0] or "video/mp4"},crudo=True)
        url=h["Location"]; marca.write_text(json.dumps(dict(url=url,huella=huella)))
    fallos=0
    with open(v,"rb") as a:
        while True:
            a.seek(hecho); b=a.read(TROZO)
            try:
                s,h,r=pide("PUT",url,b,{"Content-Range":f"bytes {hecho}-{hecho+len(b)-1}/{total}","Content-Type":"video/mp4"},crudo=True,intentos=1,tope=600)
                if s in(200,201): marca.unlink(); print("Vídeo subido"); return json.loads(r)
                hecho=int(h["Range"].split("-")[1])+1 if h.get("Range") else 0; fallos=0; print(f"  {100*hecho//total} %")
            except Fallo as e:
                fallos+=1
                if fallos>6 or getattr(e,"codigo",500) in(400,401,403): raise
                time.sleep(min(60,2**fallos)); r,hecho=estado()
                if r: marca.unlink(); return r

def guarda(d,**k):
    p=d/"subido.json"; j=json.loads(p.read_text("utf8")) if p.exists() else {}; j.update(k); p.write_text(json.dumps(j,ensure_ascii=False,indent=1)+"\n","utf8"); return j
def subido(d):
    p=Path(d).resolve()/"subido.json"
    if not p.exists(): raise Fallo("Este vídeo aún no se ha subido desde aquí")
    return json.loads(p.read_text("utf8"))["id"]

def subir(carpeta,cuando):
    f,mal=ficha(carpeta); d=f["carpeta"]
    if mal: raise Fallo("Ficha incompleta: "+"; ".join(mal))
    if (d/"subido.json").exists(): raise Fallo(f"Ya se subió: https://youtu.be/{subido(d)}. Para terminar lo que falte: yt.py completar")
    cu=fecha(cuando); c=canal_seguro()
    for v in ultimos(c):
        if v["snippet"]["title"].strip().lower()==f["titulo"].strip().lower(): raise Fallo(f"Ya hay un vídeo con ese título en el canal: https://youtu.be/{v['id']}. No lo subo dos veces")
    r=sube_archivo(f,cu); i=r["id"]
    guarda(d,id=i,url=f"https://youtu.be/{i}",canal=c["id"],titulo=f["titulo"],publica=cu if cu!="ahora" else datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),declarado_ia=r.get("status",{}).get("containsSyntheticMedia"))
    print(f"https://youtu.be/{i}")
    if r.get("status",{}).get("containsSyntheticMedia")!=f["contenido_ia"]: marca_ia(f,i)
    return completar(d)

def marca_ia(f,i):
    """Segundo intento de la casilla de IA. Al cambiar 'status' hay que reenviarlo entero o YouTube borra la fecha."""
    s=videos([i],"status")[0]["status"]; e={k:s[k] for k in("privacyStatus","publishAt","embeddable","publicStatsViewable","license") if k in s}
    r=yt("PUT","videos",dict(id=i,status={**e,"selfDeclaredMadeForKids":f["para_ninos"],"containsSyntheticMedia":f["contenido_ia"]}),part="status")
    guarda(f["carpeta"],declarado_ia=r.get("status",{}).get("containsSyntheticMedia"))

def multiparte(meta,b,tipo):
    s="limite7f3a9"; return (f"--{s}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{json.dumps(meta)}\r\n--{s}\r\nContent-Type: {tipo}\r\n\r\n".encode()+b+f"\r\n--{s}--\r\n".encode(),{"Content-Type":f"multipart/related; boundary={s}"})

def completar(carpeta,espera=480):
    f,mal=ficha(carpeta); d=f["carpeta"]; canal_seguro(); i=subido(d); fallos=[]
    def paso(n,g):
        try: g(); print("✓",n)
        except Fallo as e: fallos.append(f"{n}: {e}"); print("✗",n,"·",e)
    def subs():
        hay={x["snippet"]["language"] for x in yt("GET","captions",part="snippet",videoId=i).get("items",[]) if x["snippet"]["trackKind"]!="ASR"}
        for s in f.get("subtitulos",[]):
            if s["idioma"] in hay: continue
            b,h=multiparte(dict(snippet=dict(videoId=i,language=s["idioma"],name=s.get("nombre",""),isDraft=False)),s["ruta"].read_bytes(),"application/octet-stream")
            pide("POST",f"{API}/upload/youtube/v3/captions?uploadType=multipart&part=snippet",b,h)
    def mini():
        # en los Shorts YouTube solo la respeta cuando el vídeo ya está procesado
        fin=time.time()+espera
        while True:
            e=videos([i],"processingDetails,status")[0]; p=e.get("processingDetails",{}).get("processingStatus")
            if p=="succeeded" or e["status"]["uploadStatus"]=="processed": break
            if p in("failed","terminated") or e["status"]["uploadStatus"] in("failed","rejected"): raise Fallo("YouTube no ha podido procesar el vídeo: "+str(e["status"].get("failureReason") or e["status"].get("rejectionReason")))
            if time.time()>fin: raise Fallo("YouTube sigue procesando. Repite «completar» en unos minutos")
            time.sleep(15)
        pide("POST",f"{API}/upload/youtube/v3/thumbnails/set?uploadType=media&videoId={i}",f["miniatura"].read_bytes(),{"Content-Type":mimetypes.guess_type(f["miniatura"].name)[0]},tope=300); guarda(d,miniatura=True)
    def listas():
        mias={p["snippet"]["title"].strip().lower():p["id"] for p in todo("playlists",part="snippet",mine="true")}
        for n in f["listas"]:
            l=mias.get(n.strip().lower()) or yt("POST","playlists",dict(snippet=dict(title=n,defaultLanguage=f["idioma"]),status=dict(privacyStatus="public")),part="snippet,status")["id"]
            if not yt("GET","playlistItems",part="id",playlistId=l,videoId=i).get("items"): yt("POST","playlistItems",dict(snippet=dict(playlistId=l,resourceId=dict(kind="youtube#video",videoId=i))),part="snippet")
    if f.get("subtitulos"): paso("subtítulos",subs)
    if f["listas"]: paso("listas",listas)
    if f.get("miniatura") and not json.loads((d/"subido.json").read_text("utf8")).get("miniatura"): paso("miniatura",mini)
    if json.loads((d/"subido.json").read_text("utf8")).get("declarado_ia")!=f["contenido_ia"]: paso("casilla de IA",lambda:marca_ia(f,i))
    return comprobar(d) and not fallos

def comprobar(carpeta):
    f,_=ficha(carpeta); d=f["carpeta"]; i=subido(d); g=json.loads((d/"subido.json").read_text("utf8")); r=videos([i],"snippet,status,paidProductPlacementDetails,processingDetails")
    if not r: raise Fallo("YouTube no encuentra el vídeo")
    v=r[0]; s,e=v["snippet"],v["status"]; ca=yt("GET","captions",part="snippet",videoId=i).get("items",[]); q=[("título",s["title"]==f["titulo"].strip()),("descripción",s["description"].strip()==f["descripcion"].strip()),("etiquetas",{x.lower() for x in s.get("tags",[])}=={x.lower() for x in f.get("etiquetas",[])}),("categoría",s["categoryId"]==str(f["categoria"])),("idioma",s.get("defaultAudioLanguage","").lower()==f.get("idioma_audio",f["idioma"]).lower()),
       ("público infantil: "+("sí" if f["para_ninos"] else "no"),e.get("selfDeclaredMadeForKids",e.get("madeForKids"))==f["para_ninos"]),("promoción pagada: "+("sí" if f["promocion_pagada"] else "no"),v.get("paidProductPlacementDetails",{}).get("hasPaidProductPlacement",False)==f["promocion_pagada"]),
       ("contenido con IA: "+("sí" if f["contenido_ia"] else "no")+" (confirmado por YouTube al guardarlo)",g.get("declarado_ia")==f["contenido_ia"]),("subtítulos",all(any(c["snippet"]["language"].lower()==x["idioma"].lower() and c["snippet"]["status"]!="failed" for c in ca) for x in f.get("subtitulos",[])))]
    if f.get("miniatura"): q.append(("miniatura",bool(g.get("miniatura"))))
    if e["privacyStatus"]=="private" and "Z" in g.get("publica",""): q.append(("programado",e.get("publishAt","")[:16]==g["publica"][:16]))
    for n,ok in q: print("✓" if ok else "✗",n)
    print("Estado:",{"private":"programado para el "+bonita(e["publishAt"]) if e.get("publishAt") else "privado","public":"público","unlisted":"oculto"}[e["privacyStatus"]],"·",v.get("processingDetails",{}).get("processingStatus","")); print(f"https://studio.youtube.com/video/{i}/edit"); return all(ok for _,ok in q)

def comentario(carpeta):
    f,_=ficha(carpeta); i=subido(carpeta); c=canal_seguro(); d=f["carpeta"]
    if not f.get("primer_comentario"): raise Fallo("La ficha no lleva primer comentario")
    if videos([i],"status")[0]["status"]["privacyStatus"]!="public": raise Fallo("Aún no es público: YouTube no deja comentar")
    if json.loads((d/"subido.json").read_text("utf8")).get("comentario"): raise Fallo("El comentario ya está puesto")
    r=yt("POST","commentThreads",dict(snippet=dict(channelId=c["id"],videoId=i,topLevelComment=dict(snippet=dict(textOriginal=f["primer_comentario"])))),part="snippet"); guarda(d,comentario=r["id"]); print("✓ comentario publicado. Fijarlo es a mano")

def hueco(car=None):
    """Primer hueco libre entre las horas del canal. Si la ficha pide una hora («hora»), el primer día en que esté libre."""
    C=canal(); c=canal_seguro(); z=zona(); ya=datetime.now(z)+timedelta(hours=1); oc=[]
    for v in ultimos(c):
        x=v["status"].get("publishAt") or v["snippet"]["publishedAt"]; oc.append(datetime.fromisoformat(x.replace("Z","+00:00")).astimezone(z))
    pide_=json.loads((Path(car)/"subida.json").read_text("utf8")).get("hora") if car and (Path(car)/"subida.json").exists() else None
    for n in range(120):
        dia=datetime.now(z).date()+timedelta(days=n)
        if dia.isoweekday() not in C["dias"]: continue
        for h in [pide_] if pide_ else C["horas"]:
            d=datetime(dia.year,dia.month,dia.day,*map(int,h.split(":")),tzinfo=z)
            if d>=ya and all(abs((d-o).total_seconds())>=3600 for o in oc): return d.strftime("%Y-%m-%dT%H:%M")
    raise Fallo("No encuentro hueco en los próximos meses")

# ---------- análisis ----------
def consulta(**q):
    r=pide("GET",ANA+"?"+urllib.parse.urlencode(dict(ids="channel==MINE",**q))); n=[c["name"] for c in r["columnHeaders"]]; return [dict(zip(n,x)) for x in r.get("rows",[])]
def clics():
    """Impresiones y CTR. Solo salen en los informes diarios, que hay que activar una vez."""
    j=[x for x in pide("GET",REP+"/jobs").get("jobs",[]) if x["reportTypeId"]=="channel_reach_basic_a1"]
    if not j: pide("POST",REP+"/jobs",dict(reportTypeId="channel_reach_basic_a1",name="clics")); return None
    dias={}; pag=""
    while True:
        r=pide("GET",f"{REP}/jobs/{j[0]['id']}/reports?pageSize=100"+(f"&pageToken={pag}" if pag else ""))
        for x in r.get("reports",[]):
            a=dias.get(x["startTime"])
            if not a or x["createTime"]>a["createTime"]: dias[x["startTime"]]=x   # YouTube a veces rehace un día: vale el último
        pag=r.get("nextPageToken")
        if not pag: break
    t={}
    for x in dias.values():
        for l in csv.DictReader(io.StringIO(pide("GET",x["downloadUrl"],crudo=True)[2].decode())):
            n=float(l["video_thumbnail_impressions"] or 0); a=t.setdefault(l["video_id"],[0,0.]); a[0]+=n; a[1]+=n*float(l["video_thumbnail_impressions_ctr"] or 0)
    return {k:dict(impresiones=int(n),clics=c,ctr=100*c/n if n else 0) for k,(n,c) in t.items()} if dias else None

def informe(que=()):
    c=canal_seguro(); ids=[subido(x) if Path(x).is_dir() else x for x in que] or [v["id"] for v in ultimos(c)[:10]]; V=[v for v in videos(ids) if v["snippet"]["channelId"]==c["id"]]
    if not V: return dict(canal=c["snippet"]["title"].strip(),videos=[],nota="Todavía no hay vídeos")
    hoy=datetime.now(timezone.utc).date(); ini=min(v["snippet"]["publishedAt"][:10] for v in V); q=dict(startDate=ini,endDate=str(hoy))
    M={x["video"]:x for x in consulta(dimensions="video",metrics="views,engagedViews,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained",filters="video=="+",".join(v["id"] for v in V),sort="-views",maxResults=50,**q)}
    try: K=clics(); nota=None if K is not None else "Los clics y el CTR se han activado ahora: YouTube tarda hasta 48 horas en dar el primer informe"
    except Fallo as e: K=None; nota=f"Sin datos de clics: {e}"
    S=[]
    for v in V:
        i=v["id"]; m=M.get(i,{}); dur=sum(int(n or 0)*k for n,k in zip(re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?",v["contentDetails"].get("duration","PT0S")).groups(),(86400,3600,60,1)))
        x=dict(id=i,titulo=v["snippet"]["title"],estado=v["status"]["privacyStatus"],publicado=v["snippet"]["publishedAt"][:10],duracion_s=dur,vistas_en_directo=int(v["statistics"].get("viewCount",0)),vistas=m.get("views"),vistas_con_interes=m.get("engagedViews"),duracion_media_s=m.get("averageViewDuration"),porcentaje_visto=m.get("averageViewPercentage"),minutos=m.get("estimatedMinutesWatched"),me_gusta=m.get("likes"),comentarios=m.get("comments"),compartidos=m.get("shares"),suscriptores=m.get("subscribersGained"))
        if K and i in K: x.update(K[i])
        if m.get("views"):
            try:
                R=consulta(dimensions="elapsedVideoTimeRatio",metrics="audienceWatchRatio,relativeRetentionPerformance",filters="video=="+i,**q)
                x["retencion"]=[(round(a["elapsedVideoTimeRatio"]*dur,1),round(100*a["audienceWatchRatio"])) for a in R]
                P=x["retencion"]; x["mayores_caidas"]=sorted([(b[0],b[1]-a[1]) for a,b in zip(P,P[1:]) if b[1]<a[1]],key=lambda z:z[1])[:3]
                en=lambda s:next((p for t,p in P if t>=s),None); x["retencion_3s"]=en(3); x["retencion_30s"]=en(30) if dur>35 else None; x["retencion_final"]=P[-1][1] if P else None
                x["procedencia"]={a["insightTrafficSourceType"]:a["views"] for a in consulta(dimensions="insightTrafficSourceType",metrics="views",filters="video=="+i,sort="-views",**q)}
            except Fallo as e: x["nota"]=str(e)
        S.append(x)
    return dict(canal=c["snippet"]["title"].strip(),desde=ini,datos="los de vistas, tiempo y retención llegan con 2 o 3 días de retraso",nota=nota,videos=S)

def main(a):
    if not a or a[0] not in("conexion","canal","hueco","ficha","subir","completar","comprobar","comentario","informe"): print(__doc__); return 2
    o,r=a[0],a[1:]
    if o=="conexion":
        c=mi_canal(); q=canal(); s=c["statistics"]; print(f"Las claves abren «{c['snippet']['title'].strip()}» ({c['snippet'].get('customUrl','')}, {c['id']}): {s.get('subscriberCount','?')} suscriptores, {s['videoCount']} vídeos"); print("✓ Es el canal de este proyecto" if c["id"]==q["id"] else f"✗ Este proyecto publica en «{q['nombre']}» ({q['id'] or 'sin confirmar'})"); return int(c["id"]!=q["id"])
    if o=="canal":
        c=mi_canal()
        if c["id"]!=r[0]: raise Fallo(f"Las claves abren {c['id']}, no {r[0]}")
        q=canal(); q.update(id=c["id"],nombre=c["snippet"]["title"].strip()); (AQUI/"canal.json").write_text(json.dumps(q,ensure_ascii=False,indent=1)+"\n","utf8"); print("✓ Canal fijado:",q["nombre"])
    if o=="hueco": h=hueco(*r[:1]); print(h,"·",bonita(fecha(h)))
    if o=="ficha":
        f,mal=ficha(r[0])
        for k in("titulo","descripcion","etiquetas","categoria","idioma","contenido_ia","promocion_pagada","para_ninos","listas","video","miniatura","primer_comentario"): print(f"{k}: {f.get(k)}")
        print("subtitulos:",[(str(s['ruta']),s["idioma"]) for s in f.get("subtitulos",[])]); print("✓ Lista para subir" if not mal else "✗ "+"\n✗ ".join(mal)); return int(bool(mal))
    if o=="subir": return int(not subir(r[0],r[1] if len(r)>1 else hueco(r[0])))
    if o=="completar": return int(not completar(r[0]))
    if o=="comprobar": return int(not comprobar(r[0]))
    if o=="comentario": comentario(r[0])
    if o=="informe": print(json.dumps(informe(r),ensure_ascii=False,indent=1))
    return 0
if __name__=="__main__":
    try: sys.exit(main(sys.argv[1:]))
    except Fallo as e: print("✗",e); sys.exit(1)
