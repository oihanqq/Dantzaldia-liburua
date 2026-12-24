vec3 normal(vec3 p,float s){vec2 e=vec2(1,-1)*.001*max(s,2.5);return normalize(e.xyy*mapa(p+e.xyy).x+e.yyx*mapa(p+e.yyx).x+e.yxy*mapa(p+e.yxy).x+e.xxx*mapa(p+e.xxx).x);}
void main(){vec2 u=(gl_FragCoord.xy*2.-uR)/uR.y;mat3 M=mira(uOjo,uMira,uGiro);vec3 r=normalize(M*vec3(u,uLente)),o=uOjo;float s=.05;vec2 h;bool ok=false;
 for(int i=0;i<PASOS;i++){h=mapa(o+r*s);if(h.x<.0008*s){ok=true;break;}s+=h.x;if(s>LEJOS)break;}
 vec3 c=cielo(r);
 if(ok){vec3 p=o+r*s,N=normal(p,s);gBor=0.;h=mapa(p);float m=h.y;vec3 a=vec3(.8),em=vec3(0);float br=1.;   // br: brillo pulido 0..2, 3 = cromo
  if(m>89.){vec3 q=giraC(p);a=colChispa(gC,q,N,uT,1.);em=a*.24;br=.8;}else piel(m,p,N,r,a,em,br);
  gBor=30.;float ao=.42+.58*sat(mapa(p+N*.6).x/.5)*(.5+.5*sat(mapa(p+N*2.).x/1.6));float fr=pow(1.-sat(-dot(N,r)),3.);vec3 R=reflect(r,N);
  float df=sat(dot(N,LUZ)*.55+.45);vec3 l=LUZC*df*df*1.15+mix(AMB_B,AMB_A,N.y*.5+.5)*.62;
  if(br>2.5)c=cielo(R)*a*1.1+pow(sat(dot(R,LUZ)),40.)*2.2+a*l*.16+em+fr*.3;
  else c=a*l*ao+em+br*(pow(sat(dot(R,LUZ)),45.)*.95+nacar(-dot(N,r)+.15*N.y,uT*.04)*fr*.42)*ao;
  gLiso=1.;float n=1.-exp(-max(s-NIEBLA0,0.)*uNiebla*gN);c=mix(c,gN>5.?c:cielo(normalize(vec3(r.x,max(r.y,.02)*.4+.03,r.z))),n);}
 for(int i=0;i<14;i++){float f=float(i);vec3 q=uOjo+M*vec3((h1(f)-.5)*9.,(h1(f+9.)-.5)*14.+sin(uT+f)*.4,4.+9.*h1(f+4.));float k=dot(q-o,r);if(k<s){float l=length(q-o-r*k);c+=iris(f*.17)*.0018/(l*l+.0018)*.45;}}
 sale=vec4(max(c,0.),1.);}
