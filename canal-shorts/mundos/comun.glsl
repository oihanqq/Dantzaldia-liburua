#version 300 es
precision highp float;
out vec4 sale;
uniform vec2 uR; uniform float uT;          // uT: segundos dentro del vídeo (lo que respira)
uniform vec4 uA,uB,uC,uD;                   // mandos de cada mundo
uniform vec3 uOjo,uMira; uniform float uLente,uGiro;
#define PI 3.14159265
#define sat(x) clamp(x,0.,1.)
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
float h1(float n){return fract(sin(n*127.1)*43758.5453);}
float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
vec3 h3(vec3 p){p=vec3(dot(p,vec3(127.1,311.7,74.7)),dot(p,vec3(269.5,183.3,246.1)),dot(p,vec3(113.5,271.9,124.6)));return fract(sin(p)*43758.5453);}
float ruido(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);float n=dot(i,vec3(1,57,113));
 return mix(mix(mix(h1(n),h1(n+1.),f.x),mix(h1(n+57.),h1(n+58.),f.x),f.y),mix(mix(h1(n+113.),h1(n+114.),f.x),mix(h1(n+170.),h1(n+171.),f.x),f.y),f.z);}
float fbm(vec3 p){return ruido(p)*.55+ruido(p*2.03+7.)*.28+ruido(p*4.1+3.)*.17;}
float su(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float sr(float a,float b,float k){return -su(-a,b,k);}
float elip(vec3 p,vec3 r){float k0=length(p/r),k1=length(p/(r*r));return k0*(k0-1.)/k1;}
float cap(vec3 p,vec3 a,vec3 b,float r,float s){vec3 q=p-a,e=b-a;float h=sat(dot(q,e)/dot(e,e));return length(q-e*h)-mix(r,s,h);}
// arcoíris de caramelo: rosa, coral, oro, turquesa, violeta. Sin verdes apagados ni marrones
vec3 iris(float t){return .56+.46*cos(6.28318*(t*vec3(1.,1.,1.)+vec3(.0,.36,.62)));}
vec3 nacar(float c,float d){return .5+.5*cos(6.28318*(c*1.3+d)+vec3(0.,2.1,4.2));}
mat3 mira(vec3 o,vec3 t,float g){vec3 f=normalize(t-o),r=normalize(cross(f,vec3(sin(g),cos(g),0.))),u=cross(r,f);return mat3(r,u,f);}

/* Chispa: el protagonista. Vuela mirando a +z. Unidad: su cabeza mide 1 */
vec2 chispa(vec3 p,float t){
 p.y-=.08*sin(t*5.);p.xy*=rot(.12*sin(t*2.3));vec3 q=p;
 float d=elip(q,vec3(1.,.92,.9));                                  // cabeza
 vec3 e=vec3(abs(q.x),q.yz);float o=cap(e,vec3(.52,.6,0.),vec3(.98,1.75+.12*sin(t*7.),-.35),.3,.1);d=su(d,o,.28); // orejas
 float cu=elip(q-vec3(0,-1.25,-.35),vec3(.62,.78,.6));d=su(d,cu,.3);
 float br=cap(e,vec3(.45,-1.05,-.2),vec3(1.05,-1.2+.2*sin(t*6.),.35),.22,.17);d=su(d,br,.15);
 float m=1.;
 // bufanda que ondea hacia atrás
 vec3 b=q-vec3(0,-.72,-.3);float w=sat(-b.z/3.4);b.x-=.45*sin(b.z*1.7+t*7.)*w;b.y-=.35*sin(b.z*1.2+t*5.)*w+.35*w;
 float bu=max(length(vec2(b.x*.55,b.y*2.2))-.34*(1.-.5*w),max(b.z,-b.z-3.4))*.5;
 bu=min(bu,(length(vec2(length((q-vec3(0,-.72,-.12)).xz)-.52,q.y+.72))-.2));
 if(bu<d){d=bu;m=2.;}
 return vec2(d,m);
}
vec3 colChispa(float m,vec3 p,vec3 n,float t,float cara){
 if(m>1.5)return mix(vec3(1.,.12,.42),vec3(1.,.62,.05),sat(-p.z*.3+.1));
 vec3 c=mix(vec3(.35,.95,1.),vec3(.93,.98,1.),sat(n.y*.5+.55));p.y-=.08*sin(t*5.);p.xy*=rot(.12*sin(t*2.3));
 if(p.y>.95)c=mix(c,vec3(1.,.45,.8),sat((p.y-.95)*1.6));
 if(cara>0.&&p.z>.3&&p.y>-.7){vec2 e=vec2(abs(p.x)-.36,p.y-.02);float o=length(e*vec2(1.,.78));c=mix(c,vec3(.05,.02,.16),smoothstep(.24,.21,o));c+=vec3(1.4)*smoothstep(.09,.06,length(e-vec2(.05,.11)));c+=vec3(.4,.6,1.)*smoothstep(.07,.03,length(e-vec2(-.06,-.12)));c=mix(c,vec3(1.,.35,.6),.7*smoothstep(.17,.05,length(vec2(abs(p.x)-.62,p.y+.24))));}
 return c;}
