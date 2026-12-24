const PI=Math.PI,F=(a,b=0,c=1)=>Math.max(b,Math.min(c,a)),mz=(a,b,t)=>Array.isArray(a)?a.map((x,i)=>x+(b[i]-x)*t):a+(b-a)*t;
const S=(a,b,t)=>{t=F((t-a)/(b-a));return t*t*(3-2*t)},ac=(a,b,t)=>F((t-a)/(b-a))**2.4,fr=(a,b,t)=>1-(1-F((t-a)/(b-a)))**3,L=(a,b,t)=>F((t-a)/(b-a));
const pul=(a,d,t)=>t<a?0:Math.exp(-(t-a)/d),cam=(a,d,t)=>Math.exp(-(((t-a)/d)**2));
const tie=(t,f)=>[Math.sin(t*47)*f,Math.cos(t*53)*f,Math.sin(t*39)*f*.5],su3=(a,b)=>a.map((x,i)=>x+b[i]);
// plan: [desde, función, fundido en s (0 = corte)]   ·   post(t): {vel,blanco,negro}   ·   ojos(t): párpado
function monta(plan,post,ojos){return t=>{let i=plan.length-1;while(i&&t<plan[i][0])i--;const capas=[plan[i][1](t)],D=plan[i][2]||0,da=t-plan[i][0];let mez=0,vel=0;
 if(i&&da<D){capas.unshift(plan[i-1][1](t));mez=S(0,D,da)}
 for(const k of plan)if(k[2])vel=Math.max(vel,cam(k[0]+k[2]/2,.12,t)*.9);
 const p=post(t);capas.forEach(c=>c.uT??=t);return{capas,mez,parpado:ojos&&ojos(t),post:{expo:1.08,blanco:0,negro:0,...p,vel:Math.max(vel,p.vel||0)}}}}
