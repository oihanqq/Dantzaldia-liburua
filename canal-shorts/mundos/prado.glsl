// El prado del gigante rosa. Nada se mueve menos tú. uA: x brazos, y grito, z crepúsculo · uB: mirada xy · uF: borde del prado (z, 0..1 si se ve)
#define LEJOS 220.
#define PASOS 150
#define NIEBLA0 40.
#define LUZ normalize(vec3(-.55,.62,.55))
#define LUZC mix(vec3(1.3,1.1,.85),vec3(1.2,.45,.60),uA.z)
#define AMB_A mix(vec3(.45,.80,1.1),vec3(.45,.20,.95),uA.z)
#define AMB_B mix(vec3(.75,.70,.45),vec3(.8,.15,.45),uA.z)
vec3 cielo(vec3 r){float y=r.y;vec3 c=mix(vec3(1.,.90,.55),vec3(.45,1.1,1.05),smoothstep(-.03,.20,y));c=mix(c,vec3(.12,.66,1.25),smoothstep(.15,.75,y));vec3 e=mix(vec3(1.,.40,.25),vec3(.60,.08,.62),smoothstep(-.03,.25,y));e=mix(e,vec3(.10,.02,.35),smoothstep(.2,.8,y));float n=fbm(vec3(r.xz/(abs(y)+.25)*1.3,2.)),k=smoothstep(.50,.62,n)*smoothstep(.02,.15,y);c=mix(c,vec3(1.4,1.33,1.38),k*.9);e=mix(e,vec3(1.,.35,.55),k*.6);return mix(c,e,uA.z);}
float al(vec2 g){return .9*sin(g.x*.10+1.)*sin(g.y*.08)*smoothstep(5.,22.,abs(g.x))+5.5*smoothstep(24.,75.,length(g*vec2(1.,.8))) -.0;}
float gF;vec3 gK;float gM;
vec2 flores(vec3 p){float C=2.3;vec2 g=floor(p.xz/C+.5);vec3 z=h3(vec3(g,4.));vec2 bb=C*.5-abs(p.xz-g*C);float bor=min(bb.x,bb.y)+.15+gBor;vec2 c=g*C+(z.xy-.5)*.8;if(z.z<.30||abs(c.x)<2.3||length(c-vec2(7.4,.5))<2.2)return vec2(bor,9.);float h=.55+.8*z.x;vec3 q=vec3(p.x-c.x,p.y-al(c),p.z-c.y);float d=cap(q,vec3(0,-.3,0),vec3(0,h,0),.05,.05);float m=5.;vec3 k=q-vec3(0,h,0);k.yz*=rot(-.6);float a=atan(k.z,k.x),l=length(k);float pe=elip(k,vec3(.36+.10*cos(a*5.),.10,.36+.10*cos(a*5.)));if(pe<d){d=pe;m=6.;}gF=z.y;gK=k;return d*.8<bor?vec2(d*.8,m):vec2(bor,9.);}
vec2 mapa(vec3 p){float h=p.y-al(p.xz);vec2 r=vec2(h*.85,1.);if(p.y<7.5&&length(p.xz)<72.){vec2 c=flores(p);if(c.x<r.x)r=c;}
 float g=length(p-vec3(0,6.5,0))-11.;if(g>1.)r=mas(r,g,2.);else{vec2 c=coloso(p/2.7,uA.x,uA.y);if(c.x*2.3<r.x){r=vec2(c.x*2.3,2.);gM=c.y;}}
 vec3 t=p-vec3(7.4,0,.5);float tr=length(t-vec3(0,6.,0))-9.;if(tr>1.)r=mas(r,tr,3.);else{float d=cap(t,vec3(0,-.5,0),vec3(.2,5.6,0),.75,.42);d=su(d,cap(t,vec3(.1,3.6,0),vec3(-1.7,5.8,.3),.30,.2),.3);r=mas(r,d,3.);float c=length(t-vec3(.2,7.7,0))-2.2;for(int i=0;i<7;i++){float a=float(i)*.9;vec3 o=vec3(cos(a)*1.9,sin(float(i)*2.4)*1.0,sin(a)*1.7);c=su(c,length(t-vec3(.2,7.6,0)-o)-1.15,.35);}c+=.12*sin(p.x*3.)*sin(p.y*3.)*sin(p.z*3.);r=mas(r,c*.8,4.);}
 return ponC(r,p);}
void piel(float m,vec3 p,inout vec3 N,vec3 r,inout vec3 a,inout vec3 em,inout float br){float fr=pow(1.-sat(-dot(N,r)),2.);
 if(m<1.5){float b=step(.5,fract(p.z*.125+.06*sin(p.x*.6)));a=mix(vec3(.10,.80,.62),vec3(.30,.95,.55),b);a=mix(a,vec3(.95,.98,.55),smoothstep(.45,.8,ruido(vec3(p.xz*.5,1.)))*.35);float ca=smoothstep(2.0,1.8,abs(p.x+.25*sin(p.z*.7)));a=mix(a,mix(vec3(1.,.80,.45),vec3(1.,.62,.42),step(.5,fract(p.z*.25))),ca);N=normalize(N+.12*(h3(floor(p*vec3(9.,1.,9.)))-.5));em=a*.08;br=.06;}
 else if(m<2.5){gN=.3;vec3 q=p/2.7;a=colColoso(gM,q,N,uA.y,uB.xy);em=a*.12+vec3(1.,.3,.6)*fr*.45;br=.35;}
 else if(m<3.5){a=mix(vec3(1.,.95,.92),vec3(1.,.30,.40),step(.5,fract(p.y*.55+atan(p.z-.5,p.x-7.4)*.32)));br=1.;}
 else if(m<4.5){a=mix(vec3(.35,.20,1.),vec3(.95,.45,1.),sat((p.y-5.5)*.22));a=mix(a,vec3(1.,.9,.4),smoothstep(.75,.82,ruido(p*2.3)));N=normalize(N+.25*(h3(floor(p*9.))-.5));em=a*.15+a*fr*.4;br=.1;}
 else if(m<5.5){a=vec3(.1,.7,.45);br=.2;}
 else{flores(p);a=iris(gF*3.+.02);a=mix(a,vec3(1.,.92,.25),smoothstep(.15,.12,length(gK)));em=a*.18;br=.3;}}
