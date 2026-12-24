// Subtítulos de caramelo: grandes, de una a tres palabras, y la que suena da un salto
let GG,guia;const limp=s=>s.toLowerCase().replace(/[^\p{L}\p{N}]/gu,'');
function arranca(G){GG=G;const E={};G.escenas.forEach(e=>{const w=G.palabras.filter(p=>p.e===e.n);E[e.id]={a:w[0].a,b:w.at(-1).b}});
 guia=guion(E,(id,pal,n=0)=>{const e=G.escenas.find(e=>e.id===id),r=G.palabras.filter(p=>p.e===e.n&&limp(p.w)===limp(pal));if(!r[n])throw Error('No se dice '+pal+' en '+id);return r[n].a})}
function letras(o,t){const g=GG.grupos.find(g=>t>=g.a&&t<g.b);if(!g)return;const T=104;o.font=`700 ${T}px Rot`;o.textBaseline='middle';o.textAlign='center';o.lineJoin='round';const W=g.p.map(p=>o.measureText(p.w).width),e=30;
 const L=[[]];let w=0;g.p.forEach((p,i)=>{if(w+W[i]>860&&L.at(-1).length){L.push([]);w=0}L.at(-1).push(i);w+=W[i]+e});
 L.forEach((f,n)=>{let x=540-(f.reduce((s,i)=>s+W[i]+e,-e))/2;const y=1440+(n-(L.length-1)/2)*122;f.forEach(i=>{const p=g.p[i],d=t-p.a,on=d>-.03,ult=g.p.findLastIndex(q=>t>=q.a-.03)===i;const s=on?1+.20*Math.exp(-((d-.06)**2)/.006)+(ult?.05:0):.93;
  o.save();o.translate(x+W[i]/2,y-(ult?8:0));o.scale(s,s);o.globalAlpha=on?1:.55;o.shadowColor='rgba(20,0,60,.75)';o.shadowBlur=26;o.shadowOffsetY=8;o.lineWidth=20;o.strokeStyle='#22084f';o.strokeText(p.w,0,0);o.shadowColor='transparent';
  const c=o.createLinearGradient(0,-50,0,46);if(ult){c.addColorStop(0,'#fff27a');c.addColorStop(.55,'#ffb02e');c.addColorStop(1,'#ff3d8b')}else{c.addColorStop(0,'#ffffff');c.addColorStop(1,'#d9ecff')}o.fillStyle=c;o.fillText(p.w,0,0);o.restore();x+=W[i]+e})})}
function cuadro(t){const x=guia(t);pinta(x.capas,x.mez,x.post,Math.floor(t*30)%97,o=>{if(x.parpado)parpado(o,x.parpado);letras(o,t)})}
function parpado(o,x){const[k,di]=[].concat(x);if(di)colmillos(o,k,di);o.fillStyle=di?'#3a0220':'#07020f';const h=1010*k,c=230*(1-k*.8);o.beginPath();o.moveTo(0,0);o.lineTo(0,h-c);o.quadraticCurveTo(540,h+c,1080,h-c);o.lineTo(1080,0);o.fill();o.beginPath();o.moveTo(0,1920);o.lineTo(0,1920-h+c);o.quadraticCurveTo(540,1920-h-c,1080,1920-h+c);o.lineTo(1080,1920);o.fill()}

// los párpados eran una boca: al final asoman los dientes
function colmillos(o,k,di){const h=1010*k,c=230*(1-k*.8);for(const s of[1,-1])for(let i=0;i<6;i++){const x=90+i*180+(s<0?45:-45)*.6,u=Math.min(1,Math.max(0,x/1080)),y=h-c+4*c*u*(1-u)*.5*1.0+c*0,l=(250+60*Math.sin(i*2.3))*di;const Y=v=>s>0?v:1920-v;const g=o.createLinearGradient(0,Y(y-40),0,Y(y+l));g.addColorStop(0,'#ff9db8');g.addColorStop(.35,'#fff4e6');g.addColorStop(1,'#ffffff');o.fillStyle=g;o.beginPath();o.moveTo(x-88,Y(y-60));o.quadraticCurveTo(x-60,Y(y+l*.55),x,Y(y+l));o.quadraticCurveTo(x+60,Y(y+l*.55),x+88,Y(y-60));o.fill()}}
