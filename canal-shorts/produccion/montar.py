"""Monta un Short: elige la mejor toma de cada frase, saca los tiempos de cada palabra, crea música y efectos,
dibuja los fotogramas y lo une todo.   Uso: python montar.py <carpeta> [voz|video|todo]
Necesita: numpy soundfile librosa faster-whisper, ffmpeg y Playwright (node)."""
import json,re,subprocess,sys,unicodedata,difflib
from pathlib import Path
AQUI=Path(__file__).parent; SR=48000; FPS=24

def grupos(W):
    """Junta palabras en tiras cortas, sin mezclar frases."""
    G=[];g=[]
    for i,p in enumerate(W):
        g.append(p); sig=W[i+1] if i+1<len(W) else None; letras=sum(len(x["w"]) for x in g)
        if not sig or sig["e"]!=p["e"] or p["w"][-1] in ".,»" or len(g)>=4 or letras+len(sig["w"])>19: G.append(dict(p=g,a=g[0]["a"]-.06)); g=[]
    for a,b in zip(G,G[1:]+[None]): a["b"]=min(b["a"] if b else 1e9,a["p"][-1]["b"]+.45)
    return G

def pl(s): return re.sub(r"[^a-z0-9]","",unicodedata.normalize("NFD",s.lower()).encode("ascii","ignore").decode())
NUM={"9":"nueve","5":"cinco","3":"tres"}

def voz(d):
    import numpy as np,soundfile as sf,librosa
    from faster_whisper import WhisperModel
    wh=WhisperModel("small",compute_type="int8",cpu_threads=4); datos=json.loads((d/"escenas.json").read_text()); P=[];E=[];t=0;pista=[]
    for n,e in enumerate(datos["escenas"]):
        ws=e["voz"].split(); mejor=None
        for f in sorted((d/"tomas").glob(f"{n:02d}_*.wav")):
            if e.get("toma") is not None and f.stem!=f"{n:02d}_{e['toma']}": continue
            y,sr=sf.read(f); y=y if y.ndim==1 else y.mean(1); y=librosa.resample(y,orig_sr=sr,target_sr=SR) if sr!=SR else y
            y,_=librosa.effects.trim(y,top_db=38); s,_=wh.transcribe(librosa.resample(y,orig_sr=SR,target_sr=16000).astype("float32"),language="es",word_timestamps=True)
            o=[w for x in s for w in x.words]; A=[pl(w) for w in ws]; B=[NUM.get(pl(w.word),pl(w.word)) for w in o]
            nota=difflib.SequenceMatcher(None,"".join(A),"".join(B)).ratio(); ritmo=len(ws)/(len(y)/SR)
            # primero que se entienda; después, un ritmo natural
            punt=nota-.03*abs(ritmo-2.9); print(f.name,f"acierto {nota:.2f} ritmo {ritmo:.1f}"," ".join(w.word.strip() for w in o))
            if not mejor or punt>mejor[0]: mejor=(punt,y,o,A,B,f.name)
        _,y,o,A,B,nom=mejor; print("  ->",nom)
        y=y*(10**(-19/20)/np.sqrt(np.mean(y[abs(y)>.02]**2)))
        if e.get("ritmo"): k=e["ritmo"]; sf.write("/tmp/_v.wav",y,SR); subprocess.run(["ffmpeg","-v","error","-y","-i","/tmp/_v.wav","-af",f"atempo={k}","-ar",str(SR),"/tmp/_w.wav"],check=True); y=sf.read("/tmp/_w.wav")[0]
        else: k=1
        a=[None]*len(ws)
        for i,j,m in difflib.SequenceMatcher(None,A,B).get_matching_blocks():
            for q in range(m): a[i+q]=(o[j+q].start/k,o[j+q].end/k)
        fin=len(y)/SR
        for i in range(len(ws)):  # lo que no coincide se reparte entre sus vecinas
            if a[i] is None:
                j=next((x for x in range(i,len(ws)) if a[x]),None); ini=a[i-1][1] if i else 0; lim=a[j][0] if j is not None else fin; m=(j if j is not None else len(ws))-i; a[i]=(ini,ini+(lim-ini)/m)
        pre=.06 if n else .0; post=e.get("pausa",.16)
        for w,(x,z) in zip(ws,a): P.append(dict(w=w,a=round(t+pre+x,3),b=round(t+pre+z,3),e=n))
        dur=pre+fin+post; E.append(dict(id=e["id"],n=n,ini=round(t,3),dur=round(dur,3)))
        pista+=[np.zeros(int(pre*SR)),y,np.zeros(int(post*SR))]; t+=dur
    v=np.concatenate(pista); sf.write(d/"voz.wav",v,SR)
    (d/"tiempos.json").write_text(json.dumps(dict(carpeta=d.name,dur=round(len(v)/SR,3),escenas=E,palabras=P,grupos=grupos(P)),ensure_ascii=False,indent=1)); print("duración",len(v)/SR)

def sonido(d):
    """Pizzicato de puntillas y efectos de papel, todo generado aquí: nada que licenciar."""
    import numpy as np,soundfile as sf
    G=json.loads((d/"tiempos.json").read_text()); N=int((G["dur"]+.1)*SR); mus=np.zeros(N+SR*3); fx=np.zeros(N+SR*3); r=np.random.default_rng(5)
    def cuerda(f,s=.7,b=.994):
        n=int(SR/f); x=r.uniform(-1,1,n); x=np.convolve(np.r_[x,x[:7]],np.ones(8)/8,"valid"); L=int(s*SR); y=np.zeros(L); y[:n]=x
        for i in range(n,L,n-1):  # Karplus-Strong por bloques
            m=min(n-1,L-i); y[i:i+m]=b*.5*(y[i-n:i-n+m]+y[i-n+1:i-n+1+m]) if i>n else b*.5*(y[i-n:i-n+m]+np.r_[0,y[i-n:i-n+m-1]])
        return y*np.exp(-np.arange(L)/SR*4.5)*np.minimum(1,np.arange(L)/60)
    def pon(b,t,y,g=1):
        i=max(0,int(t*SR)); m=min(len(y),len(b)-i)
        if m>0: b[i:i+m]+=y[:m]*g
    hz=lambda m:440*2**((m-69)/12); neg=60/104; comp=neg*4
    era=next(e["ini"] for e in G["escenas"] if e["id"]==json.loads((d/"escenas.json").read_text()).get("silencio","")) if json.loads((d/"escenas.json").read_text()).get("silencio") else 1e9
    acordes=[(38,[62,65,69]),(38,[62,65,69]),(43,[62,67,70]),(45,[61,64,69])]; mel=[[74,None,73,74,77,None,None,None],[69,None,68,69,74,None,None,None],[70,None,69,70,74,None,77,None],[76,None,73,None,69,None,None,None]]
    durs={}
    def nota(m,s=.7): return durs.setdefault((m,s),cuerda(hz(m),s))
    t=0;k=0
    while t<G["dur"]:
        b,ac=acordes[k%4]
        for i in range(8):
            x=t+i*neg/2+(.02 if i%2 else 0)
            if era-.25<x<era+1.5: continue
            if i in(0,4): pon(mus,x,nota(b if i==0 else b+7,1.),1.0)
            if i%2: [pon(mus,x+j*.008,nota(m,.35),.28) for j,m in enumerate(ac)]
            if k%8>1 and mel[k%4][i]: pon(mus,x,nota(mel[k%4][i],.6),.55)
        t+=comp;k+=1
    mus=mus/max(abs(mus))*.105
    def ruido(s,a,b): n=int(s*SR); x=r.normal(size=n); F=np.fft.rfft(x); f=np.fft.rfftfreq(n,1/SR); F[(f<a)|(f>b)]=0; y=np.fft.irfft(F,n); return y/max(abs(y))
    def papel(): s=.22; n=int(s*SR); u=np.arange(n)/n; return ruido(s,1200,7500)*(np.sin(np.pi*u)**2*.6+np.exp(-((u-.7)/.06)**2))*.28
    def pop(f=480): n=int(.09*SR); u=np.arange(n)/SR; return np.sin(2*np.pi*(f*u+f*2.2*u*u))*np.exp(-u*42)*.35
    def gotita(): n=int(.12*SR); u=np.arange(n)/SR; return np.sin(2*np.pi*(700*u+4200*u*u))*np.exp(-u*38)*.13
    def golpe(): n=int(.35*SR); u=np.arange(n)/SR; return (np.sin(2*np.pi*(95*u-60*u*u))*np.exp(-u*13)+ruido(.35,200,1800)*np.exp(-u*48)*.5)*.55
    def raya(s): n=int(s*SR); u=np.arange(n)/SR; return ruido(s,2200,6500)*(.35+.65*abs(np.sin(u*24)))*.10
    def brillo(): return sum(np.pad(nota(m,.7),(int(i*.055*SR),SR))[:SR]*.3 for i,m in enumerate([86,90,93,98]))
    tipos=dict(papel=papel,pop=pop,gota=gotita,golpe=golpe,raya=lambda:raya(.9),brillo=brillo)
    for e in G["escenas"][1:]: pon(fx,e["ini"]-.05,papel(),.8)
    for x in json.loads((d/"escenas.json").read_text()).get("efectos",[]):
        e=next(e for e in G["escenas"] if e["id"]==x["en"]); T=e["ini"]
        if x.get("palabra"): T=next(p["a"] for p in G["palabras"] if p["e"]==e["n"] and pl(p["w"])==pl(x["palabra"]))
        for i in range(x.get("veces",1)): pon(fx,T+x.get("mas",0)+i*x.get("cada",.13),(pop(420+i*70) if x["suena"]=="pop" else tipos[x["suena"]]()),x.get("vol",1))
    v,_=sf.read(d/"voz.wav"); v=np.pad(v,(0,max(0,N-len(v))))[:N]; mus,fx=mus[:N],fx[:N]
    env=np.convolve(abs(v),np.ones(4800)/4800,"same"); mus*=1-.45*np.minimum(1,env/.05); mus[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR))
    m=v+mus+fx*.8; sf.write(d/"mezcla.wav",np.clip(m,-1,1),SR)

def video(d):
    G=json.loads((d/"tiempos.json").read_text()); n=int(G["dur"]*FPS); sal=d/f"{d.name}.mp4"; partes=4; cortes=[n*i//partes for i in range(partes+1)]
    ps=[subprocess.Popen(["node",str(AQUI/"dibujar.js"),str(d/"tiempos.json"),str(cortes[i]),str(cortes[i+1]),str(FPS),str(d/f"p{i}.mp4")]) for i in range(partes)]
    assert all([p.wait()==0 for p in ps]),"falló un tramo"
    (d/"lista.txt").write_text("".join(f"file 'p{i}.mp4'\n" for i in range(partes)))
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-i",str(d/"lista.txt"),"-i",str(d/"mezcla.wav"),"-map","0:v","-map","1:a","-c:v","copy","-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ar","48000","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",str(sal)],check=True)
    for i in range(partes): (d/f"p{i}.mp4").unlink()
    (d/"lista.txt").unlink(); print(sal,round(sal.stat().st_size/1e6,1),"MB")

if __name__=="__main__":
    d=Path(sys.argv[1]).resolve(); q=(sys.argv[2:] or ["todo"])[0]
    if q in("voz","todo"): voz(d)
    if q in("voz","sonido","todo"): sonido(d)
    if q in("video","todo"): video(d)
