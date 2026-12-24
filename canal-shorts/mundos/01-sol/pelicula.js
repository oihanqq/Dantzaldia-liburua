/* Una ballena se acaba de comer el sol. Todo depende de t (segundos del vídeo). E[id]={a,b}; q(id,palabra)=cuándo se dice. */
const PI=Math.PI,F=(a,b=0,c=1)=>Math.max(b,Math.min(c,a)),mz=(a,b,t)=>Array.isArray(a)?a.map((x,i)=>x+(b[i]-x)*t):a+(b-a)*t;
const S=(a,b,t)=>{t=F((t-a)/(b-a));return t*t*(3-2*t)},ac=(a,b,t)=>F((t-a)/(b-a))**2.4,fr=(a,b,t)=>1-(1-F((t-a)/(b-a)))**3;
const pul=(a,d,t)=>t<a?0:Math.exp(-(t-a)/d);
const tie=(t,f)=>[Math.sin(t*47)*f,Math.cos(t*53)*f,Math.sin(t*39)*f*.5],su3=(a,b)=>a.map((x,i)=>x+b[i]);
const eje=z=>[Math.sin(z*.11)*3.2+Math.sin(z*.23)*1.2,Math.cos(z*.09)*2.4+Math.sin(z*.19)*.9,z];
function guion(E,q){
 const comer=q('come','comer'),frio=E.frio.a,cong=q('frio','todos'),salta=E.salto.a,boca=q('salto','boca'),luna=q('lunas','lunas')-.12,fondo=E.fondo.a,elsol=q('fondo','sol'),tiembla=q('fondo','Temblando'),agarra=E.agarro.a,dispara=q('agarro','salgo'),llora=E.llora.a,vuelve=E.heroe.a,heroe=q('heroe','Soy'),pero=E.mira.a,mira2=q('mira','Mira',1),noera=E.noera.a,esc=E.escondia.a,fin=E.escondia.b;
 const tun=boca+.12;
 // --- mundos ---
 function cielo1(t){const g=comer+.10,c=S(g-.12,g+.16,t),no=S(g,g+.75,t),z=mz(-14,-2.6,F(t/g)**1.25)-(t>g?mz(0,4.5,S(g,frio+.6,t)):0);
  const sacu=pul(g,.22,t)*.9+.10*ac(0,g,t),gir=S(frio-.1,frio+.35,t);let ch=[1.5,2.2+.25*Math.sin(t*3),2],ojo=mz([2.6,2.6,16.5],[2.2,3.0,12.6],S(0,g,t)),m=mz([.6,10.6,-17],[.6,9.9,-17],t/2);
  ojo=mz(ojo,[2.0,2.9,6.4],S(frio-.15,frio+.75,t));m=mz(m,[1.0,.2,-17],S(frio-.15,frio+.75,t));
  return{mundo:'cielo',uBx:-2,uOp:.4,uA:[no,1-.94*c,z,3.6*S(g-.05,g+.25,t)],uB:[t>g+.12?17:2.2,mz(30.8,20,ac(g-.10,g+.18,t)),mz(-15,-17,c),t>g+.12?0:4.7*(1-.35*c)],uC:[...ch,.55],uD:[S(frio+.5,cong+.5,t),-1.05,mz(2.9,.25,gir),0],uOjo:su3(ojo,tie(t,sacu)),uMira:m,uLente:mz(1.12,1.42,S(frio,frio+.8,t))}}
 function cielo2(t){const u=F((t-salta+.1)/(tun-salta+.25)),v=S(0,.62,u),w=ac(.50,1,u);
  const ch=[mz(mz(1.5,7.5,v),3.1,w),mz(2.6,31,fr(0,.62,u))-14*w,mz(mz(3,-5,v),-13.6,w)];
  let ojo=[ch[0]+mz(1.5,3.4,v)*(1-.8*w),ch[1]+mz(-1.6,6.2,v)*(1-.55*w),ch[2]+mz(8.5,6.5,v)*(1-.72*w)];const m=mz([ch[0]*.7,ch[1]+2.5,ch[2]-6],[3.0,12,-14.8],S(.18,.6,u));
  return{mundo:'cielo',uOp:.4,uA:[1,S(.05,.45,u),-10,1.7],uB:[13,0,0,0],uC:[...ch,.6],uD:[.85,-.5,mz(2.9,2.6,v),0],uOjo:ojo,uMira:m,uLente:mz(1.25,.95,S(.3,1,u)),uGiro:mz(0,.5,w)}}
 function tunel(t,a,b,vuelta){const u=t-a,z=vuelta?60-u*62:u*17,s=vuelta?-1:1,p=eje(z),k=eje(z+s*5.2),l=eje(z+s*12);
  return{mundo:'tunel',uA:[vuelta?S(a,b,t):0,0,0,0],uC:[k[0]+Math.sin(t*3)*.4,k[1]-.1,k[2],.42],uD:[0,(vuelta?PI:0)+.25*Math.sin(t*2.7),0,0],uOjo:[p[0],p[1]+.5,p[2]],uMira:[l[0],l[1]-1.2,l[2]],uLente:vuelta?.95:1.12,uGiro:(vuelta?1.2:.45)*Math.sin(u*1.8)}}
 const ZS=78;
 function lunas(t){const u=S(luna-.3,elsol+.25,t),lin=F((t-luna+.3)/(elsol-luna+.5));let z=mz(-2,ZS-19,lin*.75+u*.25);const pas=S(fondo-.2,elsol+.4,t),ag=S(agarra-.15,agarra+.2,t);
  const ch=mz([1.0+.9*Math.sin(t*1.4),-.9+.5*Math.sin(t*1.9),z+7],[mz(2.7,1.2,ag),mz(-2.9,-2.3,ag),mz(ZS-7.4,ZS-5.6,ag)],pas);
  const ojo=mz([Math.sin(t*.9)*.9,.7+2.1*S(luna+.6,luna+2.4,t),z],[-1.2,-1.1,ZS-16.5+2.6*S(elsol,agarra,t)],pas),m=mz([.5*Math.sin(t*.8),-1.6,z+14],[.25,-1.2,ZS],pas);
  return{mundo:'lunas',uA:[1,S(elsol-.25,elsol+.35,t),0,0],uB:[0,.6,ZS,4],uC:[...ch,.55],uD:[0,mz(.25*Math.sin(t*1.7),.35,pas),0,0],uOjo:ojo,uMira:m,uLente:1.15,uGiro:.10*Math.sin(t*.9)}}
 function ojo(t,b){const u=t-E.llora.a,no=q('llora','no'),c=S(E.caso.a-.05,E.caso.a+.5,t);
  if(b){const v=t-mira2;return{mundo:'ojo',uA:[1.12,0,mz(-.06,.04,S(.0,.25,v)),mz(-.05,.17,S(.0,.25,v))],uB:[.1,.5,.8,.15],uC:[0,-20,30,.3],uOjo:[0,0,mz(9.5,4.6,ac(0,noera-mira2,v))],uMira:[0,0,0],uLente:1.75}}
  return{mundo:'ojo',uA:[S(-.15,.5,u)*(1+.05*Math.sin(t*1.5))-.25*S(no-.2,no+.3,t),F((u-.45)/2.6),mz(-.02,.10,S(.2,.8,u)),mz(0,.13,S(.2,.8,u))],uB:[.35,.45,.8,1],uC:[mz(1.25,5.2,c),2.35+.15*Math.sin(t*3)+2*c,mz(4.3,8,c),.42],uD:[0,mz(2.75,1.2,c),0,0],uOjo:[0,-.6,mz(13.4,11,S(0,3,u))],uMira:[0,-.4,0],uLente:1.85}}
 function cielo3(t){const n=1-S(vuelve-.1,vuelve+.7,t),su=S(vuelve-.1,heroe,t),me=S(pero-.1,pero+1.1,t),bai=Math.sin(t*9)*.3*(1-me);
  const ch=[1.4,3.0+Math.abs(Math.sin(t*6))*.9*S(heroe-.1,heroe+.1,t)*(1-me),2.5];
  return{mundo:'cielo',uBx:mz(-3.2,-1.5,me),uOp:mz(.4,1.2,me),uA:[n+.25*S(pero+.8,mira2,t),.12+.05*Math.sin(t*2),mz(-12,-5.5,S(vuelve,heroe+.6,t)),0],uB:[mz(1.4,6.6,su),mz(5.5,19.5,su),mz(2.4,-20,su),mz(1.0,4.2,su)],uC:[...ch,.62],uD:[0,mz(-1.3,-.95,me),mz(mz(2.6,.15,S(vuelve+.1,vuelve+.6,t)),.5,me)+bai,0],uOjo:mz(mz([1.8,2.6,12],[2,3.2,9.4],S(vuelve,heroe+.5,t)),[4.2,8.5,-1.5],ac(pero,mira2,t)),uMira:mz([1.2,mz(4.0,5.4,su),-5],[2.3,14.5,-17],S(pero,pero+1.1,t)),uLente:1.25}}
 function mons(t){const u=t-noera,sub=S(-.5,esc-noera+.3,u),c=ac(esc+.15,fin+.12,t),b=S(0,1.5,u);
  return{mundo:'monstruo',uA:[mz(.12,.75,b),0,0,0],uB:[mz(2,0,c),mz(15,13,c),mz(-22,-34,c),3.1*(1-.2*c)],uM:[0,mz(mz(-34,19,sub),13,c),mz(-92,-31,c),mz(26,30,c)],uCierra:mz(-.02,.9,S(fin-.20,fin+.14,t)),uC:[1.3,2.3+.05*Math.sin(t*30),2,.55],uD:[0,0,2.95,0],uJ:[0,mz(0,14,b),0],uOjo:su3(mz([1.7,3.3,10.5],[1,5.5,5],c),tie(t,.05*b+.35*c)),uMira:mz([.8,12,-37],[0,13,-37],c),uLente:mz(1.3,1.05,c)}}
 // --- montaje: [desde, función, transición de entrada] ---
 const plan=[[0,cielo1],[salta-.1,cielo2],[tun,t=>tunel(t,tun,luna)],[luna-.12,lunas],[dispara-.02,t=>tunel(t,dispara,llora,1)],[llora-.12,ojo],[vuelve-.12,cielo3],[mira2,t=>ojo(t,1)],[noera-.12,mons]];
 const golpes=[comer+.10,tun,luna-.12,agarra+.15,llora-.12,vuelve-.12,noera-.12];
 return t=>{let i=plan.length-1;while(i&&t<plan[i][0])i--;const D=.16,capas=[plan[i][1](t)];let mez=0,vel=0;const da=t-plan[i][0];
  if(i&&i!=7&&i!=8&&da<D){capas.unshift(plan[i-1][1](t));mez=S(0,D,da)}
  for(const k of[1,2,3,4,5]){const x=plan[k][0]+D/2;vel=Math.max(vel,Math.exp(-(((t-x)/.13)**2))*.9)}
  if(t>dispara&&t<llora)vel=Math.max(vel,.45);vel=Math.max(vel,.5*pul(noera-.12,.1,t),1.1*ac(esc+.3,fin,t));
  const blanco=F(.55*pul(comer+.10,.07,t)+.42*Math.exp(-(((t-llora+.05)/.09)**2))+.45*pul(agarra+.12,.08,t)+.5*Math.exp(-(((t-luna+.05)/.09)**2)));
  capas.forEach(c=>c.uT=t);return{capas,mez,post:{vel,blanco,negro:S(fin+.05,fin+.16,t),expo:1.06}}};
}
