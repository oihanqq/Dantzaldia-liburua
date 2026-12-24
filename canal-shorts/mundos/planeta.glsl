// Desde el espacio: el pollito pega la oreja a nuestro mundo, y el mundo se agrieta. uA: pollo xyz escala · uB: inclina, pico, grieta 0..1, giro
#define LEJOS 160.
#define PASOS 130
#define NIEBLA0 200.
#define LUZ normalize(vec3(-.55,.55,.62))
#define LUZC vec3(1.35,1.05,.95)
#define AMB_A vec3(.45,.25,1.1)
#define AMB_B vec3(.10,.45,1.)
vec3 cielo(vec3 r){float n=fbm(r*2.6+vec3(0,0,uT*.02));vec3 c=mix(vec3(.05,.01,.24),vec3(.60,.05,.62),smoothstep(.38,.72,n));c=mix(c,vec3(.05,.55,.85),smoothstep(.5,.8,fbm(r*3.3+9.))*.75);vec3 q=r*30.,f=floor(q),z=h3(f);c+=iris(z.x)*smoothstep(.16,.0,length(fract(q)-.5-.5*(z-.5)))*step(.70,z.y)*(1.1+.8*sin(uT*3.+z.z*30.));return c;}
float gL;vec3 gP;
float grietas(vec3 z,float s){vec3 q=z*s;q+=.35*sin(q.yzx*2.1);vec3 f=floor(q);float a=9.,b=9.;for(int i=-1;i<2;i++)for(int j=-1;j<2;j++)for(int k=-1;k<2;k++){vec3 g=vec3(i,j,k);float d=length(g+h3(f+g)-(q-f));if(d<a){b=a;a=d;}else if(d<b)b=d;}return b-a;}
float mund(vec3 p){vec3 q=p;q.xz*=rot(uB.w);float l=length(q),n=fbm(normalize(q)*2.4+3.);float d=l-6.-.45*smoothstep(.49,.55,n);if(l<8.6){vec3 z=normalize(q);vec3 k=z*9.,f=floor(k+.5);vec3 h=h3(f);vec3 c=normalize(f+(h-.5)*.4);if(h.x>.5&&fbm(c*2.4+3.)>.55){float t=min(cap(q,c*6.2,c*(6.8+.4*h.y),.24,.22),cap(q,c*(6.95+.4*h.y),c*(7.4+.4*h.y),.36,.02));d=min(d,t);}}return d*.7;}
vec2 mapa(vec3 p){vec2 r=vec2(mund(p),1.);vec3 q=(p-uA.xyz)/uA.w;float l=length(q-vec3(0,.6,0))-2.4;if(l>.5)r=mas(r,l*uA.w,2.);else{q.xy*=rot(uB.x);vec2 c=pollo(q,.4+.3*sin(uT*4.),uB.y);gP=q;if(c.x*uA.w*.8<r.x){r=vec2(c.x*uA.w*.8,2.);gL=c.y;}}
 vec3 c=p-vec3(-17.,15.,-24.);c.xy*=rot(.5+.1*uT);float s=length(c)-9.;s=max(abs(s)-.35,c.y-.9*(abs(fract(atan(c.x,c.z)*1.4)-.5)*4.-1.));r=mas(r,s*.7,3.);return ponC(r,p);}
void piel(float m,vec3 p,inout vec3 N,vec3 r,inout vec3 a,inout vec3 em,inout float br){float fr=pow(1.-sat(-dot(N,r)),2.5);
 if(m<1.5){vec3 q=p;q.xz*=rot(uB.w);vec3 z=normalize(q);float n=fbm(z*2.4+3.),l=length(q);a=mix(vec3(.05,.45,1.),vec3(.15,.95,.95),smoothstep(.36,.50,n));br=1.5;if(l>6.2){a=mix(vec3(1.,.42,.66),vec3(.55,.95,.45),smoothstep(.55,.66,n));br=.3;if(l>6.55){a=iris(h3(floor(z*9.+.5)).z*3.);em=a*.35;}}float nu=smoothstep(.56,.66,fbm(z*3.4+vec3(uT*.05,0,7.)));a=mix(a,vec3(1.),nu*.8);em+=vec3(.25,.6,1.)*fr*1.0+a*.10;
  if(uB.z>0.){float d=length(normalize(p)-normalize(vec3(.12,.42,1.)));float g=grietas(z,2.6);float li=smoothstep(.10,.02,g)*smoothstep(uB.z*1.7,uB.z*1.7-.3,d);a=mix(a,vec3(.3,.05,.0),li);em=mix(em,vec3(2.6,1.0,.12),li);em+=vec3(1.,.4,.05)*smoothstep(.35,.0,g)*smoothstep(uB.z*1.7,uB.z*1.7-.4,d)*.35;}}
 else if(m<2.5){a=colPollo(gL,gP,N,1.);em=a*.22+vec3(1.,.5,.6)*fr*.4;br=gL>1.5?.8:.15;}
 else{a=mix(vec3(1.,.93,.78),vec3(1.,.68,.80),fbm(p*.3));em=a*.2;br=.3;}}
