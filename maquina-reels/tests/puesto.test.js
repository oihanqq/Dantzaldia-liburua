const t=require('node:test'),a=require('node:assert'),{numero,mensual,puesto}=require('../web/puesto.js'),I=require('../datos/ine.json'),N=I.ccaa['Total Nacional'];
t('lee cifras españolas',()=>{for(const[s,v]of[['1.800',1800],['1800,5',1800.5],['24.000 €',24000],['1 800',1800],['1.234.567',1234567]])a.equal(numero(s),v);for(const s of['','abc','-5','1.2.3'])a.ok(isNaN(numero(s)))});
t('pagas',()=>{a.equal(mensual(24000,1),2000);a.equal(mensual(1200,14),1400);a.equal(mensual(1500,12),1500)});
t('la mediana es el puesto 50 y cada límite su decil',()=>{I.limites.slice(0,8).forEach((l,i)=>a.equal(puesto(l,I.limites,N).n,(i+1)*10))});
t('bordes',()=>{a.deepEqual(puesto(900,I.limites,N),{borde:'bajo',hasta:10});a.deepEqual(puesto(4306.3,I.limites,N),{borde:'alto',hasta:10})});
t('más sueldo nunca baja de puesto, en ninguna zona ni edad',()=>{for(const p of[...Object.values(I.ccaa),...Object.values(I.edad)]){let u=0;for(let m=1084;m<4306;m+=7){const n=puesto(m,I.limites,p).n;a.ok(n>=u&&n<=100);u=n}}});
