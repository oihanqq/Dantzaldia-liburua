"""Monta un Short de «mundos»: voz, música y efectos propios, imagen en 3D y mezcla.
Uso: python montar.py <carpeta> [voz|sonido|video|todo]"""
import json,subprocess,sys
from pathlib import Path
AQUI=Path(__file__).parent; sys.path.insert(0,str(AQUI.parent/"produccion"))
from montar import voz,pl,SR
FPS=30; ESCALA=.6667

def sonido(d):
    """Todo se genera aquí: nada que licenciar. Cada escena lleva su armonía y cada cambio de mundo su golpe."""
    import numpy as np,soundfile as sf
    from scipy.signal import fftconvolve,butter,sosfilt
    G=json.loads((d/"tiempos.json").read_text()); N=int((G["dur"]+.1)*SR); r=np.random.default_rng(7); T=lambda s:np.arange(int(s*SR))/SR
    E={e["id"]:e["ini"] for e in G["escenas"]}; fin=G["dur"]
    def q(i,p,n=0): e=next(e for e in G["escenas"] if e["id"]==i); return [w["a"] for w in G["palabras"] if w["e"]==e["n"] and pl(w["w"])==pl(p)][n]
    seco=np.zeros((N+SR*4,2)); hum=np.zeros((N+SR*4,2)); mus=np.zeros((N+SR*4,2))
    def pon(b,t,y,g=1,p=0.):
        i=max(0,int(t*SR)); m=min(len(y),len(b)-i)
        if m>0: b[i:i+m,0]+=y[:m]*g*min(1,1-p); b[i:i+m,1]+=y[:m]*g*min(1,1+p)
    hz=lambda m:440*2**((m-69)/12); fil=lambda x,a,b:sosfilt(butter(2,[a,b],"band",fs=SR,output="sos"),x); rui=lambda s:r.normal(size=int(s*SR))
    def colchon(ms,s):
        t=T(s); y=sum(np.sin(2*np.pi*hz(m)*k*(1+dt)*t+r.random()*6)/k**1.6 for m in ms for k in(1,2,3,4) for dt in(-.003,0,.0035)); a=min(.7,s/3); return y*np.minimum(1,t/a)*np.minimum(1,(s-t)/a)/len(ms)/5
    def campana(m,s=1.3): t=T(s); f=hz(m); return (np.sin(2*np.pi*f*t+1.6*np.exp(-t*7)*np.sin(2*np.pi*f*3.01*t))*np.exp(-t*4.2)+.25*np.sin(2*np.pi*f*2*t)*np.exp(-t*7))*np.minimum(1,t*400)
    def pulso(m,s=.22): t=T(s); f=hz(m); return np.tanh(2*sum(np.sin(2*np.pi*f*k*t)/k for k in(1,2,3,4)))*np.exp(-t*13)*np.minimum(1,t*500)
    def sub(f0=95,f1=32,s=1.3): t=T(s); f=f1+(f0-f1)*np.exp(-t*7); return np.tanh(1.6*np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-t*2.8)+np.pad(rui(.03)*.25*np.exp(-T(.03)*150),(0,len(t)-len(T(.03))))
    def bom(s=.3): t=T(s); return np.sin(2*np.pi*np.cumsum(48+110*np.exp(-t*38))/SR)*np.exp(-t*12)
    def vuelo(s,a=300,b=5000,sube=True):
        x=rui(s); n=len(x); y=np.zeros(n); u=np.linspace(0,1,n); u=u if sube else 1-u
        for k in range(6): c=a*(b/a)**((k+.5)/6); y+=fil(x,c*.75,min(c*1.33,20000))*np.exp(-((u-(k+.5)/6)/.16)**2)
        return y*(u**1.3)*np.minimum(1,(1-np.linspace(0,1,n))*12)*1.1
    def ballena(ns,s):
        t=T(s); f=np.interp(t/s,np.linspace(0,1,len(ns)),[hz(m) for m in ns]); f=np.convolve(np.pad(f,2400,"edge"),np.ones(4801)/4801,"valid")*(1+.012*np.sin(2*np.pi*5.2*t)); w=2*np.pi*np.cumsum(f)/SR; return (np.sin(w)+.45*np.sin(2*w+.4)+.2*np.sin(3*w)+.1*np.sin(5*w))*np.sin(np.pi*np.minimum(1,t/s))**.7*.5
    def gluglu(): t=T(.5); return np.sin(2*np.pi*np.cumsum(230*np.exp(-t*3)*(1+.5*np.sin(2*np.pi*9*t)))/SR)*np.exp(-t*5)
    def hielo(): t=T(.5); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((3100,14),(4270,19),(5630,22)))*.3
    def rugido(s): t=T(s); x=fil(rui(s),45,420)*(.6+.4*np.sin(2*np.pi*23*t)*np.sin(2*np.pi*3*t)); w=np.sin(2*np.pi*np.cumsum(41+9*np.sin(2*np.pi*.7*t))/SR); return np.tanh(3*(x*1.3+.8*w))*np.minimum(1,t/(s*.45))*.6
    def crac(s=.5,k=9):
        y=np.zeros(int(s*SR))
        for i in range(k): j=int(r.random()**2*(len(y)-3000)); x=fil(rui(.05),900+2500*r.random(),9000)*np.exp(-T(.05)*(70+90*r.random())); y[j:j+len(x)]+=x*(1-.6*i/k)
        y[:int(.09*SR)]+=np.sin(2*np.pi*170*T(.09))*np.exp(-T(.09)*45)*1.3; return y
    def motor(s): t=T(s); f=np.interp(t/s,[0,.12,.9,1],[70,150,165,60]); w=np.cumsum(f)/SR; return np.tanh(1.5*(((w%1)*2-1)+.6*(((w*1.503)%1)*2-1)))*(.75+.25*np.sin(2*np.pi*13*t))*np.minimum(1,np.minimum(t/.08,(s-t)/.1))*.35
    def clonc(): t=T(.8); return sum(np.sin(2*np.pi*f*t+f)*np.exp(-t*k) for f,k in((312,9),(797,12),(1311,15),(2140,22)))*.35+np.pad(rui(.02)*.6,(0,len(t)-len(T(.02))))
    def paso(): t=T(.7); return np.tanh(2*np.sin(2*np.pi*np.cumsum(34+70*np.exp(-t*20))/SR)*np.exp(-t*6))+fil(rui(.7),200,2600)*np.exp(-t*9)*.35
    def agua(s): t=T(s); return fil(rui(s),250,5200)*(.55+.25*np.sin(2*np.pi*.9*t)+.2*np.sin(2*np.pi*2.3*t+1))*np.minimum(1,np.minimum(t/.3,(s-t)/.3))*.5
    def pio(m=96,s=.16): t=T(s); return np.sin(2*np.pi*np.cumsum(hz(m)*(1+.32*np.sin(np.pi*t/s)))/SR)*np.sin(np.pi*t/s)**.6
    def monedas(k=9):
        y=np.zeros(int(1.4*SR))
        for i in range(k): x=campana(98+r.integers(0,14),.35); j=int(r.random()*1.0*SR); y[j:j+len(x)]+=x*.5
        return y
    def cierre(): t=T(.32); return np.sin(2*np.pi*np.cumsum(70+30*np.exp(-t*20))/SR)*np.exp(-t*11)+fil(rui(.32),120,900)*np.exp(-t*14)*.7
    def cuerda(m,s): t=T(s); return sum(np.sin(2*np.pi*hz(m)*k*(1+.004*np.sin(2*np.pi*5.5*t+v))*t+v)/k for k in(1,2,3,4,5) for v in(0,2.))*np.minimum(1,t/(s*.8))**2*.16
    def historia(H):
        """Partitura de cada Short: escenas con su armonía y golpes con nombre. Los tiempos se escriben «escena:palabra:vez+0.1»."""
        import re
        def cu(x):
            if isinstance(x,(int,float)): return float(x)
            m=re.fullmatch(r"([^:+\-]+)(?::([^:+\-]+))?(?::(\d+))?([+\-][\d.]+)?",x); i,p,n,o=m.groups(); return (fin if i=="fin" else q(i,p,int(n or 0)) if p else E[i])+float(o or 0)
        ne=60/H.get("tempo",126)/2
        for a,b,ac,ar,ri in H["escenas"]:
            a,b=cu(a),cu(b)+(1 if b=="fin" else 0); pon(mus,max(0,a-.15),colchon(ac,b-a+.55),1.0); t=np.ceil(a/ne)*ne;k=0
            while ar and t<b-.04:
                n=ar[(k*3+k//4)%len(ar)]; pon(mus,t,campana(n,.9),.13 if ri else .20,.6*np.sin(k*1.7))
                if ri>0:
                    if k%2==0: pon(mus,t,pulso(ac[0],.2),.20*min(1,ri))
                    if k%4==0 and ri>=1: pon(mus,t,bom(),.75*min(1.1,ri))
                    if k%2 and ri>1: pon(mus,t,fil(rui(.06),6000,14000)*np.exp(-T(.06)*70),.30)
                t+=ne*(1 if ri else 1.5);k+=1
        for g in H["golpes"]:
            t=cu(g[0]); n=g[1]; g_=g[2]; X=g[3:]
            if n=="sub": pon(seco,t,sub(*(X or [95,32,1.3])),g_)
            elif n=="vuelo": s=X[0]; pon(seco,t-s,vuelo(s,*X[1:]),g_)
            elif n=="brillo":
                for i,m in enumerate(X[0]): pon(hum,t+i*(X[1] if len(X)>1 else .06),campana(m,1.6),g_,(-1)**i*.6)
            elif n=="ballena": pon(hum,t,ballena(X[0],X[1]),g_)
            elif n=="rugido": pon(seco,t,rugido(cu(X[0])-t),g_)
            elif n in("motor","agua"): s=cu(X[0])-t; pon(seco if n=="motor" else hum,t,(motor if n=="motor" else agua)(s),g_)
            elif n=="cuerda": pon(hum,t,cuerda(X[1],cu(X[0])-t),g_)
            elif n in("corazon","pasos"):
                z=cu(X[0]); k=0
                while t<z:
                    if n=="corazon": pon(mus,t,bom(.35),g_); pon(mus,t+.20,bom(.3),g_*.6)
                    else: pon(seco,t,paso(),g_,(-1)**k*.35)
                    t+=max(X[2] if len(X)>2 else .4,X[1]*(1-.06*k)); k+=1
            else: pon(seco if n in("cierre","clonc") else hum,t,dict(crac=crac,clonc=clonc,paso=paso,pio=pio,monedas=monedas,cierre=cierre,gluglu=gluglu,hielo=hielo)[n](*X),g_,.0)
        return [[cu(x) for x,_ in H["eco"]],[y for _,y in H["eco"]]]
    def sol():
        # armonía por escenas: [desde, hasta, colchón, arpegio, ritmo]
        com=q("come","comer")+.10; boca=q("salto","boca"); lun=q("lunas","lunas")-.12; ag=E["agarro"]; llo=E["llora"]; vue=E["heroe"]; pe=E["mira"]; m2=q("mira","Mira",1); no=E["noera"]; es=E["escondia"]
        S=[(0,com,[50,57,62,66,69],[74,78,81,86],1),(com,E["salto"],[46,53,58,61,65],[70,73,77,82],.5),(E["salto"],lun,[46,53,58,61,65],[70,73,77,82,85],1.3),(lun,E["fondo"],[43,55,62,66,69,74],[79,81,86,90,93],.0),(E["fondo"],ag,[45,57,61,64,71],[76,81,83,88],.0),(ag,llo,[46,53,58,62,65],[70,74,77,82,86],1.6),(llo,vue,[40,52,59,62,67],[],0),(vue,pe,[50,57,62,66,69,74],[74,78,81,86,90],1.6),(pe,no,[40,52,53,59],[],0),(no,fin+1,[33,34,45,46],[],0)]
        ne=60/126/2
        for a,b,ac,ar,ri in S:
            pon(mus,max(0,a-.15),colchon(ac,b-a+.55),1.0)
            t=np.ceil(a/ne)*ne;k=0
            while ar and t<b-.04:
                n=ar[(k*3+k//4)%len(ar)] ; pon(mus,t,campana(n,.9),.13 if ri else .20,.6*np.sin(k*1.7))
                if ri>0:
                    if k%2==0: pon(mus,t,pulso(ac[0]-0,.2),.20*min(1,ri))
                    if k%4==0 and ri>=1: pon(mus,t,bom(),.75*min(1.1,ri))
                    if k%2 and ri>1: pon(mus,t,fil(rui(.06),6000,14000)*np.exp(-T(.06)*70),.30)
                t+=ne*(1 if ri else 1.5);k+=1
        t=pe
        while t<fin: pon(mus,t,bom(.35),.65); pon(mus,t+.20,bom(.3),.4); t+=max(.42,.95-.09*(t-pe))   # corazón
        # efectos
        pon(hum,0.0,ballena([45,57,60,55],max(1.3,com)),.50); pon(seco,com-.55,vuelo(.55),.35); pon(seco,com,sub(),1.0); pon(seco,com+.10,gluglu(),.5)
        for i in range(5): pon(hum,q("frio","todos")-.2+i*.17,hielo(),.30,(-1)**i*.5)
        pon(seco,E["salto"]-.15,vuelo(.5),.35); pon(seco,boca-.55,vuelo(.65,200,7000),.45); pon(seco,boca+.1,sub(80,38,.8),.6)
        pon(hum,boca+.1,fil(rui(max(.5,lun-boca)),150,900)*.25,.5)
        pon(seco,lun-.5,vuelo(.5,400,9000),.35); pon(seco,lun,sub(70,36,1.6),.7)
        for i,m in enumerate([86,90,93,98,102,105,110]): pon(hum,lun+i*.055,campana(m,1.8),.22,(-1)**i*.6)
        te=q("fondo","Temblando")
        for i in range(12): pon(hum,te+i*.075,campana(88+(i%2),.25),.10)
        pon(seco,ag+.10,sub(130,45,.7),.6); pon(seco,q("agarro","salgo")-.1,vuelo(max(.6,llo-q("agarro","salgo")),250,9000),.45); pon(seco,llo-.08,sub(70,34,1.3),.8)
        pon(hum,llo+.15,ballena([64,69,67,60,62,55],max(2.2,E["caso"]-llo)),.42); pon(hum,llo+1.0,campana(91,1.2),.25); pon(hum,llo+1.09,campana(98,1.),.14)
        pon(seco,vue-.55,vuelo(.55,400,10000),.4); pon(seco,vue,sub(90,40,1.1),.75)
        for i,m in enumerate([74,78,81,86,90]): pon(hum,vue+.05+i*.07,campana(m,1.6),.26)
        pon(hum,pe+.3,ballena([57,56,50],1.6),.30); pon(seco,m2-.03,sub(75,30,1.4),.9)
        pon(seco,no-.1,rugido(fin-no+.15),.50); pon(seco,no-.05,sub(60,26,1.8),.8); pon(hum,no,ballena([40,46,39],2.),.35); pon(seco,fin-1.0,vuelo(1.02,200,12000),.6); pon(seco,fin-.12,sub(150,50,.3),1.0)
        return [[0,boca,boca+.2,ag+.6,llo,llo+.2],[.05,.05,.17,.17,.12,.06]]
    if (d/"sonido.json").exists(): ECO=historia(json.loads((d/"sonido.json").read_text()))
    else: ECO=sol()
    t=T(2.4); ir=np.stack([r.normal(size=len(t))*np.exp(-t*2.6) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); mo=mus*.5+hum+seco*.12
    rev=np.stack([fftconvolve(mo[:,c],fil(ir[:,c],180,7000))[:len(mo)] for c in(0,1)],1)
    v,_=sf.read(d/"voz.wav"); v=np.pad(v,(0,max(0,N-len(v))))[:N]; env=np.convolve(abs(v),np.ones(4800)/4800,"same"); duck=1-.42*np.minimum(1,env/.05)
    # la voz: algo de aire, y eco donde lo pide la historia
    e=np.interp(np.arange(N)/SR,*ECO); vr=np.stack([fftconvolve(v*e,fil(ir[:,c],250,6000))[:N] for c in(0,1)],1)
    f=(mus*.62+seco*.55+hum*.55+rev*.42)[:N]; f*=.16/np.sqrt((f**2).mean()); ef=f*duck[:,None]*.42
    m=v[:,None]*1.0+vr+ef; m[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]; print("voz/fondo dB",round(20*np.log10(np.sqrt((v[env>.02]**2).mean())/np.sqrt((ef[env>.02]**2).mean())),1))
    sf.write(d/"mezcla.wav",np.tanh(m*.9)/.9,SR)

def video(d,partes=4):
    G=json.loads((d/"tiempos.json").read_text()); n=int(G["dur"]*FPS); c=[n*i//partes for i in range(partes+1)]
    ps=[subprocess.Popen(["node",str(AQUI/"rodar.js"),str(d),str(d/"tiempos.json"),str(ESCALA),str(FPS),str(c[i]),str(c[i+1]),str(d/f"p{i}.mp4")]) for i in range(partes)]
    assert all([p.wait()==0 for p in ps]),"falló un tramo"
    une(d,partes)
def une(d,partes=4):
    (d/"lista.txt").write_text("".join(f"file 'p{i}.mp4'\n" for i in range(partes)))
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-i",str(d/"lista.txt"),"-i",str(d/"mezcla.wav"),"-map","0:v","-map","1:a","-c:v","copy","-af","loudnorm=I=-14.5:TP=-2:LRA=11,alimiter=limit=0.8:level=false","-ar","48000","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",str(d/f"{d.name}.mp4")],check=True); print("hecho")

if __name__=="__main__":
    d=Path(sys.argv[1]).resolve(); q=(sys.argv[2:] or ["todo"])[0]
    if q in("voz","todo"): voz(d)
    if q in("voz","sonido","todo"): sonido(d)
    if q in("video","todo"): video(d)
    if q=="une": une(d)
