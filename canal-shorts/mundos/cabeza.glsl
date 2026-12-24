// Mandos extra y ayudas para los mundos que usan marco.glsl
uniform vec4 uE,uF,uG; uniform float uNiebla;   // uC: Chispa xyz escala (0 = no está) · uD.z giro · uD.w cabeceo
float gC; vec3 gQ; float gT; float gBor=0.,gN=1.,gLiso=0.;                      // datos que un objeto deja para su color
vec2 mapa(vec3 p); vec3 cielo(vec3 r); void piel(float m,vec3 p,inout vec3 N,vec3 r,inout vec3 a,inout vec3 em,inout float br);
vec2 mas(vec2 a,float d,float m){return d<a.x?vec2(d,m):a;}
float toro(vec3 p,float R,float r){return length(vec2(length(p.xz)-R,p.y))-r;}
float caja(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
vec3 giraC(vec3 p){vec3 q=(p-uC.xyz)/uC.w;q.yz*=rot(uD.w);q.xz*=rot(uD.z);return q;}
vec2 ponC(vec2 r,vec3 p){if(uC.w<=0.)return r;float l=length(p-uC.xyz)/uC.w-3.8;if(l>1.)return mas(r,l*uC.w+.4,90.);vec2 c=chispa(giraC(p),uT);if(c.x*uC.w*.85<r.x){r=vec2(c.x*uC.w*.85,90.);gC=c.y;}return r;}
vec3 ojito(vec2 k,vec3 a,float ab){   // dos ojos y boca en coordenadas de cara
 vec2 e=vec2(abs(k.x)-.36,k.y-.06);float o=length(e*vec2(1.,.8/ab));a=mix(a,vec3(.05,.02,.12),smoothstep(.17,.145,o));a+=vec3(1.3)*smoothstep(.065,.04,length(e-vec2(.05,.07*ab)))*step(.5,ab);
 a=mix(a,vec3(1.,.25,.5),.6*smoothstep(.16,.04,length(vec2(abs(k.x)-.62,k.y+.18))));return a;}
// Pollito gigante, unidad = su cuerpo. gC guarda la pieza: 1 plumón 2 pico 3 patas
vec2 pollo(vec3 p,float ale,float pico){float d=length(p)-1.;vec3 h=p-vec3(0,1.05,.12);d=su(d,length(h)-.80,.35);vec3 e=vec3(abs(p.x),p.yz);d=su(d,elip(e-vec3(1.02,.05+.25*ale,.05),vec3(.22,.48+.1*ale,.42)),.18);
 d=su(d,cap(p,vec3(0,1.7,.0),vec3(.10,2.15,-.12),.13,.04),.14);d=su(d,cap(p,vec3(0,1.7,.0),vec3(-.16,2.05,.05),.11,.03),.12);vec2 r=vec2(d,1.);
 vec3 b=h-vec3(0,-.10,.78);float k=min(elip(b-vec3(0,.05+.07*pico,0),vec3(.24,.13,.34)),elip(b-vec3(0,-.07-.13*pico,-.03),vec3(.19,.09,.25)));if(k<r.x)r=vec2(k,2.);
 float f=min(cap(e,vec3(.4,-.9,.05),vec3(.42,-1.35,.1),.10,.09),min(cap(e,vec3(.42,-1.35,.1),vec3(.25,-1.4,.55),.09,.06),cap(e,vec3(.42,-1.35,.1),vec3(.66,-1.4,.5),.09,.06)));if(f<r.x)r=vec2(f,3.);return r;}
vec3 colPollo(float m,vec3 p,inout vec3 N,float ojo){if(m>2.5)return vec3(1.,.38,.08);if(m>1.5)return vec3(1.,.42,.05);vec3 a=mix(vec3(1.,.62,.05),vec3(1.,.90,.22),sat(p.y*.5+.4));N=normalize(N+.16*(h3(floor(p*34.))-.5));
 vec2 k=p.xy-vec2(0,1.12);if(p.z>.25&&p.y>.55){vec2 e=vec2(abs(k.x)-.40,k.y);float o=length(e*vec2(1.,.9));a=mix(a,vec3(.05,.02,.10),smoothstep(.185,.17,o)*step(.1,ojo));a+=1.5*smoothstep(.075,.055,length(e-vec2(.05,.07)))+.9*smoothstep(.04,.03,length(e-vec2(-.06,-.07)));a=mix(a,vec3(1.,.30,.35),.6*smoothstep(.17,.05,length(vec2(abs(k.x)-.60,k.y+.24))));}return a;}
// Coloso rosa de un solo ojo, pies en y=0, mide ~4.4. br: brazos arriba 0..1, gr: grita 0..1. Pieza: 1 cuerpo 2 cuernos 3 manos
vec2 coloso(vec3 p,float br,float gr){vec3 e=vec3(abs(p.x),p.yz);float d=elip(p-vec3(0,2.35,0),vec3(1.28,1.75,1.05));d=su(d,cap(e,vec3(.55,1.,0),vec3(.62,.28,.05),.42,.40),.25);d=su(d,elip(e-vec3(.66,.17,.25),vec3(.44,.20,.58)),.15);
 vec3 co=mix(vec3(1.75,1.55,.15),vec3(1.85,3.2,.15),br),ma=mix(vec3(1.62,.75,.35),vec3(1.70+.12*sin(uT*17.)*br,4.55,.25),br);float b=cap(e,vec3(1.,2.75,0),co,.34,.28);b=su(b,cap(e,co,ma,.28,.25),.15);d=su(d,b,.22);
 vec2 r=vec2(d,1.);float c=cap(e,vec3(.55,3.75,0),vec3(.92,4.55,.05),.24,.05);r=mas(r,c,2.);vec3 h=e-ma;float m=length(h)-.36;for(int i=0;i<3;i++){float a=-.7+float(i)*.7;vec2 q=vec2(sin(a),cos(a));q.y=mix(-q.y,q.y,br);m=su(m,cap(h,vec3(0),vec3(q*.62,.05),.15,.12),.08);}r=mas(r,m,3.);
 if(gr>.01){float o=elip(p-vec3(0,1.75,1.0),vec3(.42,.48*gr,.5));if(-o>r.x)r=vec2(-o,4.);}return r;}
vec3 colColoso(float m,vec3 p,inout vec3 N,float gr,vec2 mi){if(m>3.5)return vec3(.35,.0,.14);if(m>1.5&&m<2.5)return mix(vec3(1.,.85,.3),vec3(1.,.98,.8),sat(sin(p.y*22.)*3.+.5));N=normalize(N+.20*(h3(floor(p*vec3(26.,9.,26.)+N*2.))-.5));
 vec3 a=mix(vec3(.95,.10,.48),vec3(1.,.42,.72),sat(p.y*.28));if(m>2.5)a=vec3(1.,.55,.78);if(p.z<.3||abs(p.x)>1.2)return a;vec2 k=p.xy-vec2(0,2.95);float o=length(k);a=mix(a,vec3(.75,.02,.35),smoothstep(.70,.66,o));a=mix(a,vec3(1.),smoothstep(.64,.61,o));vec2 v=k-mi;float i=length(v);vec3 ir=mix(vec3(.05,.9,1.),vec3(.10,.15,1.),smoothstep(.1,.36,i))*(.8+.35*sin(atan(v.y,v.x)*22.));a=mix(a,ir,smoothstep(.38,.36,i));a=mix(a,vec3(.02,0.,.05),smoothstep(.21,.19,i));a+=1.5*smoothstep(.10,.07,length(v-vec2(.12,.14)))+.8*smoothstep(.05,.03,length(v-vec2(-.13,-.13)));
 if(gr<.02){vec2 b=p.xy-vec2(0,2.08);a=mix(a,vec3(.45,.0,.2),smoothstep(.035,.02,abs(b.y-.10*cos(b.x*3.2)+.05))*step(abs(b.x),.34));}return a;}
