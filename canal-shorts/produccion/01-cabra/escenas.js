/* 01 · La cabra. Cada escena recibe: t (segundos desde que empieza), T (duración) y q('palabra') = segundo en que se dice. */
const cuadroCabra=(x,y,s,o={})=>en(x,y,s,o.a||0,()=>marco(()=>lienzoCabra(o)));
const camara=(z,x,y,f,a=0)=>{c.save();c.translate(W/2,H/2);c.rotate(a);c.scale(z,z);c.translate(-x,-y);f();c.restore()};
const charco=(x,y,s)=>{ova(P.agua,x,y,210*s,34*s,3);ova(P.agua2,x-36*s,y-6,100*s,12*s,0)};
const lloronDetras=(x,y,s,t,o={})=>{lagrimas(x,y-640*s,t,s*1.05,1.1);persona({...LLORON,x,y,s,atras:true,solloza:true,manos:[[-128,-246],[116,-262]],giros:[1.2,1.3],...o},t)};

const ESCENAS={
llora(t,T,q){camara(1.0+.05*t/T,540,900+20*t/T,()=>{sala(1390);
  cuadroCabra(540,520,1.09);charco(540,1735,1.25+.1*t);lloronDetras(540,1760,1.17,t);
  const n=q('nueve');if(t>n-.1)en(842,985,rebote(n-.1,n+.2,t),.09,()=>{pap(P.hueso,[-106,-104,104,-108,110,100,-102,106],9);rec(P.vino,-104,-104,208,50,0);letra('DÍA',0,-79,42,P.hueso);letra('9',0,26,142)})})},

cabra(t,T,q){const m=q('mal'),z=q('cinco'),k=paso(m-.12,m+.2,t),v=paso(z-.15,z+.25,t);
 camara(mez(mez(1.52,2.35,k),1.62,v),mez(mez(560,690,k),500,v),mez(mez(800,690,k),850,v),()=>{sala(1390);cuadroCabra(540,800,1.09,{ojos:t>m?Math.sin((t-m)*5)*3:0});
  [[-176,210],[-104,218],[-22,200],[48,214],[150,196]].forEach(([x,y],i)=>{const e=rebote(z+i*.13,z+i*.13+.2,t);if(e>0)en(540+x*1.09,800+(y+44)*1.09,e*.78,(i%2?.1:-.1),()=>{ova(i===4?P.vino:P.hueso,0,0,43,43,7);letra(i+1,0,5,66,i===4?P.hueso:P.tinta)})})},(1-v)*k*-.035)},

vigilante(t,T,q){const v=q('viernes')-.35;
 if(t<v)camara(1.12+.03*t,540,960,()=>{sala(1390);cuadroCabra(180,560,.62);lloronDetras(205,1500,.62,t);
  persona({...VIGILANTE,x:610,y:2010,s:1.72,animo:'serio',habla:boca(t),mira:t>.9?-.9:0,manos:[[-60,-300],[54,-296]],giros:[.3,2.8]},t)});
 else{const u=t-v;camara(1.06+.03*u,540,960,()=>{sala(1250);const cae=rebote(0,.3,u);
  persona({...VIGILANTE,x:240,y:1700,s:1.1,animo:'cansado',mira:1,habla:boca(t),manos:[[-104,-262],[190,-330]]},t);
  papelera(700,1690,1.28*cae);cartel('VIERNES',702,1600,.95*cae,-.05,P.vino,P.hueso);
  const b=q('basura');en(700,800+paso(b-.1,b+.35,t)*230,1,.1*Math.sin(u*2.4),()=>{tra([-190,-150,0,-900,190,-150],7,P.tinta,false);cuadroCabra(0,30,.62)})})}},

pregunta(t,T,q){const u=q('usted'),l=q('llora');const f=t>l-.1;
 camara(f?mez(1.0,1.5,paso(l-.1,l+.35,t)):1.02,f?mez(540,745,paso(l-.1,l+.35,t)):540,f?mez(960,900,paso(l-.1,l+.35,t)):960,()=>{sala(1330);cuadroCabra(900,330,.62);
  persona({...VIGILANTE,x:mez(290,215,paso(l,l+.3,t)),y:1700,s:1.3,animo:t>u?'susto':'duda',mira:1,habla:t<u-.1?boca(t):0,manos:[[-104,-262],t<u?[172,-420]:[140,-500]]},t);
  charco(760,1712,1.3);persona({...LLORON,x:760,y:1700,s:1.3,animo:t>u-.1&&t<u+1.05?'pena':'llora',habla:t>u-.05&&t<u+1.15?boca(t):0,solloza:f,manos:[[-80,-330],[62,-500]],giros:[.2,-.6]},t);
  lagrimas(760,870,t,1.2,f?1.7:.55,f?14:7)})},

silla(t,T,q){const e=q('esposa'),s=q('traigo');camara(1.02,540,960,()=>{sala(1390);
  const p=rebote(.25,.6,t),fin=1-paso(s-.3,s,t);
  persona({...VIGILANTE,x:300,y:1740,s:1.25,animo:t<s?'pena':'serio',mira:t<s?.2:1,habla:boca(t),manos:t<s?[[-50,-300],[60,-470]]:[[-104,-262],[210,-330]]},t);
  if(p*fin>0){for(const [x,y,r] of[[455,860,20],[520,795,32]])ova(P.hueso,x,y,r*p*fin,r*p*fin,5);
   en(590,470,p*fin,.012*Math.sin(t*2),()=>{sua(P.hueso,[-390,-60,-370,-230,-230,-330,-40,-300,130,-350,320,-270,400,-100,370,120,250,250,60,230,-110,280,-300,220,-380,90],14);
    en(-165,205,.54,0,()=>{persona({...LLORON,animo:'feliz',traje:'cuello',ropa:P.noche,ropa2:P.gris2,dedos:[],manos:[[-104,-262],[112,-300]]},t)});
    en(130,20,.62,.03*Math.sin(t*5),()=>{c.save();c.beginPath();c.rect(-300,-262,660,510);c.clip();cabraSuelta();c.restore();
     sua(P.crema,[128,-214,190,-268,270,-240,250,-205,190,-210,150,-120,96,20,60,-30],4);for(let i=0;i<4;i++)ova([P.rosa,P.hueso][i%2],150+i*34,-226-Math.sin(i)*14,17,17,2)});
    if(t>e-.2)for(let i=0;i<4;i++){const h=((t-e+.2)*.6+i*.27)%1;corazon(-20+i*40,-120-h*160,.3+.2*h)}})}
  const x=mez(1500,770,rebote(s,s+.45,t));silla(x,1745,1.28,(1-paso(s,s+.5,t))*.12)})},

fila(t,T,q){const m=q('gente');camara(mez(1.12,1,paso(0,1.1,t)),540,960,()=>{sala(1330);cuadroCabra(540,440,.9);
  charco(540,1585,1);silla(540,1560,1.0);en(540,1490,1,0,()=>{lagrimas(0,-520,t,.8,1);persona({...LLORON,s:.86,atras:true,sentado:true,solloza:true,manos:[[-128,-246],[116,-262]]},t)});
  [[135,{ropa:P.oliva,ropa2:P.oliva2,gorro:'pluma',pelo:P.vino2}],[330,{ropa:P.noche,ropa2:P.petroleo2,gorro:'mono',pelo:P.tinta}],[770,{ropa:P.vino,ropa2:P.vino2,pelo:'#6B4A38',gorro:'corto'}],[960,{ropa:P.gris,ropa2:P.gris2,pelo:P.tinta,gorro:'chistera'}]].forEach(([x,o],i)=>{
   const r=m-.55+i*.17,e=rebote(r,r+.3,t);if(e>0)persona({...o,x,y:1905+(1-e)*620,s:1.06,atras:true,fase:i*1.3,ladea:(i%2?.09:-.09)*paso(m+.7,m+1.3,t),manos:[[-60,-330],[60,-330]],detras:[1,1]},t)})})},

critico(t,T,q){const k=q('un')-.1,n=q('quinta')-.45;
 if(t<k)camara(1.08+.04*t,540,960,()=>{sala(1390);cuadroCabra(850,420,.5);persona({x:520,y:2060,s:1.85,ropa:P.oliva,ropa2:P.oliva2,gorro:'pluma',pelo:P.vino2,ceja:P.vino2,traje:'broche',animo:'llora',solloza:true,manos:[[-90,-300],[62,-596+Math.sin(t*9)*9]]},t);
   en(520+118,2060-1.85*(604-Math.sin(t*9)*9),1.2,.2,()=>pap(P.hueso,[-62,-44,48,-58,66,44,-34,64],6));gota(400,1130+((t*1.4)%1)*230,1.4)});
 else if(t<n)camara(1.05+.04*(t-k),540,960,()=>{sala(1390);persona({x:540,y:2060,s:1.85,ropa:P.noche,ropa2:P.petroleo2,pelo:P.tinta,gorro:'corto',ceja:P.tinta,traje:'cuello',gafas:true,animo:'serio',mira:-.6,manos:[[-20,-330],[78,-352+Math.sin(t*16)*12]]},t);
   en(500,1440,1.5,-.08,()=>{pap(P.ocre,[-120,-90,92,-90,92,96,-120,96],8);for(let i=0;i<4;i++)tra([-96,-58+i*34,mez(-90,66,fij((t-k)*3-i*.7)),-58+i*34],5,P.tinta,false)})});
 else{const e=rebote(n,n+.32,t);camara(1,540,960,()=>{c.fillStyle=P.petroleo;c.fillRect(-100,-100,1300,2200);for(let i=0;i<13;i++)en(540,800,1,i*TAU/13+t*.05,()=>pap(P.petroleo2,[0,0,1700,-150,1700,150],0));
   en(540,800,e*(1+.03*(t-n)),mez(-1.6,-.045,e),()=>{pap(P.crema,[-440,-600,440,-608,448,560,-436,566],18);letra('EL DIARIO DEL ARTE',0,-535,84,P.tinta,{max:800});rec(P.tinta,-400,-480,800,8,0);
    en(0,-165,.98,0,()=>{rec(P.gris2,-372,-300,744,600,2);en(0,0,1.02,0,()=>lienzoCabra());const r=paso(n+.35,n+.8,t);if(r>0){c.save();c.lineWidth=15;c.strokeStyle=P.vino;c.lineCap='round';c.beginPath();c.ellipse(160,155,72,118,.1,-1,-1+TAU*r);c.stroke();c.restore()}});
    letra('«LA QUINTA PATA',0,235,112,P.vino,{max:790});letra('ES LA SOLEDAD»',0,350,112,P.vino,{max:790});for(let i=0;i<3;i++)rec(P.gris,-390,430+i*36,i===2?480:780,13,0)})})}},

cola(t,T,q){camara(1.03,540+30*t/T,960,()=>{c.fillStyle='#A9CBC7';c.fillRect(-200,-200,1600,2300);ova('#F2DE92',890,250,100,100,8);
  for(const [x,y,s] of[[180,300,1],[640,170,.8]])en(x+t*14,y,s,0,()=>sua(P.hueso,[-130,30,-100,-20,-40,-30,0,-64,60,-30,120,-20,140,30,0,42],8));
  rec(P.ocre2,-200,1260,1600,900,4);rec('#BFA06A',-200,1530,1600,700,8);
  pap(P.pared,[200,560,880,560,880,1290,200,1290],14);pap(P.vino,[150,570,540,380,930,570],12);rec(P.crema,176,560,728,44,8);
  letra('GALERÍA',540,500,80,P.crema);for(const x of[250,390,650,790])rec(P.crema,x-20,610,52,690,6);rec(P.vino2,470,860,150,440,2);cuadroCabra(545,735,.22);
  const g=[P.lila,P.vino,P.oliva,P.rosa,P.noche,P.gris,P.petroleo,P.ocre];
  const gente=(n,y,s,d,v)=>{for(let i=0;i<n;i++){const x=(d>0?-160:1240)+d*(((i*150*s*1.55)+t*v)%(n*150*s*1.55)),h=Math.abs(Math.sin(t*6+i))*9;persona({x,y:y-h,s,ropa:g[i%8],ropa2:P.noche,pant:P.tinta,piel:[P.piel,'#C99274','#F0CDB6','#8E5E48'][i%4],pelo:[P.tinta,P.gris,'#6B4A38',P.vino2][(i*3)%4],gorro:['corto','mono','corto','pluma','chistera','corto'][i%6],animo:i%3?'pena':'llora',mira:d,fase:i,manos:[[-96,-262],i%3?[96,-262]:[52,-560]]},t)}};
  gente(11,1370,.42,1,70);gente(9,1640,.62,-1,85);
  const e=rebote(.5,.85,t);persona({x:810,y:2010+(1-e)*700,s:1.0,ropa:P.ocre,ropa2:P.ocre2,gorro:'corto',pelo:P.tinta,ceja:P.tinta,animo:'feliz',mira:-1,manos:[[-150,-390],[104,-262]]},t);
  en(560,1665+(1-e)*700,.8,-.06,()=>{pap(P.hueso,[-190,-86,186,-92,190,86,-186,92],10);letra('PAÑUELOS',0,-28,82,P.vino,{max:330});letra('2 €',0,44,76)})})},

viernes(t,T,q){const d=q('voy'),m=q('millonario'),g=q('agarra')-.12;
 if(t<d-.12)camara(1+.05*t,540,960,()=>{c.fillStyle=P.vino;c.fillRect(-100,-100,1300,2200);const e=rebote(.02,.25,t);en(540,820,1.25*e,.02,()=>{pap(P.hueso,[-330,-370,326,-378,332,366,-326,372],18);rec(P.tinta,-326,-374,652,140,0);letra('VIERNES',0,-298,120,P.hueso,{max:560});papelera(0,300,1.15)})});
 else camara(mez(1.05,1.22,paso(g,g+.18,t)),540,mez(960,900,paso(g,g+.2,t)),()=>{sala(1700);const tir=t<g?Math.sin(t*11)*7:0;cuadroCabra(540,720+tir,1.16,{a:tir*.002});
  const w=paso(d,d+.5,t);manga(P.petroleo2,-60,1650,mez(-20,130,w),mez(1500,1000+tir,w),82,P.piel,{mano:2});
  manga(P.petroleo,1120,1720,mez(1100,800,w),mez(1560,1040+tir,w),82,P.piel,{mano:2});
  const k=rebote(g-.1,g+.14,t);if(k>0){const x=mez(1500,890,k),y=mez(650,1020,k);manga(P.gris,1500,560,x+60,y-150,96,null);en(x,y,1.9,2.25,()=>{sua(P.hueso,[-76,-44,-34,-48,-34,48,-76,44],5);sua('#F0CDB6',[-40,-36,24,-42,66,-28,76,0,66,28,24,40,-40,36],7);for(let i=-1;i<2;i++)sua('#F0CDB6',[44,i*21-11,98,i*22-10,104,i*22+4,46,i*21+11],2);
    rec(P.ocre,62,-14,17,30,2);pap(P.agua2,[70,-40,100,-20,92,12,58,14,46,-18],5);pap(P.hueso,[70,-32,84,-20,72,-6,60,-18],0)});
   for(let i=0;i<5;i++){const a=i*TAU/5+t,r=60+30*Math.sin(t*9+i);en(790+Math.cos(a)*r,1085+Math.sin(a)*r,.9,a,()=>pap(P.hueso,[0,-24,6,-6,24,0,6,6,0,24,-6,6,-24,0,-6,-6],2))}}})},

venta(t,T,q){camara(1.02,540,960,()=>{sala(1330);for(const x of[150,930])en(x,430,.4,0,()=>marco(()=>{rec(P.petroleo,-350,-280,700,560,0);ova(P.ocre,0,-20,120,150);rec(P.vino,-200,130,400,160,0)}));
  persona({ropa:P.vino,ropa2:P.vino2,traje:'pieles',gorro:'chistera',pelo:P.gris,bigote:P.hueso,ceja:P.hueso,animo:'feliz',x:540,y:1385,s:1.08,manos:[[-190,-560+Math.sin(t*8)*16],[190,-560-Math.sin(t*8)*16]]},t);
  const x=mez(-20,60,t/T),h=Math.abs(Math.sin(t*6))*10;for(const [X,m] of[[165,1],[915,-1]])persona({x:X+x,y:1700-h,s:1.18,ropa:P.tinta,ropa2:P.noche,pant:P.tinta,pelo:P.tinta,gorro:'corto',ceja:P.tinta,gafas:'sol',animo:'serio',mira:m,manos:[[-90,-300],[90,-300]]},t);
  cuadroCabra(540+x,1150-h,.76);
  const r=azar('billetes');for(let i=0;i<15;i++){const X=r()*1080,f=r(),v=.5+r()*.4,u=(t*v+f)%1;en(X+Math.sin(t*3+i)*30,-80+u*2050,.95,Math.sin(t*4+i)*.8,()=>{pap('#A9B58A',[-68,-34,68,-34,68,34,-68,34],5);ova('#7F8F63',0,0,20,20,0);letra('€',0,3,34,P.hueso)})}})},

firma(t,T,q){const p=q('pide'),f=q('firma')-.1;
 if(t<f)camara(1.05+.03*t,540,960,()=>{sala(1390);rec('#E9CDBE',230,380,620,480,0);tra([540,350,540,375],7);
  const s=paso(p-.15,p+.15,t);persona({...LLORON,x:540,y:2060,s:1.85,animo:t<p?'pena':'serio',mira:t<p?0:.8,manos:[[-96,-250],t<p?[50,-600+Math.sin(t*9)*8]:[150,mez(-560,-400,s)]],giros:[0,t<p?0:-.3]},t);
  if(t<p)en(650,2060-1.85*600+Math.sin(t*9)*8,1.2,.15,()=>pap(P.hueso,[-62,-44,48,-58,66,44,-34,64],6));
  else{const e=rebote(p+.15,p+.4,t);manga(P.petroleo,1250,1500,mez(1200,1010,e),mez(1500,1330,e),62,P.piel,{giro:.2});en(mez(1200,930,e),mez(1480,1300,e),1.35,-.7,()=>{rec(P.noche,-90,-11,150,22,4);pap(P.ocre,[60,-11,92,0,60,11],1)})}});
 else{const u=t-f,z=paso(0,T-f,u);camara(mez(1.0,1.12,z),mez(520,530,z),mez(900,930,z),()=>{c.fillStyle=P.vino2;c.fillRect(-100,-100,1300,2200);for(let i=0;i<9;i++)tra([-100,60+i*230,1200,90+i*230],7,'rgba(255,220,200,.10)',false);
  en(500,830,1.15,-.04,()=>{pap(P.hueso,[-390,-520,390,-528,396,420,-384,426],16);letra('RECIBO',0,-430,128);rec(P.tinta,-330,-350,660,7,0);letra('1 cabra',-330,-270,82,P.tinta,{al:'left'});letra('5 patas',-330,-175,82,P.tinta,{al:'left'});letra('PAGADO',150,-215,92,P.vino,{max:280});rec(P.gris,-330,250,640,6,0);garabato(-120,160,1.9,fij(u/.9))});
  const k=fij(u/.9),px=mez(200,560,k)+Math.sin(u*26)*10*(k<1),py=1010+Math.sin(u*31)*34*(k<1)-k*4+(k>=1?-50:0);en(px+150,py-20,1,0,()=>{en(-54,20,1.6,-.62,()=>{pap(P.ocre,[-60,0,-28,-11,-28,11],1);rec(P.noche,-28,-11,190,22,5)});
   manga(P.lila,520,620,120,120,96,null);en(70,66,2.3,3.75,()=>{sua(LLORON.piel,[-46,-34,20,-38,54,-22,58,6,44,32,8,40,-46,34],7);for(let i=-1;i<2;i++){sua(LLORON.piel,[36,i*19-11,80,i*17-10,86,i*17+4,38,i*19+10],2);sua(P.TRUCO,[64,i*17-10,81,i*17-10,88,i*17+1,79,i*17+9,63,i*17+8],0)}})})})}},

era(t,T,q){const a=q('pintado')-.3;
 if(t<a){const u=t/a;camara(mez(2.5,2.25,u),325,1000,()=>{sala(1390);cuadroCabra(540,720,1.16)},-.02);
  const e=rebote(.45,.75,t);en(540,mez(2300,1205,e),1,.03,()=>{pap(P.hueso,[-430,-150,436,-158,430,160,-426,154],16);letra('RECIBO',-265,-10,80);garabato(120,20,2.35)});}
 else{const u=t-a;camara(1.02+.05*paso(0,.9,u),540,960,()=>{sala(1390);rec('#E9CDBE',300,250,480,370,0);
  persona({...VIGILANTE,x:330,y:2110,s:1.62,animo:'susto',mira:.9,manos:[[-118,-640],[104,-262]]},t);
  const p=rebote(.02,.3,u);for(const [x,y,r] of[[520,955,20],[590,890,34]])ova(P.hueso,x,y,r*p,r*p,5);
  en(590,480,p*1.13,.01*Math.sin(u*2),()=>{sua(P.hueso,[-420,-60,-400,-240,-240,-340,-40,-310,130,-360,330,-280,420,-100,390,130,260,270,60,250,-110,300,-310,240,-410,90],14);
   for(const X of[-20,270])tra([X,60,X+(X<0?-40:40),238],13,P.vino2,false);en(125,-60,.53,.02,()=>marco(()=>lienzoCabra()));
   en(-245,250,.72,0,()=>{persona({...LLORON,animo:'feliz',mira:1,manos:[[-104,-262],[200,-470+Math.sin(t*12)*26]],giros:[0,-.3]},t);en(222,-486+Math.sin(t*12)*26,1,1.15,()=>{sua(P.vino,[-9,-10,9,-10,12,92,-12,92],3);rec(P.gris,-15,-40,30,32,2);sua(P.TRUCO,[-17,-38,-13,-80,0,-104,14,-78,17,-38],2)})})})})}},

burro(t,T,q){const e=q('está')-.1,o=q('orejas'),m=q('pedido')-.3;
 camara(t<m?mez(1.0,1.05,t/m):1.0,540,mez(900,940,paso(m-.1,m+.2,t)),()=>{sala(1390);
  en(540,520,1.09,0,()=>marco(()=>lienzoBurro({orejas:t>o-.1?Math.sin((t-o)*13)*.09*Math.max(0,1-(t-o)/1.2):0})));
  const s=paso(m,m+.35,t);if(t<m){charco(540,1735,.6+.35*t);lloronDetras(540,1760,1.17,t)}
  else{charco(540,1735,1.25);lloronDetras(mez(540,390,s),1760,1.17,t,{manos:[[-128,-246],[mez(116,190,s),mez(-262,-400,s)]],giros:[1.2,0]});
   persona({...VIGILANTE,x:mez(1400,880,s),y:1830,s:1.22,animo:'cansado',mira:t>m+1?0:-1,habla:boca(t),manos:[[-140,-330],[104,-262]]},t);silla(mez(1220,690,s),1850,.98,-.05)}})}
};
function cabraSuelta(){const f=c.fillRect;const g=document.createElement('canvas');g.width=700;g.height=560;const v=c;c=g.getContext('2d');c.translate(350,280);c.beginPath();
 const N=P.TRUCO,D=P.TRUCO2;[[-170,60,-184,150,-176,226],[-104,72,-90,150,-104,238],[-26,76,-44,140,-22,214],[44,72,62,150,48,232],[112,56,130,140,150,206]].forEach((p,i)=>{brocha(D,p,36);brocha(N,p,28)});
 sua(N,[-226,-30,-190,-86,-70,-98,60,-84,146,-70,170,-10,146,68,40,92,-90,96,-200,72],0);brocha(N,[-212,-40,-262,-74,-250,-112],20);brocha(N,[128,-24,176,-90,196,-128],70);
 sua(N,[148,-190,196,-222,262,-206,300,-160,316,-112,282,-84,214,-92,160,-120],0);sua(D,[150,-184,96,-196,72,-170,104,-150,154,-158],0);
 ova(P.hueso,204,-160,25,28);ova(P.hueso,264,-168,17,15);ova(P.tinta,198,-150,9,10);ova(P.tinta,268,-172,6,6);tra([224,-116,256,-104,300,-124],6,P.vino2);brocha('#6B5140',[232,-84,226,-50,240,-22],22);
 c=v;c.save();c.shadowColor='rgba(45,22,14,.3)';c.shadowOffsetY=6;c.shadowBlur=8;c.drawImage(g,-350,-280);c.restore()}
function corazon(x,y,s){en(x,y,s,0,()=>sua(P.rosa,[0,46,-46,4,-50,-34,-24,-50,0,-28,24,-50,50,-34,46,4],3))}
