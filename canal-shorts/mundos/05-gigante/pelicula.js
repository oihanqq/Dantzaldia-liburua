// mundos: prado boca
/* No le quites ojo al gigante rosa. Los parpadeos son una boca que se cierra: quien se mueve eres tú. */
function guion(E,q){
 const ce=E.cerca.a,par=q('cerca','parpadeas'),ves=E.ves.a,mi=E.mires.a,mu=q('mires','mueve'),di=E.dicho.a,cl=E.clavado.a,ti=q('clavado','clavado'),br=E.brazos.a,lev=q('brazos','levanta'),ar=E.arbol.a,fij=q('arbol','Fíjate'),ms=E.mismo.a,al=q('mismo','lado'),mo=E.movido.a,nun=q('movido','nunca'),tu=E.tu.a,mov=q('tu','moviendo'),pa=E.pares.a,gri=q('pares','gritándote'),pares=q('pares','pares'),fin=E.pares.b;
 // cada parpadeo, un paso más cerca. El árbol y el gigante no cambian nunca de sitio
 const B=[.95,ce-.12,par+.05,mi-.12,di-.12,di+.0+.55,br-.15,ms-.12,al,mo-.12],Z=[40,35.5,31.5,28.2,25.4,23,21,19.3,18,16.8,15];
 const zc=t=>{let i=0;while(i<B.length&&t>=B[i])i++;const a=i?B[i-1]:0;return Z[i]-.9*Math.min(1.5,t-a)};
 const ojos=t=>{if(t>pares-.2)return[mz(.10,1,ac(pares-.1,fin+.1,t)),S(pares-.2,pares+.05,t)];if(t>tu-.06)return 0;return Math.max(0,...B.map(b=>S(b-.085,b-.01,t)*(1-S(b+.02,b+.15,t))))};
 function pov(t){const z=zc(t),ba=S(lev-.05,lev+.35,t),paso=B.reduce((s,b)=>s+pul(b,.18,t),0);const ab=S(fij-.15,fij+.35,t)*(1-S(ms-.13,ms-.11,t)),jt=S(ms-.13,ms-.11,t)*(1-S(mo-.13,mo-.11,t)),cu=S(mo-.13,mo-.11,t),cv=S(cl-.05,ti+.2,t)*(1-S(br-.16,br-.14,t));
  const m=mz(mz(mz([0,6.4,0],[7.2,6.6,0],ab),[3.6,6.4,0],jt),[0,7.0,0],Math.max(cu,cv)),le=mz(1.55,2.35,ab)*1-.30*jt+.9*cv*(z/27)+.25*cu;
  const cx=-2.4-.3*Math.sin(t*1.3),dentro=t<ce?0:1;
  return{mundo:'prado',uA:[ba,cu*S(mo+.2,nun,t)*.9,.55*S(ms,mo+.4,t),0],uB:[.03*Math.sin(t*1.1)*(1-ab),.0,0,0],uC:[mz(-2.15,-1.55,S(50,16,0+z)),3.0+.1*Math.sin(t*4),z-8.6,.52],uD:[0,0,mz(2.75,2.95,ab),0],uOjo:su3([.25*Math.sin(t*2.1),3.7+.16*Math.sin(t*4.2),z],tie(t,.10*paso)),uMira:m,uLente:le}}
 function fuera(t){const u=L(tu-.05,pa,t),w=t*5.2,zb=mz(-16,-6,L(tu,pa,t));return{mundo:'boca',uA:[1,w,1,1],uB:[zb,0,0,0],uC:[0,5.7+.35*Math.abs(Math.sin(w)),zb+7,.85],uD:[0,0,.1*Math.sin(t*3),0],uOjo:su3([mz(13,14,u),mz(12.5,9.5,u),mz(41,35,u)],tie(t,.10*Math.abs(Math.cos(w))**10)),uMira:[mz(1.5,3.5,u),mz(8.5,9.5,u),mz(-6,-2,u)],uLente:mz(1.0,1.25,S(0,1,u))}}
 function cerca(t){const u=L(pa,gri,t),w=t*5.6,zb=mz(-20,-12,L(pa,pares,t));return{mundo:'boca',uA:[1,w,1,1],uB:[zb,0,0,0],uC:[0,5.7+.35*Math.abs(Math.sin(w)),zb+7,.85],uD:[0,0,.1*Math.sin(t*3),0],uOjo:su3([mz(4.5,2.5,u),mz(6.5,7,u),zb+mz(33,27,L(pa,pares,t))],tie(t,.12*Math.abs(Math.cos(w))**10)),uMira:[0,10.6,zb],uLente:1.02}}
 function ult(t){const v=L(gri-.1,fin,t),w=t*5.6;return{mundo:'prado',uA:[1,1,1,0],uB:[0,0,0,0],uC:[-1.5,2.9+.2*Math.sin(t*11),mz(18,11,v)-8,.55],uD:[0,0,mz(2.9,.35,S(gri,gri+.35,t)),0],uOjo:su3([0,3.9+.22*Math.abs(Math.sin(w)),mz(19,12.5,v)],tie(t,.05+.12*v)),uMira:[0,7.0,0],uLente:1.18}}
 return monta([[0,pov],[tu-.06,fuera],[pa-.06,cerca],[gri-.1,ult]],
  t=>({vel:Math.max(.35*pul(tu-.05,.15,t),.35*ac(pares-.1,fin,t)),blanco:F(.55*pul(tu-.06,.07,t)),negro:S(fin+.10,fin+.18,t)}),ojos)}
