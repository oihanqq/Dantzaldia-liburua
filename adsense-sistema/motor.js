/* Impuesto de no residentes (modelo 210), vivienda de uso propio.
   Fuentes: LIRPF art. 85 (redacción 2026 y redacción desde 1-1-2027), RDL 29/2026
   (BOE-A-2026-20823) y Agencia Tributaria. No cubre alquiler, venta ni territorio foral. */
(function (raiz) {
  "use strict";
  var ESCALA_2027 = [[100000, 0.011], [500000, 0.015], [1000000, 0.02], [Infinity, 0.03]];
  var PLAZOS = {
    2025: ["2026-01-01", "2026-12-31"],
    2026: ["2027-04-01", "2027-12-31"],
    2027: ["2028-04-01", "2028-12-31"]
  };
  function escala2027(base) {
    var renta = 0, desde = 0;
    ESCALA_2027.forEach(function (t) {
      if (base > desde) renta += (Math.min(base, t[0]) - desde) * t[1];
      desde = t[0];
    });
    return renta;
  }
  function centimos(n) { return Math.round((n + Number.EPSILON) * 100) / 100; }
  function valida(d) {
    if (!PLAZOS[d.anio]) return "anio";
    if (!(d.valor > 0) || !isFinite(d.valor)) return "valor";
    if (!(d.dias >= 1 && d.dias <= 365)) return "dias";
    if (!(d.cuota > 0 && d.cuota <= 100)) return "cuota";
    if (!(d.otros >= 0) || !isFinite(d.otros)) return "otros";
    if (d.tipo !== 0.19 && d.tipo !== 0.24) return "tipo";
    return null;
  }
  /* d: anio, valor, sinCatastral, dias, cuota (%), otros (solo 2027), tipo, revisado: si|no|nose
     Devuelve {min, max, rentaMin, rentaMax}: min y max difieren solo si no se sabe el 1,1 % o 2 %. */
  function calcula(d) {
    var error = valida(d);
    if (error) return { error: error };
    var base = (d.sinCatastral ? d.valor * 0.5 : d.valor) * (d.dias / 365) * (d.cuota / 100);
    var a, b;
    if (d.anio >= 2027) {
      a = b = escala2027(base + d.otros);
    } else if (d.sinCatastral || d.revisado === "si") {
      a = b = base * 0.011;
    } else if (d.revisado === "no") {
      a = b = base * 0.02;
    } else {
      a = base * 0.011; b = base * 0.02;
    }
    return { rentaMin: centimos(a), rentaMax: centimos(b), min: centimos(a * d.tipo), max: centimos(b * d.tipo), plazo: PLAZOS[d.anio] };
  }
  function calendario(anio, titulo) {
    var p = PLAZOS[anio], f = function (s) { return s.replace(/-/g, ""); };
    var ev = function (dia, n) {
      return ["BEGIN:VEVENT", "UID:m210-" + anio + "-" + n + "@calculadora", "DTSTAMP:20261223T000000Z",
        "DTSTART;VALUE=DATE:" + f(dia), "SUMMARY:" + titulo + " " + anio, "END:VEVENT"].join("\r\n");
    };
    return ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//modelo210//ES", ev(p[0], 1), ev(p[1].slice(0, 5) + "12-01", 2), "END:VCALENDAR", ""].join("\r\n");
  }
  var api = { calcula: calcula, escala2027: escala2027, calendario: calendario, PLAZOS: PLAZOS };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else raiz.Motor210 = api;
})(this);
