// Convierte lo que escribe la persona en euros. «1.800», «1800,50» y «1 800 €» valen.
function numero(s){s=s.replace(/[\s€]/g,'');if(/^\d{1,3}(\.\d{3})+(,\d+)?$/.test(s))s=s.replace(/\./g,'');s=s.replace(',','.');return /^\d+(\.\d+)?$/.test(s)?+s:NaN}
const mensual=(v,forma)=>forma==1?v/12:v*forma/12;
// limites: dónde empieza cada decil nacional (2 a 10). pesos: % de la zona o edad en cada decil.
function puesto(m,limites,pesos){
  if(m<limites[0])return{borde:'bajo',hasta:Math.round(pesos[0])};
  if(m>=limites[8])return{borde:'alto',hasta:Math.round(pesos[9])};
  let d=1;while(m>=limites[d])d++;
  const antes=pesos.slice(0,d).reduce((a,b)=>a+b,0),parte=(m-limites[d-1])/(limites[d]-limites[d-1]);
  return{n:Math.round(antes+parte*pesos[d])};
}
if(typeof module!='undefined')module.exports={numero,mensual,puesto};
