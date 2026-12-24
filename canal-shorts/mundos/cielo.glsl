#ifdef MONSTRUO
#define LEJOS 330.
#else
#define LEJOS 130.
#endif
uniform vec3 uJ;uniform float uBx,uOp; // ballena: desplazamiento x, párpado
// uA: x noche, y boca abierta, z altura ballena, w brillo dentro · uB: sol xyz radio · uC: Chispa xyz escala · uD: hielo, giro ballena, giro Chispa, estela
vec3 LUZ=normalize(vec3(-.45,.75,.5));
vec3 cielo(vec3 r){float y=r.y;float n=uA.x;
 vec3 d=mix(vec3(1.,.62,.22),vec3(1.,.16,.52),smoothstep(-.12,.2,y));d=mix(d,vec3(.52,.10,.98),smoothstep(.12,.52,y));d=mix(d,vec3(.08,.10,.86),smoothstep(.45,.95,y));
 vec3 k=mix(vec3(.02,.55,.75),vec3(.10,.12,.62),smoothstep(-.12,.22,y));k=mix(k,vec3(.05,.01,.24),smoothstep(.15,.8,y));
 float au=pow(sat(1.-abs(y-.33-.10*sin(r.x*5.+uT*.5)-.05*sin(r.x*13.))*5.),2.);k+=au*mix(vec3(.0,.9,.75),vec3(.9,.1,.9),sat(r.x+.5))*.55;
 vec3 c=mix(d,k,n);
 // cintas de nubes altas
 float f=fbm(vec3(r.xz/(abs(y)+.25)*2.2,uT*.05));c+=mix(vec3(1.,.35,.5),vec3(.1,.3,.7),n)*smoothstep(.55,.8,f)*.35*smoothstep(.02,.2,y);
 // planeta de caramelo con anillo
 vec3 pc=normalize(vec3(-.42,.60,-1.));float a=dot(r,pc);vec3 px=normalize(cross(pc,vec3(.35,1.,0.))),py=cross(px,pc);vec2 q=vec2(dot(r,px),dot(r,py))/a;
 if(a>0.){float R=length(q)/.17;if(R<1.){vec3 no=vec3(q/.17,sqrt(1.-R*R));float b=no.y*5.+.5*sin(no.x*4.+uT*.2);vec3 pl=iris(b*.16+.05);pl*=.35+.9*sat(dot(no,normalize(vec3(-.5,.4,.6))));c=mix(c,pl,.92*smoothstep(1.,.97,R)*mix(1.,.75,n));}
  float g=length(q*vec2(1.,4.2))/.17;float an=smoothstep(1.35,1.45,g)*smoothstep(2.15,2.05,g)*(.6+.4*sin(g*42.));if(!(R<1.&&q.y>0.))c=mix(c,mix(vec3(1.,.9,.5),vec3(.4,.95,1.),sat(g-1.4)),an*.8);}
 vec3 g=floor(r*130.);vec3 z=h3(g);float st=step(.9965,z.x)*smoothstep(.55,.1,length(fract(r*130.)-.5));c+=st*(.4+.6*sin(uT*4.+z.y*40.))*vec3(1.6)*mix(.25,1.,n)*smoothstep(.1,.35,y);
 return c;}
float nubes(vec3 p){float b=p.y+1.6;if(b>5.5)return b-4.2;float d=p.y+3.4;vec2 g=floor(p.xz/4.6-.5);
 for(int i=0;i<4;i++){vec2 o=g+vec2(i&1,i>>1);vec2 h=vec2(h2(o),h2(o+31.7));vec3 c=vec3((o.x+.5+.5*(h.x-.5))*4.6,-3.1+1.5*h.y+.35*sin(uT*.7+h.x*6.),(o.y+.5+.5*(h.y-.5))*4.6);d=su(d,length(p-c)-1.7-1.1*h.x,1.3);}
 d-=.22*sin(p.x*1.9+uT*.3)*sin(p.y*2.1)*sin(p.z*1.8);if(uD.x>0.)d-=uD.x*.16*abs(sin(p.x*3.1)*sin(p.z*2.7+p.y*3.));return d*.82;}
vec3 aBallena(vec3 p){p-=vec3(uBx,uA.z,-17.);p.xz*=rot(uD.y);p.z+=.021*(p.y-15.)*(p.y-15.)-1.5;p.x-=.5*sin(p.y*.13-uT*.9);p.z-=.7*sin(p.y*.12+.6-uT*.8);return p;}
float gB;                                                             // material: 1 cuerpo, 2 garganta, 3 ojo
float ballena(vec3 w){vec3 p=aBallena(w);float cs=cap(p,vec3(0,-3,0),vec3(0,32,0),7.,8.);if(cs>8.)return cs-5.5;
 float ab=uA.y;vec3 e=vec3(abs(p.x),p.yz);
 float d=elip(p-vec3(0,18.5,0),vec3(5.6,12.,5.4));d=su(d,cap(p,vec3(0,12,-.3),vec3(0,-1,-.6),3.9,.8),3.4);
 d=su(d,elip(p-vec3(0,26.,-1.0-1.2*ab),vec3(4.5,8.6,3.6)),1.6);                    // morro
 d=su(d,elip(p-vec3(0,25.,1.8+1.9*ab),vec3(5.0,8.0,3.9)),1.4);                     // mandíbula
 vec3 f=e-vec3(2.9,-2.6,-.6);f.xy*=rot(-.55);d=su(d,elip(f,vec3(4.4,1.45,.55)),1.1);
 vec3 a=e-vec3(7.6,15.5,1.6);a.xy*=rot(.85+.16*sin(uT*1.6));d=su(d,elip(a,vec3(5.4,1.6,.6)),1.4);
 d=su(d,elip(p-vec3(0,9.,-4.0),vec3(.5,2.6,1.7)),.9);
 float sf=smoothstep(1.2,3.6,p.z)*smoothstep(8.,13.,p.y)*smoothstep(5.6,4.6,e.x);d-=.15*sf*sin(p.x*5.2);
 gB=1.;
 float an=.06+.50*ab;vec2 q=vec2(p.z-.55-.25*ab,p.y-21.8);float we=abs(q.x)*cos(an)-q.y*sin(an);     // boca: cuña
 float ga=elip(p-vec3(0,24.5,.5),vec3(3.9*ab+.1,8.*ab+.1,3.*ab+.1));we=min(we,ga);
 float n=sr(d,we,.5);if(n>d+.015&&we<.35)gB=2.;d=n;
 float o=length(e-vec3(4.55,20.6,-1.6))-1.05;if(o<d){d=o;gB=3.;}
 float pa=length(e-vec3(4.5,20.95,-1.75))-1.17;pa=max(pa,-(p.y-20.9-.35*sin(uT*.8)*0.-(uOp)));if(pa<d){d=pa;gB=1.;}
 return d*.78;}
float gC,jT;vec3 qE;
// medusas de cristal que flotan
float medusa(vec3 p,float f){p.y-=.5*sin(uT*1.1+f);float l=length(p-vec3(0,-1.5,0))-4.6;if(l>1.)return l;float pu=1.+.10*sin(uT*2.4+f);vec3 q=p/vec3(pu,1./pu,pu);float d=max(abs(length(q*vec3(1.,1.15,1.))-1.7)-.10,-q.y-.25);
 float a=atan(p.z,p.x),n=floor(a/(PI/3.)+.5)*PI/3.;vec3 t=p;t.xz*=rot(-n);t.x-=1.05+.25*sin(p.y*1.5+uT*2.5+f);t.z-=.18*sin(p.y*2.+uT*2.+n);d=su(d,max(length(t.xz)-.13*(1.+p.y*.16),max(p.y,-p.y-5.)),.25);d=min(d,length(q-vec3(0,.25,0))-.55);return d*.7;}
#ifdef MONSTRUO
uniform vec4 uM; // xyz radio de la boca
uniform float uCierra;
vec2 monstruo(vec3 w){vec3 p=w-uM.xyz;float R=uM.w,cu=length(p*vec3(1.,.92,1.)+vec3(0,0,R*1.1))-R*2.05;if(cu>R*.6)return vec2(cu-R*.35,6.);
 float ap=R*(1.-uCierra);vec3 b=p;float rr=length(b.xy);float d=cu-.05*R*sin(atan(b.y,b.x)*9.+rr*.4)*smoothstep(R*.9,R*1.6,rr)-.02*R*sin(rr*2.2);
 d=sr(d,max(rr-ap+(-b.z)*.18,-b.z-R*2.4),R*.10);
 float L=length(vec2(rr-ap,b.z-R*.62*sqrt(max(0.,1.)) ))-R*.13;vec2 o=vec2(d,6.);
 float a=atan(b.y,b.x);for(int k=0;k<2;k++){float N=k==0?22.:16.,s=PI*2./N,id=floor(a/s+.5*float(k)),an=(id+.5-.5*float(k))*s;vec3 q=b;q.xy*=rot(-an);float lg=R*(k==0?.42:.55)*(.75+.5*h1(id+float(k)*50.));q-=vec3(ap+R*.05,0.,R*(k==0?.72:.35));float x=-q.x/lg;q.z-=x*x*R*.10;float te=max(length(q.yz)-R*.085*(1.-x)*1.1,max(q.x-R*.1,-q.x-lg))*.75;if(te<o.x)o=vec2(te,7.);}
 {float s=PI*2./11.,id=floor(a/s),an=(id+.5)*s;vec3 q=b;q.xy*=rot(-an);float z=h1(id+3.);q-=vec3(R*(1.42+.16*z),0.,R*.36);float r=R*(.12+.10*z),e=length(q)-r;if(e<o.x){o=vec2(e,8.);q=q/r;q.xy*=rot(an);qE=q;}}
 o.x*=.8;return o;}
#endif
vec2 mapa(vec3 p){vec2 r=vec2(nubes(p),1.);float d;
#ifdef MONSTRUO
 vec2 mo=monstruo(p);if(mo.x<r.x)r=mo;
#else
 d=ballena(p);if(d<r.x)r=vec2(d,2.);
#endif
 for(int i=0;i<4;i++){float f=float(i);vec3 c=vec3(i==0?-9.:i==1?10.:i==2?-15.:17.,i==0?9.:i==1?15.:i==2?20.:7.,i==0?-8.:i==1?-26.:i==2?-34.:-14.)+uJ;float k=1.+.5*h1(f);d=medusa((p-c)/k,f*2.)*k;if(d<r.x){r=vec2(d,5.);jT=f*.23+.1;}}
 if(uB.w>0.){float s=length(p-uB.xyz)-uB.w-.10*sin(p.x*2.+uT*3.)*sin(p.y*2.2-uT*2.);if(s<r.x)r=vec2(s,3.);}
 vec3 q=(p-uC.xyz)/uC.w;float l=length(q)-3.8;if(l<0.||l*uC.w<r.x){if(l>1.)r=l*uC.w<r.x?vec2(l*uC.w+.5,4.):r;else{q.xz*=rot(uD.z);vec2 c=chispa(q,uT);if(c.x*uC.w<r.x){r=vec2(c.x*uC.w*.85,4.);gC=c.y;}}}
 return r;}
vec3 normal(vec3 p,float s){vec2 e=vec2(1,-1)*.0012*max(s,3.);return normalize(e.xyy*mapa(p+e.xyy).x+e.yyx*mapa(p+e.yyx).x+e.yxy*mapa(p+e.yxy).x+e.xxx*mapa(p+e.xxx).x);}
void main(){vec2 u=(gl_FragCoord.xy*2.-uR)/uR.y;mat3 M=mira(uOjo,uMira,uGiro);vec3 r=normalize(M*vec3(u,uLente)),o=uOjo;
 float s=.05,cerca=1e9;vec2 h;bool ok=false;for(int i=0;i<130;i++){h=mapa(o+r*s);if(h.x<.0008*s){ok=true;break;}s+=h.x;if(s>LEJOS)break;}
 vec3 bg=cielo(r),c=bg;float n=uA.x;vec3 Ls=uB.xyz;
 vec3 luzC=mix(vec3(1.05,.85,.72),vec3(.35,.5,1.1),n);
 if(ok){vec3 p=o+r*s,N=normal(p,s);float mat=h.y;mapa(p);float gb=0.,gc=gC;
  vec3 V=-r;float fr=pow(1.-sat(dot(N,V)),3.);float ao=sat(mapa(p+N*.7).x/.6)*.55+.45*sat(mapa(p+N*2.2).x/1.8);
  float df=sat(dot(N,LUZ)*.6+.4);vec3 HH=normalize(LUZ+V);float sp=pow(sat(dot(N,HH)),60.);
  vec3 a,em=vec3(0);
  if(mat<1.5){float y=sat((p.y+3.6)/3.6);a=mix(vec3(.42,.05,1.),vec3(1.,.16,.62),smoothstep(0.,.75,y));a=mix(a,vec3(1.,.70,.30),smoothstep(.62,1.15,y+N.y*.25));a=mix(a,vec3(.05,.85,1.),.75*smoothstep(.50,.72,ruido(vec3(p.xz*.10,3.))));vec3 a2=mix(vec3(.10,.14,.75),vec3(.12,.72,.95),y);a2=mix(a2,vec3(.75,.55,1.),.5*smoothstep(.6,1.1,y));a=mix(a,a2,n);
   if(uD.x>0.){a=mix(a,mix(vec3(.15,.75,1.),vec3(.95,1.,1.),y),uD.x*.8);sp*=.25+.9*uD.x;}else sp*=.25;}
  
#ifndef MONSTRUO
  else if(mat<2.5){ballena(p);gb=gB;vec3 q=aBallena(p);
   if(gb<1.5){float ba=smoothstep(.2,2.2,q.z-.35+.25*sin(q.y*.6)+.8*smoothstep(12.,2.,q.y)*-1.);vec3 es=mix(vec3(.02,.22,.95),vec3(0.,.85,.95),sat(q.y/30.+.25*sin(q.x)));vec3 vi=mix(vec3(1.,.28,.66),vec3(1.,.72,.42),.5+.5*sin(q.x*5.2+1.57));a=mix(es,vi,ba);
    // lunares que laten: constelaciones en la piel
    vec3 g=q*.85;vec3 id=floor(g),z=h3(id);float l=length(fract(g)-.5-.25*(z-.5));float lu=smoothstep(.30*z.x+.06,.02,l)*(1.-ba)*step(.35,z.y);vec3 lc=iris(z.z+q.y*.02);em+=lu*lc*(1.1+1.2*n)*(.7+.5*sin(uT*3.-q.y*.6));
    float gl=uA.w*exp(-.045*dot(q-vec3(0,uB.x,0),q-vec3(0,uB.x,0)));em+=gl*vec3(1.6,.55,.10)*(.45+.55*sat(dot(N,V)));}
   else if(gb<2.5){a=mix(vec3(1.,.10,.45),vec3(1.,.55,.15),.5+.5*sin(q.y*3.));em+=a*.45+uA.w*mix(vec3(1.,.12,.02),vec3(1.2,.75,.12),smoothstep(26.,10.,q.y))*.55*(.75+.25*sin(q.y*2.-uT*7.));}
   else{vec3 e=normalize(vec3(abs(q.x),q.yz)-vec3(4.55,20.6,-1.6));float l=length(e.yz-vec2(.15,.25));a=mix(vec3(.02,.0,.10),mix(vec3(1.,.75,.1),vec3(1.,.2,.5),smoothstep(.5,.85,l)),smoothstep(.42,.47,l));a=mix(a,vec3(1.),smoothstep(.85,.92,l));em+=vec3(1.6)*smoothstep(.2,.13,length(e.yz-vec2(.36,.05)));sp*=2.;}}
#endif
  else if(mat<3.5){vec3 q=(p-Ls)/uB.w;float f=fbm(q*2.3+vec3(0,uT*.35,0));vec3 b=mix(vec3(1.,.30,.04),vec3(1.,.88,.25),smoothstep(.25,.7,f));a=b;em=b*b*.50+pow(fr,.5)*vec3(1.,.25,.08);
   // cara dormida del sol
   vec2 k=q.xy;if(q.z>0.){float oj=smoothstep(.045,.02,abs(length(vec2(abs(k.x)-.36,k.y-.10))-.15))*step(k.y,.08);float bo=smoothstep(.04,.015,abs(length(k-vec2(0,-.13))-.13))*step(k.y,-.17);em*=1.-.85*max(oj,bo);em+=vec3(.9,.1,.2)*smoothstep(.16,.03,length(vec2(abs(k.x)-.58,k.y+.10)))*.6;}}
  
#ifdef MONSTRUO
  else if(mat>5.5&&mat<8.5){a=mat<6.5?mix(vec3(.05,.0,.13),vec3(.20,.0,.32),.5+.5*sin(p.y*.4)):mat<7.5?vec3(1.,.93,.85):vec3(1.,.1,.3);if(mat>7.5){vec3 e=qE;float sl=smoothstep(.10,.16,abs(e.x)+.18*abs(e.y));a=mix(vec3(0),mix(vec3(1.,.9,.1),vec3(1.,.05,.35),sat(length(e.xy)*1.3)),sl);em=a*1.5;}else if(mat>6.5)em=a*.25;else{em=vec3(1.,.05,.45)*pow(fr,1.5)*.9;float dd=length((p-uM.xyz).xy)/uM.w;float an=atan(p.y-uM.y,p.x-uM.x);if(dd<1.02){float sp2=.5+.5*sin(an*5.+log(dd+.02)*9.+uT*4.);em=mix(vec3(1.4,.02,.35),vec3(.35,.0,1.3),sp2)*pow(sp2,1.5)*smoothstep(.12,.95,dd)*1.2;a*=.25;}else em+=vec3(.9,.0,.6)*exp(-(dd-1.)*7.)*.5;}}
#endif
  else if(mat>4.5&&mat<5.5){a=iris(jT+.15*N.y);em=a*(.35+.8*pow(fr,.7))+iris(jT+.4)*.25*sat(-N.y);}
  else{vec3 q=(p-uC.xyz)/uC.w;q.xz*=rot(uD.z);a=colChispa(gc,q,N,uT,1.);em=a*.28;}
  vec3 amb=mix(mix(vec3(.85,.16,.55),vec3(.35,.30,1.05),N.y*.5+.5),mix(vec3(.05,.30,.55),vec3(.18,.10,.65),N.y*.5+.5),n);
  c=a*(luzC*df*1.05*(.45+.55*ao)+amb*(.35+.35*ao));
  if(uB.w>0.&&mat!=3.){vec3 D=Ls-p;float l=length(D);c+=a*(mat<2.5&&gb>1.5?.25:1.)*vec3(1.6,.75,.25)*sat(dot(N,D/l)*.6+.4)*22./(14.+l*l)*uB.w*.45;}
  if(uA.w>0.&&mat<1.5){vec3 D=vec3(0.,uA.z+uB.x,-17.)-p;float l=length(D);c+=a*vec3(1.5,.5,.1)*uA.w*sat(dot(N,D/l)*.5+.5)*60./(40.+l*l);}
  c+=nacar(dot(N,V)+.12*N.y,uT*.05)*fr*mix(.55,.6,n)*(mat<1.5?.30:1.);
  c+=sp*vec3(1.5)*ao;c+=em;
  float nb=1.-exp(-max(s-22.,0.)*.018);if(mat>2.5&&mat<3.5)nb*=.3;if(mat>1.5&&mat<2.5)nb*=.45;if(mat>5.5)nb*=.18;c=mix(c,cielo(normalize(vec3(r.x,.03+.12*sat(r.y),r.z))),nb);
 }
 // halo del sol
 if(uB.w>0.){vec3 D=Ls-o;float k=dot(D,r);if(k>0.&&(!ok||k<s+uB.w+3.)){float l=length(D-r*k)/uB.w;float ra=.75+.25*sin(atan(dot(D-r*k,M[1]),dot(D-r*k,M[0]))*14.+uT*1.5);c+=vec3(1.4,.62,.18)*(.10+.90*smoothstep(.90,1.06,l))*(.55*exp(-max(l-1.,0.)*1.6)+.24*ra*exp(-max(l-1.,0.)*.55));}}
 // polvo brillante cerca de cámara
 for(int i=0;i<16;i++){float f=float(i);vec3 q=uC.xyz+vec3((h1(f)-.5)*13.,(h1(f+9.)-.35)*11.+sin(uT+f)*.4,(h1(f+5.)-.6)*12.);q.y+=mod(uT*.6+f,2.)-1.;float k=dot(q-o,r);if(k>.6&&k<s){float l=length(q-o-r*k);c+=iris(f*.17)*.0022/(l*l+.0022)*.55;}}
 sale=vec4(max(c,0.),1.);}
