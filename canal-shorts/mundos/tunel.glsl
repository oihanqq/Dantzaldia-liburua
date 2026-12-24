// uC: Chispa xyz escala · uD.y giro Chispa · uA.x: luz al fondo
vec2 eje(float z){return vec2(sin(z*.11)*3.2+sin(z*.23)*1.2,cos(z*.09)*2.4+sin(z*.19)*.9);}
float gC;
float tubo(vec3 p){vec2 q=p.xy-eje(p.z);float a=atan(q.y,q.x),r=length(q);
 float R=5.2+.9*sin(p.z*.35-uT*2.)-.55*pow(.5+.5*cos(p.z*1.35),4.)*1.6+.35*sin(a*6.+p.z*.4);
 float d=R-r;
 // campanillas que cuelgan hacia dentro
 float sz=3.6,iz=floor(p.z/sz),sa=PI*2./7.,aa=a+iz*.6+.1*sin(uT+iz);float ia=floor(aa/sa);float ca=(ia+.5)*sa-iz*.6;vec3 c=vec3(cos(ca)*r*0.,0.,0.);vec2 dir=vec2(cos(ca),sin(ca));float hh=h1(ia*3.+iz*17.);float lon=hh>.45?.7+1.5*hh:-1.5;
 vec2 l=vec2(dot(q,dir),dot(q,vec2(-dir.y,dir.x)));float zz=p.z-(iz+.5)*sz-.35*sin(uT*2.+l.x);float ta=max(length(vec2(l.y,zz))-.10-.05*sin(l.x*6.),(R-lon)-l.x);float bo=length(vec3(l.x-(R-lon),l.y,zz))-.38-.10*sin(uT*3.+iz+ia*2.);
 d=su(d,ta,.7);d=su(d,bo,.2);return d*.6;}
vec2 mapa(vec3 p){vec2 r=vec2(tubo(p),1.);vec3 q=(p-uC.xyz)/uC.w;float l=length(q)-3.8;if(l>1.)r.x=min(r.x,l*uC.w+.4);else{q.xz*=rot(uD.y);vec2 c=chispa(q,uT);if(c.x*uC.w<r.x){r=vec2(c.x*uC.w*.85,4.);gC=c.y;}}return r;}
vec3 normal(vec3 p){vec2 e=vec2(1,-1)*.004;return normalize(e.xyy*mapa(p+e.xyy).x+e.yyx*mapa(p+e.yyx).x+e.yxy*mapa(p+e.yxy).x+e.xxx*mapa(p+e.xxx).x);}
void main(){vec2 u=(gl_FragCoord.xy*2.-uR)/uR.y;mat3 M=mira(uOjo,uMira,uGiro);vec3 r=normalize(M*vec3(u,uLente)),o=uOjo;float s=.1;vec2 h;bool ok=false;vec3 br=vec3(0);
 for(int i=0;i<120;i++){vec3 p=o+r*s;h=mapa(p);if(h.x<.001*s){ok=true;break;}br+=iris(p.z*.035+.1)*.0035/(1.+h.x*h.x*14.);s+=h.x;if(s>75.)break;}
 vec3 fo=mix(vec3(.25,.02,.75),vec3(1.8,1.0,.35),uA.x),c=fo;
 if(ok){vec3 p=o+r*s,N=normal(p);if(dot(N,r)>0.)N=-N;float mat=h.y,gc=gC;float fr=pow(1.-sat(-dot(N,r)),3.);vec3 a,em=vec3(0);
  if(mat<2.){vec2 q=p.xy-eje(p.z);float R=length(q),an=atan(q.y,q.x);float t=p.z*.045+.12*sin(an*2.+p.z*.3);a=iris(t);a=mix(a,iris(t+.38),smoothstep(.2,.9,.5+.5*cos(p.z*1.35)));
   float ve=pow(sat(1.-abs(sin(an*3.+p.z*.8+2.*fbm(vec3(q*.5,p.z*.3))))),9.);em=iris(t+.55)*ve*.8*(.6+.4*sin(p.z*1.2-uT*6.));em+=a*.14;float pu=smoothstep(4.4,2.6,R);em+=iris(t+.5)*pu*.65;}
  else{vec3 q=(p-uC.xyz)/uC.w;q.xz*=rot(uD.y);a=colChispa(gc,q,N,uT,1.);em=a*.35;}
  vec3 L=normalize(vec3(.3,.8,-.5));float df=sat(dot(N,L)*.5+.5);float ao=.35+.65*sat(mapa(p+N*.9).x/.55);
  c=a*(vec3(1.,.85,1.05)*df*.95+vec3(.14,.07,.34))*ao+em;c+=nacar(dot(N,r)*1.2,p.z*.02)*fr*.35;c+=pow(sat(dot(N,normalize(L-r))),70.)*.9;
  c=mix(c,fo,1.-exp(-max(s-9.,0.)*.030));}
 c+=br;
 for(int i=0;i<22;i++){float f=float(i);float z=o.z+mod(h1(f)*34.-uT*3.,34.)*sign(uMira.z-uOjo.z);vec3 q=vec3(eje(z)+vec2(cos(f*2.4),sin(f*2.4))*(1.2+2.6*h1(f+3.)),z);float k=dot(q-o,r);if(k>.6&&k<s){float l=length(q-o-r*k);c+=iris(f*.13)*.004/(l*l+.004)*.7;}}
 sale=vec4(max(c,0.),1);}
