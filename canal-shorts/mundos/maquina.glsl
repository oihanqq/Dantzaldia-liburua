// La sala: filas infinitas de máquinas de gancho, cada una con su mundo dentro. uA: garra de la máquina central y, abierta
#define LEJOS 260.
#define PASOS 170
#define NIEBLA0 30.
#define LUZ normalize(vec3(-.35,.75,.6))
#define LUZC vec3(.75,.55,1.)
#define AMB_A vec3(.55,.20,1.05)
#define AMB_B vec3(.05,.45,1.)
vec3 cielo(vec3 r){vec3 k=mix(vec3(.30,.02,.55),vec3(.02,.02,.20),sat(abs(r.y)*2.));vec2 g=vec2(atan(r.x,-r.z)*9.,r.y*9.),f=floor(g);float z=h2(f);return k+iris(z)*smoothstep(.2,.1,length(fract(g)-.5))*step(.72,z)*.7*(1.-gLiso);}
vec2 mapa(vec3 p){float su0=p.y+16.;vec2 r=vec2(su0,1.);vec2 g=vec2(floor(p.x/15.+.5),floor(p.z/26.+.5));g.y=min(g.y,0.);vec3 q=vec3(p.x-g.x*15.,p.y,p.z-g.y*26.);float bor=min(7.5-abs(q.x),13.-abs(q.z))+.3;if(q.z>13.)bor=q.z-9.;bor+=gBor;float C=h2(g+2.);
 float cu=caja(q-vec3(0,-10.6,0),vec3(5.6,5.6,5.6),.5);cu=min(cu,caja(q-vec3(0,10.6,0),vec3(5.8,1.9,5.8),.6));vec3 e=vec3(abs(q.x)-5.2,q.y-2.,abs(q.z)-5.2);cu=min(cu,caja(e,vec3(.32,7.4,.32),.2));
 float ta=caja(q-vec3(0,-6.6,6.2),vec3(5.0,.45,1.3),.3);cu=min(cu,ta);r=mas(r,cu,2.);
 r=mas(r,min(cap(q,vec3(-2.6,-6.2,6.3),vec3(-2.3,-4.6,6.5),.17,.17),length(q-vec3(-2.3,-4.3,6.5))-.55),4.);r=mas(r,length((q-vec3(2.2,-6.1,6.4))*vec3(1,1.6,1))-.7,4.);
 float mo=caja(q-vec3(0,-4.7,0),vec3(4.9,.6,4.9),.2);if(mo<1.2){vec3 k=q;vec2 ce=floor(k.xz/1.5+.5);ce=clamp(ce,-3.,3.);float z=h2(ce+g*7.);float d=length(k-vec3(ce.x*1.5,-4.3+.9*z+.05*sin(uT*3.+z*9.),ce.y*1.5))-.80;mo=min(mo,d*.8);}r=mas(r,mo,3.);
 float y=g==vec2(0)?uA.x:2.+3.*sin(uT*.8+C*20.);vec3 k=q-vec3(g==vec2(0)?0.:2.*sin(uT*.5+C*9.),y,0.);float ca=max(length(k.xz)-.07,max(-k.y,k.y+y-9.));float cl=caja(k,vec3(.5,.35,.5),.2);float a=atan(k.z,k.x)+.52,s=PI*2./3.,n=(floor(a/s)+.5)*s-.52;vec3 t=k;t.xz*=rot(-n);float o=g==vec2(0)?uA.y:.6;vec3 c1=vec3(.8+.7*o,-1.,0),e1=vec3(.2+1.1*o,-2.1,0);cl=min(cl,min(cap(t,vec3(.2,0,0),c1,.16,.17),cap(t,c1,e1,.17,.08)));r=mas(r,min(ca,cl),5.);
 r.x=min(r.x,bor);return ponC(r,p);}
void piel(float m,vec3 p,inout vec3 N,vec3 r,inout vec3 a,inout vec3 em,inout float br){vec2 g=vec2(floor(p.x/15.+.5),min(floor(p.z/26.+.5),0.));vec3 q=vec3(p.x-g.x*15.,p.y,p.z-g.y*26.);float C=h2(g+2.);vec3 co=iris(C*1.7+.02);if(g==vec2(0))co=vec3(1.,.10,.45);
 if(m<1.5){vec2 k=floor(p.xz/3.);a=mix(vec3(.10,.02,.30),vec3(.35,.05,.60),mod(k.x+k.y,2.));em=co*.35*exp(-max(length(q.xz)-6.,0.)*.35);br=1.6;}
 else if(m<2.5){a=co;em=co*.22;br=1.2;if(q.y>8.7){vec2 b=vec2(abs(q.z)>abs(q.x)?q.x:q.z,q.y-10.6);vec2 e=abs(b)-vec2(5.1,1.35);float bo=max(e.x,e.y);float pu=step(.5,fract((b.x+b.y)*.55-uT*1.6));em+=mix(vec3(.2),vec3(1.8,1.5,.5),pu)*smoothstep(.28,.12,abs(bo+.1));
   // estrellas y ganchos en vez de letras
   vec2 s=vec2(mod(b.x+1.4,2.8)-1.4,b.y);float an=atan(s.x,s.y),st=length(s)*(1.+.32*cos(an*5.));em+=vec3(1.5,1.4,1.2)*smoothstep(.72,.62,st)*step(abs(b.x),4.2);}
  if(q.y<-6.&&q.z>5.4){float o=length((q.xy-vec2(0,-11.))*vec2(.8,1.));em+=vec3(.05)+iris(uT*.2+o*.2)*smoothstep(.2,.05,abs(o-2.6))*1.2;a=mix(a,vec3(.03,.0,.08),smoothstep(2.5,2.4,o));em*=1.-.7*smoothstep(2.4,2.3,o);}}
 else if(m<3.5){vec2 ce=clamp(floor(q.xz/1.5+.5),-3.,3.);float z=h2(ce+g*7.);a=iris(z*3.7);em=a*.35;vec3 k=(q-vec3(ce.x*1.5,-4.3+.9*z,ce.y*1.5))/.8;if(k.z>.1){a=ojito(k.xy*1.1,a,1.);em*=.8;}br=.2;}
 else if(m<4.5){a=q.x<0.?vec3(1.,.05,.15):vec3(.2,1.,.5);em=a*(.35+.35*sin(uT*8.));br=1.6;}
 else{a=vec3(.95);br=3.;}}
