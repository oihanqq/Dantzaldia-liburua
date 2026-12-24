// Lo que de verdad pasaba: vas subido en la lengua de un monstruo que camina hacia el gigante. uA: apertura 0..1, paso(rad), x brazos, grito · uB: z del monstruo
#define LEJOS 220.
#define PASOS 170
#define NIEBLA0 60.
#define LUZ normalize(vec3(-.35,.55,.70))
#define LUZC vec3(1.35,.72,.72)
#define AMB_A vec3(.55,.30,1.1)
#define AMB_B vec3(.85,.20,.45)
vec3 cielo(vec3 r){float y=r.y;vec3 c=mix(vec3(1.,.62,.25),vec3(1.,.20,.48),smoothstep(-.04,.22,y));c=mix(c,vec3(.25,.05,.62),smoothstep(.15,.7,y));float n=fbm(vec3(r.xz/(abs(y)+.25)*1.3,2.));return mix(c,vec3(1.,.55,.60),smoothstep(.50,.64,n)*smoothstep(.02,.15,y)*.8);}
float gM;vec3 gK;
vec2 bicho(vec3 q){float l=length(q-vec3(0,8.,-4.))-19.;if(l>2.)return vec2(l,2.);float ab=uA.x,bo=.35*abs(sin(uA.y));q.y-=bo;
 float d=elip(q-vec3(0,8.6,-4.5),vec3(11.5,9.4,11.));vec3 e=vec3(abs(q.x),q.yz);d=su(d,length(e-vec3(5.2,17.2,-.5))-2.7,1.6);d=su(d,cap(e,vec3(4.,17.,-7.),vec3(7.5,23.,-9.),1.5,.3),1.2);
 float f=uA.y+(q.x>0.?PI:0.);vec3 pi=vec3(7.,.9+1.8*max(0.,cos(f))-0.,1.5+3.2*sin(f));d=su(d,cap(e,vec3(6.5,5.,-3.),pi,3.0,2.0),1.4);d=su(d,elip(e-pi-vec3(0,-.2,1.6),vec3(2.6,1.4,3.2)),.7);
 float ho=mix(1.2,4.9,ab);float b=elip(q-vec3(0,7.4,5.5),vec3(8.6,ho,9.5));vec2 r=vec2(sr(d,b,.9),2.);if(-b>d-.12)r.y=3.;
 float le=elip(q-vec3(0,7.4-ho+.55,4.5),vec3(5.2,1.1,7.2));le=sr(le,length(vec2(q.x,q.y-(7.4-ho+2.1)))-.75,.4);r=mas(r,le,4.);
 float a=atan(q.x,q.z-1.);float n=.235,i=floor(a/n+.5);i=clamp(i,-5.,5.);float an=i*n;vec2 c=vec2(sin(an)*8.0,1.+cos(an)*5.0);float al=ho*sqrt(max(.05,1.-pow(c.x/8.6,2.)));vec3 t=q-vec3(c.x,7.4,c.y);float hh=1.7+.5*h1(i+9.);float su1=cap(t,vec3(0,al+.4,0),vec3(0,al-hh,.1),.78,.10),ba=cap(t,vec3(0,-al-.4,0),vec3(0,-al+hh*.85,.1),.78,.10);r=mas(r,min(su1,ba)*.8,5.);
 vec3 o=e-vec3(5.2,17.4,1.2);float oj=length(o)-1.75;r=mas(r,oj,6.);return r;}
vec2 mapa(vec3 p){float h=p.y-.6*sin(p.x*.13)*sin(p.z*.11)-6.*smoothstep(26.,70.,abs(p.x));vec2 r=vec2(h*.85,1.);vec2 c=bicho(p-vec3(0,0,uB.x));c.x*=.72;if(c.x<r.x)r=c;
 vec3 g=p-vec3(0,0,24.);g.xz*=rot(PI);float l=length(g-vec3(0,6.5,0))-11.;if(l>1.)r=mas(r,l,7.);else{vec2 k=coloso(g/2.7,uA.z,uA.w);if(k.x*2.3<r.x){r=vec2(k.x*2.3,7.);gM=k.y;}}return ponC(r,p);}
void piel(float m,vec3 p,inout vec3 N,vec3 r,inout vec3 a,inout vec3 em,inout float br){float fr=pow(1.-sat(-dot(N,r)),2.);vec3 q=p-vec3(0,.35*abs(sin(uA.y)),uB.x);
 if(m<1.5){a=mix(vec3(.10,.75,.62),vec3(.30,.90,.50),step(.5,fract(p.z*.125+.06*sin(p.x*.6))));float ca=smoothstep(2.,1.8,abs(p.x+.25*sin(p.z*.7)));a=mix(a,vec3(1.,.72,.42),ca);em=a*.08;br=.05;}
 else if(m<2.5){gN=.35;a=mix(vec3(.30,.05,.75),vec3(.55,.15,1.),sat(q.y*.06));vec3 k=q*.42,f=floor(k);vec3 z=h3(f);float s=length(fract(k)-.5-.3*(z-.5));a=mix(a,vec3(.10,.95,.85),smoothstep(.36,.31,s)*step(.5,z.y));N=normalize(N+.18*(h3(floor(p*4.))-.5));em=a*.12+vec3(1.,.2,.7)*fr*.6;br=.5;}
 else if(m<3.5){a=vec3(.70,.02,.22);em=vec3(.18,.0,.06);br=.9;}
 else if(m<4.5){a=mix(vec3(1.,.30,.50),vec3(1.,.55,.62),sat(ruido(p*3.)));em=a*.22;br=1.4;}
 else if(m<5.5){a=mix(vec3(1.,.85,.6),vec3(1.),.6);em=a*.18;br=1.5;}
 else if(m<6.5){vec3 o=vec3(q.x-sign(q.x)*5.2,q.y-17.4,q.z-1.2);vec2 k=o.xy-vec2(-sign(q.x)*.25,-.55);float l=length(k);a=vec3(1.,.95,.6);a=mix(a,vec3(1.,.25,.05),smoothstep(1.05,1.0,l)*step(0.,o.z));em=a*.35;float pu=smoothstep(.02,-.02,max(abs(k.x)*2.4,abs(k.y))-.75)*step(0.,o.z);a=mix(a,vec3(.02,0,.05),pu);em*=1.-pu;br=1.8;}
 else{vec3 g=p-vec3(0,0,24.);g.xz*=rot(PI);a=colColoso(gM,g/2.7,N,uA.w,vec2(0));em=a*.10+vec3(1.,.4,.6)*fr*.5;br=.3;}}
