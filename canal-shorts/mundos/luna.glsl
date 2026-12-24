// La luna es un huevo. uA: luna xyz escala · uB: grieta 0..1, ojo mira x, abre 0..1, sale el pollo 0..1 · uE: temblor, pico, luz de alba, 0 · uG: grieta del suelo (ancho, z, luz, ojo abre)
#define LEJOS 260.
#define PASOS 150
#define NIEBLA0 35.
#define LUZ normalize(vec3(.35,.62,-.55)+vec3(0,.1,.9)*uE.z)
#define LUZC mix(vec3(.80,.62,1.35),vec3(1.25,.85,.75),uE.z)
#define AMB_A vec3(.45,.28,1.15)
#define AMB_B vec3(1.,.22,.60)
vec3 cielo(vec3 r){float y=r.y;vec3 c=mix(vec3(1.,.26,.58),vec3(.40,.07,.72),smoothstep(-.04,.26,y));c=mix(c,vec3(.05,.03,.36),smoothstep(.2,.8,y));c=mix(c,mix(vec3(1.,.70,.35),vec3(.45,.35,1.),smoothstep(-.05,.6,y)),uE.z*.55);vec3 q=normalize(r)*26.,f=floor(q);vec3 z=h3(f);float s=length(fract(q)-.5-.6*(z-.5)*.6);c+=iris(z.x)*smoothstep(.10,.0,s)*step(.72,z.y)*(.6+.8*sin(uT*3.+z.z*40.))*smoothstep(.02,.2,y)*1.5;
 float n=fbm(vec3(r.xz/(abs(y)+.25)*1.4,uT*.03));c=mix(c,vec3(1.,.45,.78),smoothstep(.52,.72,n)*smoothstep(.0,.12,y)*.42);vec3 m=normalize(uA.xyz-uOjo);c+=vec3(1.,.82,.55)*pow(sat(dot(r,m)),14.)*.38;return c;}
float zig(float a){return .13*(abs(fract(a*1.75)-.5)*4.-1.)+.05*(abs(fract(a*4.3+.2)-.5)*4.-1.);}
float gL;vec3 gP;
float huevo(vec3 q){float d=elip(q,vec3(1.,1.16-.06*0.,1.))*1.;vec3 z=normalize(q);float cr=0.;for(int i=0;i<7;i++){vec3 c=normalize(h3(vec3(i,2.,5.))-.5);float l=length(z-c)/(.20+.16*h1(float(i)+3.));cr+=-.05*smoothstep(1.,.55,l)+.025*exp(-pow((l-1.)/.16,2.));}return d-cr;}
vec2 luna(vec3 p){vec3 q=(p-uA.xyz)/uA.w;float l=length(q)-3.4;if(l>.6)return vec2(l*uA.w,2.);q.xy*=rot(.10*sin(uT*31.)*uE.x);vec2 r=vec2(1e3,2.);float ab=uB.z,zz=zig(atan(q.x,q.z)*1.);
 // agujero por el que asoma el ojo
 vec2 h=(q.xy-vec2(.05,.10));float an=atan(h.y,h.x);float R=uB.x*(.50+.06*(abs(fract(an*1.114)-.5)*4.-1.)+.05*(abs(fract(an*1.91+.3)-.5)*4.-1.));float ho=q.z>0.?length(h)-R:1.;
 vec3 a=q;float de=huevo(a);float ca=abs(de+.035)-.035;float ba=max(ca,q.y-.05-zz);if(ab<.99&&ab<=0.){float t=max(ca,-ho);r=vec2(t,2.);}else{r=vec2(max(ba,-ho*0.-1.*1e3),2.);r.x=max(ca,q.y-.05-zz);vec3 u=q-vec3(.9*ab,2.4*ab,-.5*ab);u.xy*=rot(-.9*ab);float zu=zig(atan(u.x,u.z));float t=max(abs(huevo(u)+.035)-.035,-(u.y-.05-zu));r.x=min(r.x,t);}
 vec3 k=q-vec3(0,mix(-.35,.62,uB.w),0);k/=.80;k.y-=.35*uB.w;k.yz*=rot(-.42*uB.w);k.y+=.35*uB.w;k.xy*=rot(.12*sin(uT*3.)*uB.w);if(ab<=0.){float o=length(q-vec3(0,0,.08))-.86;r=mas(r,o,3.);}else{vec2 c=pollo(k,.5+.5*sin(uT*14.),uE.y);gP=k;c.x*=.8;if(q.y<.25-.3*uB.w||uB.z<.25)c.x=max(c.x,de+.045);if(c.x<r.x){r=vec2(c.x,4.);gL=c.y;}}
 return vec2(r.x*uA.w*.8,r.y);}
float tierra(vec2 g){return 1.4*sin(g.x*.09)*sin(g.y*.07+1.)-3.;}
float gH;vec3 gK;
vec2 casas(vec3 p){vec2 g=floor(p.xz/7.+.5);vec3 z=h3(vec3(g,9.));vec2 bb=3.5-abs(p.xz-g*7.);float bor=min(bb.x,bb.y)+.3+gBor;if(z.z<.22||abs(g.x*7.)<4.||(uG.x>0.&&abs(g.x*7.-0.)<4.))return vec2(bor,9.);vec2 c=g*7.+(z.xy-.5)*1.2;float al=1.6+2.4*z.x;vec3 q=vec3(p.x-c.x,p.y-tierra(c),p.z-c.y);q.xz*=rot((z.y-.5)*1.2);q.x+=.12*sin(q.y*1.3+z.x*9.)*q.y*.4;gK=q;float w=1.25+.35*z.y;
 float d=z.x>.5?length(q.xz)-w*(.85+.12*cos(q.y*.8)):caja(q-vec3(0,al*.5,0),vec3(w,al*.5+1.,w),.35);d=max(d,abs(q.y-al*.5)-al*.5-.5);vec3 t=q-vec3(0,al+.4,0);float te=max((length(t.xz)*.75+t.y*.62)-w*1.05,-t.y);te=min(te,length(t-vec3(0,w*1.72,0))-.24);gH=z.y+z.x*3.;float m=9.;if(d<te){m=5.;}else{d=te;m=6.;}d*=.75;return d<bor?vec2(d,m):vec2(bor,9.);}
float raja(vec3 p){float w=uG.x*smoothstep(26.,4.,abs(p.z-uG.y));return abs(p.x-1.3*(abs(fract(p.z*.16)-.5)*4.-1.)*.8-.4*(abs(fract(p.z*.47)-.5)*4.-1.))-w;}
vec2 mapa(vec3 p){vec2 r=luna(p);float s=p.y-tierra(p.xz);if(uG.x>0.){s=max(s,-max(raja(p)*.6,-(p.y+13.)));r=mas(r,length(p-vec3(0,-17.5,uG.y))-11.5,8.);}r=mas(r,s*.8,1.);
 if(p.y<9.){vec2 c=casas(p);if(c.x<r.x)r=c;}else r.x=min(r.x,p.y-7.);return ponC(r,p);}
float grietas(vec3 z,float s){vec3 q=z*s;q+=.35*sin(q.yzx*2.1);vec3 f=floor(q);float a=9.,b=9.;for(int i=-1;i<2;i++)for(int j=-1;j<2;j++)for(int k=-1;k<2;k++){vec3 g=vec3(i,j,k);float d=length(g+h3(f+g)-(q-f));if(d<a){b=a;a=d;}else if(d<b)b=d;}return b-a;}
void piel(float m,vec3 p,inout vec3 N,vec3 r,inout vec3 a,inout vec3 em,inout float br){float fr=pow(1.-sat(-dot(N,r)),2.);
 if(m<1.5){a=mix(vec3(.42,.12,.80),vec3(.95,.30,.70),fbm(vec3(p.xz*.2,1.)));vec2 g=fract(p.xz*.5)-.5;a=mix(a,vec3(1.,.75,.35),smoothstep(3.4,3.1,abs(p.x))*.75*(.75+.25*step(.06,min(abs(g.x),abs(g.y)))));br=.25;if(uG.x>0.){float d=raja(p);em=vec3(1.,.50,.10)*uG.z*(.75*exp(-max(d,0.)*1.6));if(p.y<tierra(p.xz)-.25){a=mix(vec3(1.,.93,.80),vec3(1.,.6,.25),sat(-(p.y+3.)*.25));em=a*.35*uG.z;}}}
 else if(m<2.5){gN=.06;vec3 q=(p-uA.xyz)/uA.w;a=mix(vec3(1.,.93,.74),vec3(1.,.70,.80),fbm(q*2.6)*.9);a*=.78+.4*smoothstep(.35,.7,fbm(q*5.+3.));em=a*(.52+.25*fr);vec3 z=normalize(q);float al=uB.x*1.9+.0;float dd=length(q.xy-vec2(.05,.1));float g=grietas(z,3.2);float li=smoothstep(.09,.015,g)*smoothstep(al,al-.45,dd)*step(0.,q.z);li=max(li,smoothstep(.035,.0,abs(q.y-.05-zig(atan(q.x,q.z))))*smoothstep(.9,1.,uB.x)*step(uB.z,0.001));a=mix(a,vec3(.45,.12,.10),li);em=mix(em,vec3(1.9,.70,.10)*uB.x,li);if(length(q)<.93){a=vec3(1.,.85,.55);em=a*.3;}br=.35;}
 else if(m<3.5){gN=0.;vec3 q=(p-uA.xyz)/uA.w;vec2 k=q.xy-vec2(.05,.10);a=mix(vec3(1.,.72,.10),vec3(1.,.45,.05),fbm(q*14.));em=a*.25;float o=length(k);vec2 v=k-vec2(uB.y*.10,.0);float i=length(v);a=mix(a,vec3(1.),smoothstep(.40,.39,o));vec3 ir=mix(vec3(1.,.85,.1),vec3(1.,.25,.05),smoothstep(.08,.24,i))*(.8+.35*sin(atan(v.y,v.x)*26.));a=mix(a,ir,smoothstep(.29,.28,i));em=mix(em,a*.75,smoothstep(.40,.39,o));float pu=smoothstep(.17,.16,i);a=mix(a,vec3(.02,0,.05),pu);em*=1.-pu;em+=2.*smoothstep(.05,.035,length(v-vec2(.075,.085)))+smoothstep(.025,.015,length(v-vec2(-.07,-.08)));float pa=smoothstep(.0,.02,abs(k.y)-(.42*(1.-uE.w)*sqrt(max(0.,1.-k.x*k.x*4.6))));a=mix(a,vec3(1.,.62,.08),pa);em=mix(em,vec3(.4,.2,.0),pa);br=1.2;}
 else if(m<4.5){gN=.05;luna(p);a=colPollo(gL,gP,N,1.);em=a*.42+vec3(1.,.5,.1)*fr*.4;br=gL>1.5?.8:.15;}
 else if(m<5.5){casas(p);a=mix(iris(gH*1.9),vec3(1.,.9,.95),.25);vec3 q=gK;vec2 w=vec2(length(q.xz)>0.?atan(q.x,q.z)*1.9:0.,q.y);w=vec2(fract(w.x*.8)-.5,fract(w.y*.62)-.5);float v=smoothstep(.27,.23,length(w*vec2(1.25,1.)));a=mix(a,mix(vec3(1.,.8,.3),vec3(.12,.05,.3),step(h1(gH*3.7),uF.x)),v);em=v*vec3(1.6,1.0,.25)*step(uF.x,h1(gH*3.7))*step(.35,fract(gH*13.+floor(q.y*.62)*.37));br=.4;}
 else if(m<6.5){casas(p);a=iris(gH*1.9+.45);a=mix(a,vec3(1.,.95,1.),step(.6,fract(gK.y*1.6)));em=a*.12;br=.8;}
 else{vec3 q=(p-vec3(0,-17.5,uG.y))/11.5;vec2 k=q.xz*2.3;float o=length(k);a=vec3(1.);vec3 ir=mix(vec3(.2,1.,.8),vec3(.35,.05,1.),smoothstep(.12,.55,o))*(.75+.4*sin(atan(k.y,k.x)*30.));a=mix(a,ir,smoothstep(.60,.57,o));float pu=smoothstep(.27,.25,o);em=a*.95;a=mix(a,vec3(0),pu);em*=1.-pu;em+=2.*smoothstep(.12,.09,length(k-vec2(.16,-.18)));float pa=smoothstep(.0,.05,abs(k.x)-uG.w*1.2);vec3 pi=vec3(1.,.55,.12);a=mix(a,pi,pa);em=mix(em,pi*.45,pa);br=1.2;}}
