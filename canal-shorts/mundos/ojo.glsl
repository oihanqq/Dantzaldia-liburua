// El ojo de la ballena. uA: x abre, y lágrima 0..1, z mirada x, w mirada y · uB: brillo del sol reflejado (dirección), w fuerza · uC Chispa · uD.y giro
float gC;
float lag(vec3 p){float t=uA.y;if(t<=0.)return 1e3;float y=-1.75-t*t*4.6;vec3 q=p-vec3(-.25+.15*sin(t*4.),y,2.15-.9*t);float R=.34+.42*min(t*2.,1.);float d=length(q*vec3(1.,q.y>0.?.62:1.,1.))-R;return min(d,cap(p,vec3(-.2,-1.7,1.9),vec3(-.25,y,1.95-.9*t),.05,.12))*.7;}
float piel(vec3 p){float b=2.3*exp(-dot(p.xy*vec2(.20,.24),p.xy*vec2(.20,.24)));float d=p.z-b+.9;
 d-=.10*sin(length(p.xy*vec2(.8,1.))*5.5+.4*sin(p.x*2.))*smoothstep(2.2,3.6,length(p.xy))*smoothstep(8.,4.,length(p.xy));
 float ap=uA.x;float arr=1.75*ap+.02,aba=1.45*ap+.02;float x=p.x/3.05;float k=1.-x*x;float h=p.y>0.?arr:aba;float al=(abs(p.y)-h*max(k,0.))*.8;if(k<0.)al=max(al,(abs(p.x)-3.05));
 return sr(d*.7,max(al,-1.-p.z),.45);}
vec2 mapa(vec3 p){vec2 r=vec2(piel(p),1.);float d=length(p-vec3(0,0,-1.35))-2.95;if(d<r.x)r=vec2(d,2.);d=lag(p);if(d<r.x)r=vec2(d,3.);
 vec3 q=(p-uC.xyz)/uC.w;float l=length(q)-3.8;if(l>1.)r.x=min(r.x,l*uC.w+.3);else{q.xz*=rot(uD.y);vec2 c=chispa(q,uT);if(c.x*uC.w<r.x){r=vec2(c.x*uC.w*.85,4.);gC=c.y;}float s=length(q-vec3(0,-.4,1.9))-1.05;if(s*uC.w<r.x)r=vec2(s*uC.w,5.);}return r;}
vec3 normal(vec3 p){vec2 e=vec2(1,-1)*.004;return normalize(e.xyy*mapa(p+e.xyy).x+e.yyx*mapa(p+e.yyx).x+e.yxy*mapa(p+e.yxy).x+e.xxx*mapa(p+e.xxx).x);}
vec3 amb(vec3 r){vec3 c=mix(vec3(1.,.45,.15),vec3(.95,.12,.65),smoothstep(-.4,.2,r.y));return mix(c,vec3(.15,.15,1.),smoothstep(.1,.8,r.y));}
void main(){vec2 u=(gl_FragCoord.xy*2.-uR)/uR.y;mat3 M=mira(uOjo,uMira,uGiro);vec3 r=normalize(M*vec3(u,uLente)),o=uOjo;float s=.1;vec2 h;bool ok=false;
 for(int i=0;i<110;i++){h=mapa(o+r*s);if(h.x<.0009*s){ok=true;break;}s+=h.x;if(s>45.)break;}
 vec3 c=vec3(.0,.05,.4);vec3 SO=normalize(uB.xyz);
 if(ok){vec3 p=o+r*s,N=normal(p);float mat=h.y,gc=gC;float fr=pow(1.-sat(-dot(N,r)),4.);vec3 a,em=vec3(0),R=reflect(r,N);float ao=.4+.6*sat(mapa(p+N*.8).x/.55);
  if(mat<1.5){a=mix(vec3(.02,.10,.75),vec3(.0,.62,.95),sat(.5+.09*p.y+.4*sin(p.x*.5+1.)));vec3 g=vec3(p.xy*1.15,1.);vec2 id=floor(g.xy);vec3 z=h3(vec3(id,5.));float l=length(fract(g.xy)-.5-.3*(z.xy-.5));float lu=smoothstep(.27*z.x+.07,.03,l)*smoothstep(2.6,4.2,length(p.xy*vec2(.85,1.15)));em=lu*iris(z.z+p.y*.05)*(.9+.5*sin(uT*3.+z.y*6.));
   a=mix(a,vec3(1.,.25,.6),.55*smoothstep(1.1,.2,abs(length(p.xy*vec2(.72,1.25))-2.35)));}
  else if(mat<2.5){vec3 q=normalize(p-vec3(0,0,-1.35));vec2 k=q.xy-vec2(uA.z,uA.w);float l=length(k),an=atan(k.y,k.x);
   float fi=fbm(vec3(an*7.,l*5.,1.))*.6+.4*sin(an*46.+8.*ruido(vec3(l*14.,an*3.,2.)));vec3 ir=mix(vec3(1.,.82,.12),vec3(1.,.12,.50),smoothstep(.24,.50,l+fi*.05));ir=mix(ir,vec3(.35,.05,1.),smoothstep(.46,.60,l));ir*=.55+.75*sat(fi+.35);
   a=mix(ir,vec3(1.,.93,.98),smoothstep(.60,.63,l));float pu=.20+.03*sin(uT*2.);float ps=smoothstep(pu+.02,pu-.01,l);a=mix(a,vec3(.01,.0,.05),ps);em=a*.30*(1.-ps);
   // mundo reflejado
   em+=amb(R)*.10;float b=sat(dot(R,SO));em+=uB.w*(vec3(1.5,.8,.25)*pow(b,55.)*1.5+vec3(1.5,1.2,.9)*pow(b,500.)*2.);em+=vec3(1.3)*smoothstep(.10,.07,length(q.xy-vec2(-.24,.30)));}
  else if(mat<3.5){a=vec3(.02,.16,.55);em=mix(vec3(.02,.25,.9),vec3(.45,1.,1.2),pow(fr,.7)*.9)*.55+amb(R)*.12+pow(sat(dot(R,normalize(vec3(-.4,.7,.6)))),30.)*2.+fr*.5+uB.w*vec3(1.4,.6,.15)*pow(sat(dot(refract(r,N,.75),-SO)*.5+.5),6.)*.5;}
  else if(mat<4.5){vec3 q=(p-uC.xyz)/uC.w;q.xz*=rot(uD.y);a=colChispa(gc,q,N,uT,1.);em=a*.25;}
  else{a=vec3(1.,.6,.1);em=mix(vec3(1.,.25,.02),vec3(1.,.8,.2),fbm((p-uC.xyz)*4.))*1.2;}
  vec3 L=normalize(vec3(-.35,.7,.65));float df=sat(dot(N,L)*.55+.45);c=a*(vec3(.95,.80,.85)*df+amb(N)*.25)*ao+em;
  if(mat<4.5){vec3 D=uC.xyz+vec3(0,-.2,-.8)*uC.w*1.6-p;float l2=dot(D,D);c+=a*vec3(1.6,.65,.2)*uB.w*(mat>3.5?.5:2.4)/(1.2+l2);}
  c+=nacar(dot(N,r)*1.2,p.x*.05)*fr*(mat>2.5&&mat<3.5?.35:.6)+pow(sat(dot(R,L)),50.)*.8*(mat<1.5?.7:1.2);}
 for(int i=0;i<12;i++){float f=float(i);vec3 q=vec3((h1(f)-.5)*9.,(h1(f+9.)-.5)*13.+sin(uT+f)*.5,3.+3.*h1(f+2.));float k=dot(q-o,r);if(k>.7&&k<s){float l=length(q-o-r*k);c+=iris(f*.17)*.002/(l*l+.002)*.6;}}
 sale=vec4(max(c,0.),1);}
