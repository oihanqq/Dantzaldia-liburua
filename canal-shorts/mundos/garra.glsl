// Mundo de peluches con una garra que baja del cielo. uA: garra xyz, abierta · uB: cara gigante xyz escala · uE: x cielo->sala, y sonrisa(1)/pena(0), z cristal · uF: peluche suelto xyz escala · uG: salida xyz escala
#define LEJOS 190.
#define PASOS 150
#define NIEBLA0 26.
#define LUZ normalize(vec3(-.45,.8,.45))
#define LUZC mix(vec3(1.15,1.,.88),vec3(1.,.72,1.15),uE.x)
#define AMB_A mix(vec3(.55,.75,1.25),vec3(.75,.30,1.15),uE.x)
#define AMB_B mix(vec3(1.05,.42,.72),vec3(.15,.45,1.05),uE.x)
vec3 cielo(vec3 r){float y=r.y;vec3 d=mix(vec3(1.,.80,.42),vec3(1.,.38,.66),smoothstep(-.1,.16,y));d=mix(d,vec3(.42,.42,1.),smoothstep(.12,.5,y));d=mix(d,vec3(.05,.62,1.),smoothstep(.4,.95,y));
 float n=fbm(vec3(r.xz/(abs(y)+.3)*1.7,uT*.04));d=mix(d,vec3(1.35,1.22,1.3),smoothstep(.5,.66,n)*smoothstep(.02,.2,y)*.85);
 vec3 k=mix(vec3(.02,.12,.42),vec3(.26,.01,.42),smoothstep(-.3,.5,y));vec2 g=vec2(atan(r.x,-r.z)*7.,y*8.);
 for(int i=0;i<2;i++){vec2 q=g*(1.+float(i)*.7)+float(i)*3.7,f=floor(q);float z=h2(f+3.);float l=length(fract(q)-.5-.25*(vec2(h2(f),h2(f+9.))-.5));k+=iris(z+.1)*smoothstep(.16+.16*z,.10+.12*z,l)*(.35+.45*step(.4,fract(z*7.+uT*.6)))*step(.35,z)*(1.-gLiso);}
 return mix(d,k,uE.x);}
float oso(vec3 q,float f){float d=length(q)-1.;vec3 e=vec3(abs(q.x),q.yz);if(f<.35)d=su(d,length(e-vec3(.68,.80,0.))-.36,.12);else if(f<.7)d=su(d,cap(e,vec3(.38,.8,0.),vec3(.55,1.65,-.15),.24,.17),.14);else{d=su(d,cap(e,vec3(.55,.75,0.),vec3(.80,1.18,0.),.24,.06),.12);}
 d=su(d,elip(q-vec3(0,-.20,.92),vec3(.34,.25,.22)),.1);return d;}
vec3 osoCol(vec3 q,float f){vec3 a=iris(f*3.7+.05);a=mix(a,vec3(1.),.10);vec2 k=q.xy;if(q.z>.2){a=mix(a,vec3(1.,.95,.9),smoothstep(.36,.32,length((k-vec2(0,-.2))*vec2(1.,1.3))));vec2 e=vec2(abs(k.x)-.40,k.y-.16);a=mix(a,vec3(.04,.02,.1),smoothstep(.15,.12,length(e)));a+=1.2*smoothstep(.06,.03,length(e-vec2(.04,.05)));a=mix(a,vec3(.25,.03,.15),smoothstep(.09,.07,length((k-vec2(0,-.10))*vec2(.8,1.2))));a=mix(a,vec3(1.,.3,.5),.55*smoothstep(.17,.06,length(vec2(abs(k.x)-.66,k.y+.12))));}return a;}
void celda(vec3 p,out vec3 q,out float f,out float R,out float bor){vec2 g=floor(p.xz/4.+.5);vec3 z=h3(vec3(g,7.));R=1.45+.45*z.x;vec2 c=g*4.+(z.yz-.5)*.7;float alt=.9*sin(g.x*.8)*sin(g.y*.7)+1.1*z.z+2.6*smoothstep(9.,34.,length(c-vec2(0,-4.)));
 q=p-vec3(c.x,alt-1.3+.10*sin(uT*3.+z.x*20.),c.y);vec2 b=2.-abs(p.xz-g*4.);bor=min(b.x,b.y)+.16+gBor;float an=atan(uOjo.x-c.x,uOjo.z-c.y)+(z.y-.5)*.7;q.xz*=rot(-an);q.yz*=rot(-.25-.5*uE.w);q/=R;f=z.x;}
float gF,gR;
float garra(vec3 p){vec3 q=p-uA.xyz;float ca=length(q.xz)-.16-.05*sin(q.y*9.);ca=max(ca,-q.y);float l=length(q-vec3(0,-2.5,0))-5.8;if(l>1.5)return min(l,ca);
 float d=min(ca,caja(q-vec3(0,.6,0),vec3(1.05,.65,1.05),.4));d=min(d,toro(q-vec3(0,.05,0),1.12,.22));float a=atan(q.z,q.x)+.52,s=PI*2./3.,n=(floor(a/s)+.5)*s-.52;vec3 t=q;t.xz*=rot(-n);float o=uA.w;
 vec3 c=vec3(1.75+1.75*o,-2.3+.45*o,0),e=vec3(.45+2.7*o,-4.9+.35*o,0);float b=cap(t,vec3(.55,0,0),c,.36,.38);b=su(b,cap(t,c,e,.38,.17),.12);b=su(b,elip(t-e,vec3(.30,.22,.55)),.2);return min(d,b);}
float gigante(vec3 p){vec3 q=(p-uB.xyz)/uB.w;float l=length(q)-2.;if(l>.6)return l*uB.w;
 float d=elip(q,vec3(1.18,1.05,.95));vec3 e=vec3(abs(q.x),q.yz);d=su(d,length(e-vec3(1.12,-.05,-.1))-.27,.12);d=su(d,elip(q-vec3(0,-.13,.95),vec3(.15,.12,.13)),.08);
 float pe=cap(q,vec3(.0,.95,.1),vec3(.35,1.5,.15),.30,.08);pe=su(pe,cap(q,vec3(-.1,.9,.1),vec3(-.45,1.35,.1),.30,.08),.15);pe=su(pe,elip(q-vec3(0,.62,-.22),vec3(1.16,.62,.92)),.2);gT=pe<d?1.:0.;d=min(d,pe);
 vec3 h=e-vec3(1.25,-.95,1.05);float m=elip(h,vec3(.30,.32,.14));for(int i=0;i<4;i++){float a=1.15-float(i)*.42;m=su(m,cap(h,vec3(0),vec3(cos(a+.5)*.52,sin(a+.5)*.52,0.),.12,.105),.06);}if(m<d){d=m;gT=2.;}
 return d*uB.w*.8;}
vec2 mapa(vec3 p){vec2 r=vec2(1e3,0.);
 if(p.y>9.)r=vec2(p.y-7.5,1.);else{vec3 q;float f,R,b;celda(p,q,f,R,b);float d=oso(q,f)*R*.85;r=vec2(min(min(d,b),p.y+3.5),1.);}
 r=mas(r,garra(p),2.);if(uB.w>0.)r=mas(r,gigante(p),3.);
 if(uF.w>0.){vec3 q=(p-uF.xyz)/uF.w;float l=length(q)-2.1;if(l>.5)r=mas(r,l*uF.w,4.);else{q.xy*=rot(.35*sin(uT*4.));r=mas(r,oso(q,.2)*uF.w*.85,4.);}}
 if(uG.w>0.){vec3 q=p-uG.xyz;r=mas(r,min(toro(q,uG.w,.42),toro(q+vec3(0,1.1,0),uG.w*1.02,.22)),5.);float y=mod(uT*4.,3.);vec3 k=q-vec3(0,7.5+1.2*sin(uT*5.),0);k.x=abs(k.x);float fl=cap(k,vec3(0,-1.7,0),vec3(1.7,.1,0),.38,.38);fl=min(fl,cap(k,vec3(0,-1.5,0),vec3(0,2.2,0),.38,.38));r=mas(r,fl,5.);}
 return ponC(r,p);}
void piel(float m,vec3 p,inout vec3 N,vec3 r,inout vec3 a,inout vec3 em,inout float br){float fr=pow(1.-sat(-dot(N,r)),2.);
 if(m<1.5){vec3 q;float f,R,b;celda(p,q,f,R,b);a=osoCol(q,f);N=normalize(N+.22*(h3(floor(p*22.))-.5));em=a*fr*.45+a*.07;br=.10;}
 else if(m<2.5){vec3 q=p-uA.xyz;if(q.y>-.25&&q.y<.35&&length(q.xz)>.95){a=vec3(1.,.08,.25);em=a*(.7+.5*step(0.,sin(atan(q.z,q.x)*8.+uT*9.)));br=1.;}else{a=vec3(.92,.90,1.);br=3.;}}
 else if(m<3.5){gN=.15;gigante(p);vec3 q=(p-uB.xyz)/uB.w;if(gT>.5&&gT<1.5){a=mix(vec3(.10,.55,1.),vec3(.55,.15,1.),sat(q.y*.6));em=a*.25;br=1.;}else{a=mix(vec3(1.,.50,.42),vec3(1.,.70,.55),sat(q.y+.5));em=a*.20+vec3(1.,.2,.5)*fr*.35;br=.5;
   if(gT<.5&&q.z>.2){vec2 k=q.xy;vec2 e=vec2(abs(k.x)-.43,k.y-.12);float o=length(e*vec2(1.,.82));a=mix(a,vec3(1.),smoothstep(.31,.295,o));em*=smoothstep(.27,.31,o);vec2 v=e-vec2(-.0-.02*sign(k.x)*0.,-.04);float i=length(v*vec2(1.,.86));a=mix(a,mix(vec3(.05,.75,1.),vec3(.45,.05,1.),sat(-v.y*3.+.5)),smoothstep(.235,.22,i));a=mix(a,vec3(.02,.0,.06),smoothstep(.135,.12,i));em+=1.5*smoothstep(.085,.06,length(v-vec2(.07,.10)))+.9*smoothstep(.045,.03,length(v-vec2(-.08,-.09)));
    a=mix(a,vec3(1.,.22,.35),.6*smoothstep(.24,.05,length(vec2(abs(k.x)-.72,k.y+.22))));float bo;if(uE.y>.5){vec2 b=k-vec2(0,-.42);bo=smoothstep(.02,0.,max(length(b*vec2(.75,1.))-.24,b.y-.02));a=mix(a,mix(vec3(.45,.0,.12),vec3(1.,.35,.45),smoothstep(-.10,-.2,b.y)),bo);a=mix(a,vec3(1.),bo*smoothstep(-.055,-.045,b.y));}else{bo=smoothstep(.045,.02,abs(length(k-vec2(0,-.72))-.22))*step(-.62,k.y);a=mix(a,vec3(.35,.0,.1),bo);vec2 l=e-vec2(.10,-.42-.25*fract(uT*.8));float g=smoothstep(.07,.05,length(l*vec2(1.,.7)));a=mix(a,vec3(.4,.85,1.),g);em+=g*.5;}em*=1.-.8*bo;}}}
 else if(m<4.5){vec3 q=(p-uF.xyz)/uF.w;q.xy*=rot(.35*sin(uT*4.));a=osoCol(q,.27);em=a*fr*.4+a*.1;br=.12;}
 else{a=vec3(.5,1.,.25);em=mix(vec3(.2,1.6,.4),vec3(1.7,1.5,.1),.5+.5*sin(uT*9.+p.y));}}
