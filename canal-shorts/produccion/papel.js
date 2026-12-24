/* Teatrillo de papel del canal «Nos la coló».
   La fibra del papel y el recorte irregular adaptan ideas de «schooloflife-vintage-collage»,
   de doorlessai/explainer-video. MIT License, Copyright (c) 2026 Crazy Mei (@CrazyKaomei / github.com/kaomei).
   Texto completo de la licencia en LICENCIAS.md. Personajes, paleta y escenas son propios. */
const W=1080,H=1920,TAU=Math.PI*2;
const P={crema:'#F3E2C7',hueso:'#FFF8EA',pared:'#DDB7A6',pared2:'#D2A695',petroleo:'#1F5B5A',petroleo2:'#17474A',noche:'#16303A',
 lila:'#B7A2CC',lila2:'#9A84B4',vino:'#7F3546',vino2:'#652839',oliva:'#7C7F4B',oliva2:'#646739',ocre:'#CDB06B',ocre2:'#A98C4C',piel:'#EBC0A8',piel2:'#C98F75',
 rosa:'#DE9C97',gris:'#B9B4AA',gris2:'#8E8A84',agua:'#8CC3CE',agua2:'#B9DEE3',tinta:'#241F20',suelo:'#8E6A58',TRUCO:'#FF5A1F',TRUCO2:'#D9430F'};
let c;
const fij=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)), mez=(a,b,t)=>a+(b-a)*t;
const paso=(a,b,t)=>{t=fij((t-a)/(b-a));return t*t*(3-2*t)};
const rebote=(a,b,t)=>{t=fij((t-a)/(b-a));const k=1.7;return t<=0?0:1+(k+1)*(t-1)**3+k*(t-1)**2};
function azar(s){let h=2166136261;for(const x of String(s))h=Math.imul(h^x.charCodeAt(0),16777619);return()=>{h=Math.imul(h^h>>>15,2246822507);h=Math.imul(h^h>>>13,3266489909);h^=h>>>16;return(h>>>0)/4294967296}}
function en(x,y,e,a,f){c.save();c.translate(x,y);c.rotate(a);Array.isArray(e)?c.scale(e[0],e[1]):c.scale(e,e);f();c.restore()}

function hacerFibra(){const k=document.createElement('canvas');k.width=k.height=900;const g=k.getContext('2d'),r=azar('fibra'),d=g.createImageData(900,900);
 for(let i=0;i<d.data.length;i+=4){const v=r()<.5?40:255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=r()*17}g.putImageData(d,0,0);
 for(let i=0;i<15000;i++){g.fillStyle=r()<.5?'rgba(70,40,25,.075)':'rgba(255,252,240,.13)';const x=r()*900,y=r()*900;
  if(i%7)g.fillRect(x,y,1+r()*4,1+r()*2);else{g.save();g.translate(x,y);g.rotate(r()*3);g.fillRect(0,0,5+r()*15,.9);g.restore()}}
 return k}
const FIBRA=hacerFibra(),moldes=new Map();
function molde(p,suave,cerrado=true){const id=suave+'|'+cerrado+'|'+p.join();if(moldes.has(id))return moldes.get(id);
 const r=azar(id),o=new Path2D();let n=[];const m=p.length/2,q=i=>cerrado?(i+m)%m:fij(i,0,m-1);
 for(let i=0;i<(cerrado?m:m-1);i++){const [a,b,d,e]=[-1,0,1,2].map(j=>[p[2*q(i+j)],p[2*q(i+j)+1]]);
  const N=suave?9:1;for(let j=0;j<N;j++){const t=j/N,T=t*t,U=T*t;n.push(suave?[0,1].map(k=>.5*(2*b[k]+(d[k]-a[k])*t+(2*a[k]-5*b[k]+4*d[k]-e[k])*T+(3*b[k]-a[k]-3*d[k]+e[k])*U)):b)}}
 n.push(cerrado?n[0]:[p[2*m-2],p[2*m-1]]);o.moveTo(...n[0]);
 for(let i=1;i<n.length;i++){const [a,b]=[n[i-1],n[i]],D=Math.max(1,Math.ceil(Math.hypot(b[0]-a[0],b[1]-a[1])/7));for(let j=1;j<=D;j++)o.lineTo(mez(a[0],b[0],j/D)+(r()-.5)*2.3,mez(a[1],b[1],j/D)+(r()-.5)*2.3)}
 if(cerrado)o.closePath();if(moldes.size>5000)moldes.clear();moldes.set(id,o);return o}
/* Un trozo de papel: sombra, canto claro y fibra */
function pap(color,p,alto=6,suave=false){const m=molde(p,suave);c.save();
 if(alto){c.shadowColor='rgba(45,22,14,.34)';c.shadowBlur=alto*1.5;c.shadowOffsetX=alto*.55;c.shadowOffsetY=alto}
 c.fillStyle=color;c.fill(m);c.shadowColor='transparent';c.clip(m);
 c.lineWidth=4;c.strokeStyle='rgba(255,255,255,.26)';c.translate(1.5,2);c.stroke(m);c.restore();return m}
const sua=(k,p,a)=>pap(k,p,a,true);
function ova(k,x,y,rx,ry=rx,a=0){const p=[];for(let i=0;i<14;i++)p.push(x+rx*Math.cos(i*TAU/14),y+ry*Math.sin(i*TAU/14));return sua(k,p,a)}
function rec(k,x,y,w,h,a=6){return pap(k,[x,y,x+w,y,x+w,y+h,x,y+h],a)}
function tra(p,g=5,k=P.tinta,suave=true){c.save();c.lineWidth=g;c.lineCap=c.lineJoin='round';c.strokeStyle=k;c.stroke(molde(p,suave,false));c.restore()}
function letra(t,x,y,s,k=P.tinta,o={}){c.save();c.font=`${o.peso||700} ${s}px ${o.f||'Rotulo'}`;c.textAlign=o.al||'center';c.textBaseline='middle';c.fillStyle=k;if(o.max){const w=c.measureText(t).width;if(w>o.max){c.font=`${o.peso||700} ${s*o.max/w}px ${o.f||'Rotulo'}`}}c.fillText(t,x,y);c.restore()}

/* ---------- caras y cuerpos ---------- */
function cara(o,t){ // origen: centro de la cabeza
 const {piel=P.piel,animo='serio',mira=0,habla=0,parp=0,llanto=0}=o,s=o.fase||0;
 const pe=((t+s*1.7)%3.4)<.17||parp;
 ova(piel,-86,8,17,25,3);ova(piel,86,8,17,25,3);
 sua(piel,[-82,-62,-40,-104,20,-108,72,-78,88,-10,80,58,44,102,-6,112,-54,98,-84,50],7);
 ova('rgba(214,110,96,.35)',-50,38,19,13);ova('rgba(214,110,96,.35)',54,38,19,13);
 const abre=animo==='susto'?1.35:animo==='cansado'||animo==='serio'?.72:animo==='pena'?.6:1;
 for(const x of[-32,34]){
  if(pe||animo==='llora'||animo==='feliz'){const d=animo==='feliz'?-9:9;tra([x-17,-6,x,-6+d,x+17,-6],6)}
  else{ova(P.hueso,x,-6,19,21*abre,0);ova(P.tinta,x+mira*8,-5,8.5,9.5);if(animo==='serio'||animo==='cansado')pap(piel,[x-24,-34,x+24,-34,x+23,-11,x-23,-12],0)&&tra([x-20,-12,x+20,-12],4)}}
 const cj={serio:[-39,-39],cansado:[-36,-42],susto:[-58,-58],pena:[-32,-50],llora:[-30,-50],feliz:[-46,-46],duda:[-54,-36]}[animo]||[-40,-40],pelo=o.ceja||P.gris2;
 pap(pelo,[-54,cj[0]+2,-14,cj[1]-4,-13,cj[1]+7,-54,cj[0]+13],1);pap(pelo,[16,cj[1]-4,56,cj[0]+2,56,cj[0]+13,16,cj[1]+7],1);
 sua(o.nariz||P.piel2,[-8,0,10,-2,24,30,12,42,-12,40,-18,28],2);
 const by=68;
 if(habla>.1)ova(P.vino2,3,by+3,17,5+17*habla);
 else if(animo==='susto')ova(P.vino2,3,by+7,12,18);
 else if(animo==='feliz')tra([-24,by-6,3,by+13,30,by-8],6);
 else if(animo==='llora'||animo==='pena')tra([-19,by+13,3,by-2,25,by+13],6);
 else tra([-17,by+3,22,by+1],5);
 if(o.bigote){const b=habla*5;sua(o.bigote,[-52,58-b,-34,40,0,43,8,43,42,40,60,58-b,38,64-b,6,57-b,-30,65-b],3)}
}
const pelos={
 calvo(k){sua(k,[-92,-30,-78,-50,-72,-10,-76,34,-94,26],3);sua(k,[80,-46,94,-26,96,26,78,34,74,-8],3);tra([-14,-108,-2,-124,14,-116],4,k);tra([4,-108,18,-122],4,k)},
 corto(k){sua(k,[-90,-20,-88,-78,-40,-122,30,-124,82,-92,92,-22,78,-46,40,-76,-20,-70,-70,-50],4)},
 mono(k){ova(k,4,-140,34,31,3);sua(k,[-94,0,-92,-74,-40,-120,30,-122,86,-86,96,4,78,-36,30,-78,-30,-74,-74,-34],4)},
 gorra(){sua(P.petroleo2,[-94,-52,-84,-112,-20,-142,46,-138,92,-104,96,-52,40,-64,-40,-64],6);sua(P.noche,[-72,-58,0,-74,78,-58,96,-38,0,-48,-92,-38],5);ova(P.ocre,4,-100,17,17,2)},
 chistera(){rec(P.noche,-62,-222,128,146,6);rec(P.vino,-62,-116,128,28,0);sua(P.noche,[-122,-84,0,-96,124,-84,122,-66,0,-74,-120,-66],6)},
 pluma(k){pelos.corto(k);sua(P.oliva,[-112,-74,-60,-98,-52,-150,40,-154,62,-98,116,-78,60,-68,-60,-66],6);sua(P.rosa,[50,-110,84,-190,112,-214,108,-160,72,-104],4)}};
function manga(k,x,y,ex,ey,r,mano,o={}){const a=Math.atan2(ey-y,ex-x),L=Math.hypot(ex-x,ey-y);en(x,y,1,a,()=>{
  if(mano)en(L+8,0,o.mano||1,o.giro||0,()=>{sua(mano,[-20,-20,16,-24,38,-16,46,0,38,18,14,24,-20,20],4);
   for(let i=-1;i<2;i++){sua(mano,[20,i*13-7,54,i*14-6,58,i*14+3,22,i*13+7],1);if(o.dedos)sua(o.dedos,[43,i*14-7,56,i*14-6,60,i*14,55,i*14+5,43,i*14+6],0)}});
  sua(k,[-r*.8,-r*.7,0,-r,L*.5,-r*.86,L,-r*.62,L+6,0,L,r*.62,L*.5,r*.86,0,r,-r*.8,r*.7],5)})}
/* Cuerpo entero. Origen: entre los pies. brazos: punto donde va cada mano */
function persona(o,t){
 const {x=0,y=0,s=1,ropa=P.lila,ropa2=P.lila2,pant=P.noche,piel=P.piel,atras=false}=o,b=Math.sin(t*2.3+(o.fase||0))*3,sol=o.solloza?Math.abs(Math.sin(t*7))*10:0;
 en(x,y,s,o.inc||0,()=>{
  if(!o.sentado){pap(pant,[-62,-240,-4,-240,-10,-14,-60,-14],4);pap(pant,[4,-240,64,-240,62,-14,12,-14],4);
   sua(P.tinta,[-82,-14,-56,-30,-8,-24,-6,2,-80,4],4);sua(P.tinta,[8,-24,56,-30,84,-14,82,4,8,2],4)}
  const br=i=>{const m=(o.manos||[])[i]||(i?[104,-262]:[-104,-262]);manga(i?ropa:ropa2,(i?82:-82),-474+b+sol,m[0],m[1]+b,34,piel,{dedos:(o.dedos||[])[i],giro:(o.giros||[])[i]})};
  if(o.detras)[0,1].forEach(i=>o.detras[i]&&br(i));
  sua(ropa,[-92,-232,-112,-360,-108,-486,-66,-532,0,-542,66,-532,108,-486,112,-360,96,-232,0,-222],8);
  if(!atras){if(o.traje==='uniforme'){pap(P.petroleo2,[-30,-540,0,-470,32,-540,20,-552,-18,-552],2);pap(P.noche,[-9,-522,11,-522,16,-420,1,-398,-13,-420],1);for(const Y of[-370,-320,-270])ova(P.ocre,2,Y+b,8,8,1);pap(P.ocre,[-78,-462,-40,-462,-44,-420,-59,-408,-75,-420],2)}
   if(o.traje==='pieles'){sua(P.gris,[-120,-500,-64,-556,0,-520,66,-556,122,-498,86,-420,46,-300,30,-228,-26,-228,-44,-310,-86,-420],6);pap(P.hueso,[-24,-528,26,-528,14,-400,-10,-400],1)}
   if(o.traje==='cuello')rec(ropa2,-48,-570,98,46,2);
   if(o.traje==='panuelo'){sua(P.vino,[-60,-548,0,-528,62,-548,54,-512,0,-496,-54,-512],3)}
   if(o.traje==='broche')ova(P.ocre,-46,-470,13,13,2)}
  en(o.cabX||0,-634+b*.6+sol,o.cab||1,(o.ladea||0)+(o.solloza?Math.sin(t*14)*.02:0),()=>{rec(piel,-26,78,54,44,0);
   if(atras){ova(piel,-86,8,17,25,3);ova(piel,86,8,17,25,3);sua(o.calva?piel:o.pelo||P.tinta,[-84,-58,-42,-106,20,-110,72,-82,88,-10,80,58,44,98,-6,108,-54,96,-84,48],7);
    if(o.calva)sua(o.pelo||P.gris,[-88,-20,-60,22,0,34,62,22,90,-20,84,58,44,98,-6,108,-54,96,-84,52],2);if(['gorra','chistera','pluma'].includes(o.gorro))pelos[o.gorro](o.pelo||P.tinta);if(o.gorro==='mono')ova(o.pelo,0,-124,36,32,3)}
   else{cara({...o,piel},t);if(o.gorro)pelos[o.gorro](o.pelo||P.gris2);if(o.gafas==='sol'){for(const X of[-34,36])pap(P.tinta,[X-31,-24,X+30,-26,X+24,14,X-22,15],2);tra([-88,-16,88,-16],7,P.tinta,false)}else if(o.gafas)for(const X of[-32,34]){c.save();c.lineWidth=7;c.strokeStyle=P.tinta;c.stroke(molde([X-25,-8,X-16,-29,X+3,-33,X+22,-22,X+26,-3,X+15,17,X-5,21,X-22,10],true));c.restore()}}});
  [0,1].forEach(i=>!(o.detras&&o.detras[i])&&br(i));
 })}
const VIGILANTE={ropa:P.petroleo,ropa2:P.petroleo2,pant:P.noche,gorro:'gorra',bigote:P.gris,ceja:P.gris2,traje:'uniforme',fase:.4};
const LLORON={ropa:P.lila,ropa2:P.lila2,pant:P.vino2,gorro:'calvo',calva:true,pelo:P.gris,ceja:P.gris,traje:'panuelo',piel:'#F0CDB6',fase:2.1,dedos:[null,P.TRUCO]};
function gota(x,y,s,a=0){en(x,y,s,a,()=>sua(P.agua,[0,-26,13,2,11,17,0,23,-11,17,-13,2],3))}
/* chorros de lágrimas de papel a los dos lados de la cabeza */
function lagrimas(x,y,t,s=1,fuerza=1,n=9){for(const l of[-1,1])for(let i=0;i<n;i++){const u=((t*.95+i/n+(l>0?.06:0))%1),v=u*1.05;
  gota(x+l*(58+v*150*fuerza)*s,y+(-v*150*fuerza+v*v*470)*s,s*(.75+.5*azar(i+'g'+l)())*Math.min(1,(1-u)*7),-l*(.9-v*1.0))}}

/* ---------- cuadros ---------- */
function brocha(k,p,g,a=1){c.save();c.globalAlpha=a;const r=azar(p.join());for(let i=0;i<7;i++){c.strokeStyle=k;c.lineWidth=g*(.2+r()*.24);c.lineCap='round';c.save();c.translate((r()-.5)*g*.75,(r()-.5)*g*.75);c.stroke(molde(p,true,false));c.restore()}c.restore()}
function lienzoCabra(o={}){ // 700x560, centrado
 const N=P.TRUCO,D=P.TRUCO2;rec('#BFD8D2',-350,-280,700,560,0);c.save();c.beginPath();c.rect(-350,-280,700,560);c.clip();
 for(let i=0;i<9;i++)brocha('#A9CBC7',[-360,-250+i*42,-100,-262+i*44,140,-240+i*40,370,-256+i*43],26,.55);
 for(let i=0;i<6;i++)brocha(i%2?'#7F9A5C':'#93AC68',[-370,150+i*26,-90,170+i*22,160,138+i*28,370,176+i*20],34,.9);
 ova('#F2DE92',262,-196,48,44);
 const pt=[[-170,60,-184,150,-176,226],[-104,72,-90,150,-104,238],[-26,76,-44,140,-22,214],[44,72,62,150,48,232],[112,56,130,140,150,206]];
 pt.forEach((q,i)=>{const w=[38,30,46,28,36][i];brocha(D,q,w);brocha(N,q,w*.8);const [fx,fy]=q.slice(-2);sua(P.tinta,[fx-22,fy-6,fx+20,fy-8,fx+26,fy+14,fx-24,fy+15],0)});
 sua(N,[-226,-30,-190,-86,-70,-98,60,-84,146,-70,170,-10,146,68,40,92,-90,96,-200,72],0);
 for(let i=0;i<9;i++)brocha(i%2?D:'#FF8147',[-196+i*38,-66+(i%3)*8,-206+i*39,0,-184+i*37,64],15,.7);
 brocha(N,[-212,-40,-262,-74,-250,-112],20);
 brocha(N,[128,-24,176,-90,196,-128],70);
 sua(N,[148,-190,196,-222,262,-206,300,-160,316,-112,282,-84,214,-92,160,-120],0);
 brocha(D,[170,-176,220,-196,268,-178],15,.55);
 sua(D,[150,-184,96,-196,72,-170,104,-150,154,-158],0);sua(D,[262,-206,318,-236,336,-212,300,-184,272,-184],0);
 brocha('#6B5140',[186,-214,166,-262,120,-268],19);brocha('#6B5140',[236,-216,252,-270,300,-262],15);
 ova(P.hueso,204,-160,25,28);ova(P.hueso,264,-168,17,15);const g=o.ojos||0;ova(P.tinta,196+g,-150,9,10);ova(P.tinta,270-g,-172,6,6);
 tra([224,-116,256,-104,300,-124],6,P.vino2);for(let i=0;i<4;i++)rec(P.hueso,234+i*13,-111-Math.abs(i-1.5),10,13,0);
 brocha('#6B5140',[232,-84,226,-50,240,-22],22);
 c.restore();garabato(-262,250,.62)}
function garabato(x,y,s,q=1){en(x,y,s,-.04,()=>{c.save();c.beginPath();c.rect(-100,-90,250*q,180);c.clip();tra([-78,22,-60,-46,-40,16,-22,-30,-10,20,8,-10,26,14,46,-34,52,20,74,-2,98,8],9,P.tinta);tra([-88,40,20,30,120,40],6,P.tinta);c.restore()})}
function lienzoBurro(o={}){rec('#E8D9A8',-350,-280,700,560,0);c.save();c.beginPath();c.rect(-350,-280,700,560);c.clip();
 for(let i=0;i<9;i++)brocha('#DCCB92',[-360,-250+i*42,-100,-262+i*44,140,-240+i*40,370,-256+i*43],26,.55);
 for(let i=0;i<5;i++)brocha(i%2?'#93AC68':'#7F9A5C',[-370,180+i*26,-90,200+i*22,160,170+i*28,370,206+i*20],34,.9);
 const N=P.TRUCO,D=P.TRUCO2;
 [[-150,226],[-80,238],[30,220],[90,236]].forEach(([x,y],i)=>{brocha(N,[x,70,x+6,150,x+(i%2?10:-10),y],36);sua(P.tinta,[x-26,y-6,x+18,y-8,x+24,y+14,x-26,y+15],0)});
 sua(N,[-210,-20,-170,-70,-40,-66,90,-72,130,-10,108,82,0,100,-130,96,-206,60],0);for(let i=0;i<8;i++)brocha(i%2?D:'#FF8147',[-180+i*38,-46,-190+i*39,10,-170+i*37,70],15,.7);
 brocha(N,[92,-20,140,-70,160,-110],80);sua(N,[112,-160,170,-190,232,-160,292,-84,284,-40,226,-34,150,-70],0);
 const m=o.orejas||0;for(const [x,a] of[[126,-.38],[168,-.02],[208,.36]])en(x,-168,1,a+m*Math.sin(a*9),()=>{sua(N,[-20,6,-26,-60,-4,-112,20,-60,20,6],0);sua(P.rosa,[-8,-6,-12,-52,-3,-84,8,-52,8,-6],0)});
 ova(P.hueso,184,-120,24,26);ova(P.hueso,228,-128,15,13);ova(P.tinta,192,-112,9,10);ova(P.tinta,222,-130,6,6);ova(P.tinta,266,-68,6,8);tra([216,-44,248,-36,284,-52],6,P.vino2);
 c.restore();garabato(-262,250,.62)}
function marco(f,s=1){en(0,0,s,0,()=>{pap(P.ocre2,[-414,-344,414,-344,414,344,-414,344],16);pap(P.ocre,[-400,-330,400,-330,400,330,-400,330],2);pap(P.ocre2,[-364,-294,364,-294,364,294,-364,294],0);f();
 for(const [x,y] of[[-385,-315],[385,-315],[-385,315],[385,315]])ova(P.ocre2,x,y,34,34,5)&&ova(P.ocre,x,y,19,19,1)})}

/* ---------- decorados ---------- */
function sala(suelo=1330,x=0){c.fillStyle=P.pared;c.fillRect(-300,-300,W+600,H+600);
 for(let i=-3;i<12;i++)pap(P.pared2,[i*130+x-6,-300,i*130+x+40,-300,i*130+x+40,suelo,i*130+x-6,suelo],0);
 rec(P.crema,-300,suelo-46,W+600,50,8);rec(P.suelo,-300,suelo,W+600,900,0);
 for(let i=0;i<7;i++)tra([-300,suelo+18+i*i*22,W+300,suelo+18+i*i*22],4,'rgba(60,30,22,.22)',false)}
function silla(x,y,s,a=0){en(x,y,s,a,()=>{for(const X of[-70,62])rec(P.vino2,X,-140,16,142,4);rec(P.vino,-76,-352,14,216,4);rec(P.vino,66,-352,14,216,4);pap(P.vino,[-82,-356,84,-356,80,-288,-78,-288],5);pap(P.vino,[-92,-160,94,-160,104,-126,-100,-126],6)})}
function papelera(x,y,s,a=0){en(x,y,s,a,()=>{sua(P.gris2,[-156,-350,0,-372,156,-350,150,-322,0,-312,-150,-322],4);pap(P.gris2,[-142,-336,142,-336,116,0,-116,0],10);for(const X of[-84,-28,28,84])tra([X,-300,X*.86,-24],8,'rgba(36,31,32,.35)',false)})}
function cartel(txt,x,y,s,a,k=P.hueso,kt=P.tinta){en(x,y,s,a,()=>{const w=62+txt.length*41;pap(k,[-w/2,-56,w/2,-60,w/2-5,56,-w/2+4,60],9);letra(txt,0,5,76,kt,{max:w-44})})}

/* ---------- subtítulos en tira de papel ---------- */
function subtitulo(gr,t){if(!gr)return;const g=gr.p;c.font='700 74px Rotulo';const an=g.map(p=>c.measureText(p.w).width),esp=20;
 const fil=[[]];let w=0;g.forEach((p,i)=>{if(w+an[i]>800&&fil.at(-1).length){fil.push([]);w=0}fil.at(-1).push(i);w+=an[i]+esp});
 const e=.86+.14*rebote(gr.a,gr.a+.17,t);
 fil.forEach((f,n)=>{const aw=f.reduce((s,i)=>s+an[i]+esp,-esp);en(W/2-30,1440+n*112,e,(n%2?.011:-.011),()=>{pap(P.hueso,[-aw/2-36,-51,aw/2+34,-55,aw/2+40,50,-aw/2-32,54],9);
  let x=-aw/2;f.forEach(i=>{const ya=t>=g[i].a-.04;letra(g[i].w,x,5,74,ya?P.tinta:'#A69C8E',{al:'left'});x+=an[i]+esp})})})}
function fibraEncima(k){c.save();c.setTransform(1,0,0,1,0,0);const r=azar('f'+k),x=-Math.floor(r()*300),y=-Math.floor(r()*300);c.globalAlpha=.95;for(let i=0;i<2;i++)for(let j=0;j<3;j++)c.drawImage(FIBRA,x+i*900,y+j*900);
 const v=c.createRadialGradient(W/2,H*.45,500,W/2,H*.45,1250);v.addColorStop(0,'rgba(40,18,12,0)');v.addColorStop(1,'rgba(40,18,12,.30)');c.globalAlpha=1;c.fillStyle=v;c.fillRect(0,0,W,H);c.restore()}
