// La cueva de las lunas. uB: sol xyz radio · uC: Chispa · uD.y giro Chispa · uA.x tiembla, uA.y abre los pétalos
float gC,gI;
vec3 suelo(vec2 p){return vec3(0.);}
vec2 luna(vec3 p){vec3 C=vec3(8.5,8.,9.);vec3 id=floor(p/C+.5);if(abs(id.x)<.5&&abs(id.y)<.5)id.x=p.x>0.?1.:-1.;id.y=clamp(id.y,-1.,3.);vec3 z=h3(id+.5);vec3 c=id*C+(z-.5)*vec3(2.4,1.6,3.);c.y+=.4*sin(uT*.9+z.x*6.);
 float R=1.2+1.1*z.y;vec3 q=p-c;vec3 bo=C*.5-abs(p-floor(p/C+.5)*C);float bor=min(bo.x,min(bo.y,bo.z))+.25;float l=length(q);gI=z.z+id.y*.17;if(l>R+1.6){float hi=max(length(q.xz)-.05,-q.y);return vec2(min(bor,min(l-R-.6,max(hi,.02)*.9)),2.);}
 float d=l-R;if(z.x>.55){vec3 k=q-vec3(R*.62,R*.18,R*.30)*vec3(z.y>.5?1.:-1.,1.,1.);d=sr(d,length(k)-R*.80,.15);}
 d-=.03*sin(q.x*7.)*sin(q.y*7.+1.)*sin(q.z*7.);float hi=max(length(q.xz)-.05,-q.y);return vec2(min(bor,min(d,hi)*.8),2.);}
vec2 seta(vec3 p){float b=p.y+11.;vec2 r=vec2(b+1.3*sin(p.x*.22)*sin(p.z*.19)+.25*sin(p.x*1.3)*sin(p.z*1.5),1.);if(b>8.5)return vec2(r.x*.6,1.);
 vec2 g=floor(p.xz/4.4+.5);vec3 z=h3(vec3(g,2.));vec3 q=p-vec3(g.x*4.4+(z.x-.5)*.9,-11.6-1.3*sin(g.x*.97)*sin(g.y*.84),g.y*4.4+(z.y-.5)*.9);q.x+=.05*sin(uT+z.x*6.)*q.y;vec2 bo=2.2-abs(p.xz-g*4.4);float bor=min(bo.x,bo.y)+.18;float H=2.2+4.*z.z;float t=cap(q,vec3(0),vec3(0,H,0),.42,.20);
 vec3 k=q-vec3(0,H,0);float R=1.+.55*z.x;float ca=max(elip(k,vec3(R,R*.72,R)),-(k.y+.10+.12*sin(atan(k.z,k.x)*8.)));float d=min(su(t,ca,.3)*.5,bor);gI=z.x+z.y;if(d<r.x*.6)return vec2(d,3.);r.x*=.6;return r;}
// flor que abraza al sol
float flor(vec3 p){vec3 q=p-uB.xyz;float l=length(q)-uB.w*2.6;if(l>1.)return l;float a=atan(q.z,q.x),s=PI*2./8.,n=(floor(a/s)+.5)*s;float del=smoothstep(.2,1.,-sin(n))*uA.y;q.xz*=rot(-n);float ab=.35+.9*uA.y;float R=uB.w;float an=atan(q.y+R*.9,q.x);
 vec3 k=q-vec3(R*(1.0+ab*.35),-R*.15,0.);k.y+=del*R*1.0;k.x-=del*R*.35;k.xy*=rot(.12+ab*.75+del*.75);float d=elip(k,vec3(R*.16,R*1.15,R*.42));d=su(d,cap(q,vec3(0,-R*1.3,0),vec3(R*.9,-R*.9,0),R*.25,R*.12),R*.2);d=su(d,cap(p-uB.xyz,vec3(0,-R*1.2,0),vec3(0,-R*6.,0),R*.22,R*.4),R*.3);return d*.65;}
vec2 mapa(vec3 p){vec2 r=luna(p);float i1=gI;vec2 b=seta(p);if(b.x<r.x)r=b;else gI=i1;
 if(uB.w>0.){float d=flor(p);if(d<r.x)r=vec2(d,5.);vec3 te=vec3(sin(uT*41.),sin(uT*37.),0.)*.05*uA.x*uB.w;d=length(p-uB.xyz-te)-uB.w*(1.+.02*sin(uT*3.))-.03*uB.w*sin(p.x*3.+uT*3.)*sin(p.y*3.);if(d<r.x)r=vec2(d,6.);}
 vec3 q=(p-uC.xyz)/uC.w;float l=length(q)-3.8;if(l>1.)r.x=min(r.x,l*uC.w+.4);else{q.xz*=rot(uD.y);vec2 c=chispa(q,uT);if(c.x*uC.w<r.x){r=vec2(c.x*uC.w*.85,4.);gC=c.y;}}return r;}
vec3 normal(vec3 p,float s){vec2 e=vec2(1,-1)*.001*max(s,3.);return normalize(e.xyy*mapa(p+e.xyy).x+e.yyx*mapa(p+e.yyx).x+e.yxy*mapa(p+e.yxy).x+e.xxx*mapa(p+e.xxx).x);}
vec3 fondo(vec3 r){vec3 c=mix(vec3(.02,.42,.62),vec3(.16,.02,.52),smoothstep(-.35,.25,r.y));c=mix(c,vec3(.55,.0,.55),smoothstep(.15,.8,r.y));return c+vec3(.4,.1,.6)*.35*fbm(r*4.+uT*.05);}
void cara(vec2 k,float susto,inout vec3 em,inout vec3 a){float e;if(susto<.5){e=smoothstep(.05,.02,abs(length(vec2(abs(k.x)-.36,k.y-.10))-.15))*step(k.y,.09);e=max(e,smoothstep(.045,.02,abs(length(k-vec2(0,-.12))-.11))*step(k.y,-.15));}
 else{vec2 q=vec2(abs(k.x)-.33,k.y-.10);float o=length(q*vec2(1.1,.85));e=smoothstep(.17,.145,o);float bo=smoothstep(.05,.02,abs(k.y+.27-.025*sin(k.x*42.+uT*30.)))*step(abs(k.x),.17);e=max(e,bo);float br=smoothstep(.065,.04,length(q-vec2(.04,.06)));a=mix(a,vec3(.12,.0,.10),e);em*=1.-.93*e;em+=vec3(1.6)*br;em+=vec3(.35,.75,1.2)*smoothstep(.05,.02,length(q-vec2(.10,-.16-.08*fract(uT*1.3))));e=0.;}
 a=mix(a,vec3(.12,.0,.10),e);em*=1.-.9*e;em+=vec3(.9,.08,.25)*smoothstep(.16,.03,length(vec2(abs(k.x)-.60,k.y+.12)))*.5;}
void main(){vec2 u=(gl_FragCoord.xy*2.-uR)/uR.y;mat3 M=mira(uOjo,uMira,uGiro);vec3 r=normalize(M*vec3(u,uLente)),o=uOjo;float s=.1;vec2 h;bool ok=false;vec3 br=vec3(0);
 for(int i=0;i<190;i++){vec3 p=o+r*s;h=mapa(p);if(h.x<.0009*s){ok=true;break;}if(h.y<2.5)br+=iris(gI)*.0075/(1.+h.x*h.x*7.);s+=h.x;if(s>90.)break;}
 vec3 c=fondo(r);
 if(ok){vec3 p=o+r*s,N=normal(p,s);mapa(p);float mat=h.y,gc=gC,gi=gI;float fr=pow(1.-sat(-dot(N,r)),3.);vec3 a,em=vec3(0);
  if(mat<1.5){a=mix(vec3(.0,.45,.75),vec3(.45,.05,.95),.5+.5*sin(p.x*.3+p.z*.2));float g=pow(sat(1.-abs(sin(p.x*1.1+2.*fbm(p*.4))*sin(p.z*1.1))),12.);em=vec3(.0,.9,.8)*g*.35;}
  else if(mat<2.5){luna(p);gi=gI;vec3 C=vec3(8.5,8.,9.);vec3 id=floor(p/C+.5);if(abs(id.x)<.5&&abs(id.y)<.5)id.x=p.x>0.?1.:-1.;id.y=clamp(id.y,-1.,3.);vec3 z=h3(id+.5);vec3 ce=id*C+(z-.5)*vec3(2.4,1.6,3.);ce.y+=.4*sin(uT*.9+z.x*6.);float R=1.2+1.1*z.y;vec3 q=(p-ce)/R;a=mix(iris(gi),iris(gi+.16),sat(q.y*.6+.5));float cr=smoothstep(.55,.72,ruido(q*4.5+id*7.));a=mix(a,a*.55+.1,cr*.6);em=a*.42;
   // la cara mira al pasillo
   vec3 d=normalize(vec3(uOjo.x,uOjo.y,uOjo.z)-ce);vec3 rx=normalize(cross(vec3(0,1,0),d)),ry=cross(d,rx);vec2 k=vec2(dot(q,rx),dot(q,ry));if(dot(q,d)>.25&&length(q)>.86)cara(k*1.12,0.,em,a);if(length(q.xz)<.12&&q.y>.95){a=vec3(.8,.9,1.);em=a*.4;}}
  else if(mat<3.5){a=mix(iris(gi*.8+.45),iris(gi*.8+.65),sat(N.y));em=a*.18;vec2 pt=fract(p.xz*1.3)-.5;em+=iris(gi*.8+.1)*smoothstep(.24,.14,length(pt))*step(.35,N.y)*.8;if(N.y<-.2)em+=a*.9;}
  else if(mat<4.5){vec3 q=(p-uC.xyz)/uC.w;q.xz*=rot(uD.y);a=colChispa(gc,q,N,uT,1.);em=a*.30;}
  else if(mat<5.5){vec3 q=p-uB.xyz;float y=q.y/uB.w;a=mix(vec3(.45,.0,1.),vec3(1.,.05,.55),smoothstep(-1.1,.3,y));a=mix(a,vec3(1.,.55,.85),smoothstep(.3,1.2,y));em=vec3(1.4,.45,.12)*sat(dot(N,-normalize(q))*.6+.45)*.75*exp(-max(length(q)/uB.w-1.,0.)*.7);}
  else{vec3 q=(p-uB.xyz)/uB.w;float f=fbm(q*2.3+vec3(0,uT*.35,0));a=mix(vec3(1.,.30,.04),vec3(1.,.88,.25),smoothstep(.25,.7,f));em=a*a*.52+pow(fr,.6)*vec3(1.,.25,.08);vec3 d=normalize(uOjo-uB.xyz),rx=normalize(cross(vec3(0,1,0),d)),ry=cross(d,rx);if(dot(q,d)>.1)cara(vec2(dot(q,rx),dot(q,ry)),1.,em,a);}
  vec3 L=normalize(vec3(.35,.85,.4));float df=sat(dot(N,L)*.5+.5),ao=.35+.65*sat(mapa(p+N*.9).x/.6);
  c=a*(vec3(.75,.65,1.05)*df+vec3(.12,.12,.42))*ao+em;
  if(uB.w>0.&&mat<5.5){vec3 D=uB.xyz-p;float l=length(D);c+=a*vec3(1.6,.70,.22)*sat(dot(N,D/l)*.6+.4)*uB.w*uB.w*3./(uB.w*uB.w*2.+l*l);}
  c+=nacar(dot(N,r)*1.1,gi)*fr*.55;c+=pow(sat(dot(N,normalize(L-r))),60.)*1.1;if(mat<5.5)c=mix(c,fondo(r),1.-exp(-max(s-14.,0.)*.024));}
 c+=br*exp(-0.*s);
 if(uB.w>0.){vec3 D=uB.xyz-o;float k=dot(D,r);if(k>0.&&(!ok||k<s+uB.w*1.5)){float l=length(D-r*k)/uB.w;c+=vec3(1.4,.60,.18)*(.08+.92*smoothstep(.90,1.08,l))*(.40*exp(-max(l-1.,0.)*1.5)+.14*exp(-max(l-1.,0.)*.5));}}
 for(int i=0;i<18;i++){float f=float(i);vec3 q=uC.xyz+vec3((h1(f)-.5)*12.,(h1(f+9.)-.4)*10.+sin(uT+f)*.5,mod(h1(f+5.)*22.+uT*.7,22.)-9.);float k=dot(q-o,r);if(k>.7&&k<s){float l=length(q-o-r*k);c+=iris(f*.17)*.0028/(l*l+.0028)*.7;}}
 sale=vec4(max(c,0.),1);}
