"""Servidor MCP para usar yt.py desde Claude Desktop, en tu ordenador. Necesita: pip install mcp tzdata"""
import contextlib,io,json
from pathlib import Path
try: from mcp.server.mcpserver import MCPServer        # mcp 2
except ImportError: from mcp.server.fastmcp import FastMCP as MCPServer   # mcp 1
import yt
s=MCPServer("youtube")

def corre(g):
    o=io.StringIO()
    with contextlib.redirect_stdout(o):   # la salida normal es el canal del protocolo: nada debe escribirse ahí
        try: r=g()
        except yt.Fallo as e: return f"{o.getvalue()}✗ {e}"
    return o.getvalue()+("" if r is None or isinstance(r,bool) else json.dumps(r,ensure_ascii=False,indent=1))

@s.tool()
def subir_video_youtube(video:str,titulo:str,descripcion:str,fecha_publicacion:str="privado",canal:str="",srt:str="",miniatura:str="",tags:list[str]=[],idioma:str="es-ES",es_ia:bool=True,promocion_pagada:bool=False,para_ninos:bool=False,listas:list[str]=[],primer_comentario:str="")->str:
    """Sube un vídeo y lo programa. Rutas absolutas. fecha_publicacion: 'AAAA-MM-DDTHH:MM' en hora de España, 'ahora' o 'privado'.
    canal: ID opcional; si no es el canal de las claves, no se sube nada. Pide confirmación al usuario antes de usarla."""
    def g():
        c=yt.canal_seguro()
        if canal and canal!=c["id"]: raise yt.Fallo("El canal indicado no es el de las claves")
        v=Path(video).expanduser().resolve(); d=v.with_name(v.stem+"-youtube"); d.mkdir(exist_ok=True); r=lambda x:str(Path(x).expanduser().resolve())
        f=dict(video=str(v),titulo=titulo,descripcion=descripcion,etiquetas=tags,idioma=idioma,contenido_ia=es_ia,promocion_pagada=promocion_pagada,para_ninos=para_ninos,listas=listas)
        if srt: f["subtitulos"]=[dict(archivo=r(srt),idioma=idioma)]
        if miniatura: f["miniatura"]=r(miniatura)
        if primer_comentario: f["primer_comentario"]=primer_comentario
        (d/"subida.json").write_text(json.dumps(f,ensure_ascii=False,indent=1),"utf8"); return yt.subir(d,fecha_publicacion)
    return corre(g)

@s.tool()
def informe_youtube(videos:list[str]=[])->str:
    """Visualizaciones, impresiones, clics, CTR, duración media y retención. Sin IDs: los 10 últimos vídeos."""
    return corre(lambda:yt.informe(videos))

if __name__=="__main__": s.run()
