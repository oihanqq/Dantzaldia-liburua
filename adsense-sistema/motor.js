/* Cálculos de la web: vivienda de uso propio, años atrasados, alquiler, venta y compra.
   Fuentes: Ley IRNR, LIRPF art. 85 y DA 55.ª, LGT arts. 26, 27, 66 y 67, RDL 29/2026, Manual de no residentes
   de la Agencia Tributaria (dic. 2026) y Tributación Autonómica 2026 (Hacienda). No cubre País Vasco ni Navarra. */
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
  /* ---------- Años atrasados (vivienda de uso propio) ----------
     LGT art. 27: 1 % + 1 % por mes completo; pasados 12 meses, 15 % + interés de demora desde el mes 13.
     Reducción del 25 % del recargo si se paga todo en plazo (27.5). Prescripción: 4 años (arts. 66 y 67). */
  var DEMORA = 0.040625, DIA = 86400000, PRIMER_ANIO = 2021, ULTIMO_ANIO_FIJO = 2026;
  function utc(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || "");
    if (!m) return null;
    var t = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return t.getUTCMonth() === +m[2] - 1 && t.getUTCDate() === +m[3] ? t : null;
  }
  function aniosAbiertos(presenta) {
    var y = utc(presenta).getUTCFullYear(), r = [];
    for (var a = Math.max(PRIMER_ANIO, y - 5); a <= Math.min(y - 1, ULTIMO_ANIO_FIJO); a++) r.push(a);
    return r;
  }
  function diasPropios(anio, compra) {
    var total = (Date.UTC(anio + 1, 0, 1) - Date.UTC(anio, 0, 1)) / DIA;
    if (!compra) return { dias: total, total: total };
    var dias = Math.round((Date.UTC(anio + 1, 0, 1) - compra.getTime()) / DIA);
    return { dias: Math.max(0, Math.min(total, dias)), total: total };
  }
  /* d: valor, revisado si|no|nose, cuota, tipo, compra (AAAA-MM-DD o ""), presenta (AAAA-MM-DD), anios [..] */
  function atrasados(d) {
    var f = utc(d.presenta), c = d.compra ? utc(d.compra) : null;
    if (!(d.valor > 0) || !isFinite(d.valor)) return { error: "valor" };
    if (!(d.cuota > 0 && d.cuota <= 100)) return { error: "cuota" };
    if (!f || f.getUTCFullYear() < 2026 || f.getUTCFullYear() > 2031) return { error: "presenta" };
    if (d.compra && (!c || c > f)) return { error: "compra" };
    var abiertos = aniosAbiertos(d.presenta), elegidos = abiertos.filter(function (a) { return d.anios.indexOf(a) >= 0; });
    if (!elegidos.length) return { error: "anios" };
    function lado(pct) {
      var t = { filas: [], cuota: 0, recargo: 0, reducido: 0, interes: 0 };
      elegidos.forEach(function (a) {
        var dp = diasPropios(a, c), cuota = centimos(d.valor * pct * (dp.dias / dp.total) * (d.cuota / 100) * d.tipo);
        var meses = (f.getUTCFullYear() - (a + 1)) * 12 + f.getUTCMonth() - 12, tarde = f.getTime() > Date.UTC(a + 1, 11, 31);
        var p = !tarde ? 0 : meses >= 12 ? 0.15 : (1 + meses) / 100;
        var dias = tarde && meses >= 12 ? Math.round((f.getTime() - Date.UTC(a + 2, 11, 31)) / DIA) : 0;
        var x = { anio: a, cuota: cuota, pct: p, recargo: centimos(cuota * p), interes: centimos(cuota * DEMORA * dias / 365), dias: dp.dias };
        x.reducido = centimos(x.recargo * 0.75);
        t.filas.push(x);
        ["cuota", "recargo", "reducido", "interes"].forEach(function (k) { t[k] = centimos(t[k] + x[k]); });
      });
      t.total = centimos(t.cuota + t.reducido + t.interes);
      t.totalSin = centimos(t.cuota + t.recargo + t.interes);
      return t;
    }
    var min = lado(d.revisado === "no" ? 0.02 : 0.011), max = d.revisado === "nose" ? lado(0.02) : min;
    return { min: min, max: max, abiertos: abiertos };
  }

  /* ---------- Alquiler (ejercicio 2026): Ley IRNR arts. 24 y 25 ---------- */
  function alquiler(d) {
    if (!(d.ingresos > 0) || !isFinite(d.ingresos)) return { error: "ingresos" };
    if (!(d.gastos >= 0) || !isFinite(d.gastos)) return { error: "gastos" };
    if (!(d.alquilados >= 1 && d.alquilados <= 365)) return { error: "alquilados" };
    if (!(d.valor > 0) || !isFinite(d.valor)) return { error: "valor" };
    if (!(d.cuota > 0 && d.cuota <= 100)) return { error: "cuota" };
    var q = d.cuota / 100, ue = d.tipo === 0.19, neto = Math.max(0, d.ingresos - d.gastos);
    var propio = 365 - d.alquilados, pmin = d.revisado === "no" ? 0.02 : 0.011, pmax = d.revisado === "si" ? 0.011 : 0.02;
    var imp = function (p) { return centimos(d.valor * p * propio / 365 * q * d.tipo); };
    var renta = centimos((ue ? neto : d.ingresos) * q * d.tipo);
    return { renta: renta, propioMin: imp(pmin), propioMax: imp(pmax), dias: propio,
      min: centimos(renta + imp(pmin)), max: centimos(renta + imp(pmax)),
      siSupremo: ue ? null : centimos(neto * q * d.tipo) };
  }

  /* ---------- Venta: 19 % de la ganancia; el comprador retiene el 3 % del precio ---------- */
  function sumaMeses(t, n) {
    var y = t.getUTCFullYear(), m = t.getUTCMonth() + n, fin = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
    return new Date(Date.UTC(y, m, Math.min(t.getUTCDate(), fin)));
  }
  function venta(d) {
    var n = ["precio", "gventa", "coste", "gcompra", "mejoras", "amort"];
    for (var i = 0; i < n.length; i++) if (!(d[n[i]] >= 0) || !isFinite(d[n[i]])) return { error: n[i] };
    if (!(d.precio > 0)) return { error: "precio" };
    if (!(d.coste > 0)) return { error: "coste" };
    if (!(d.cuota > 0 && d.cuota <= 100)) return { error: "cuota" };
    var f = utc(d.fecha), q = d.cuota / 100;
    if (!f) return { error: "fecha" };
    var g = (d.precio - d.gventa - (d.coste + d.gcompra + d.mejoras - d.amort)) * q;
    var cuota = centimos(Math.max(0, g) * 0.19), ret = centimos(d.precio * 0.03 * q), iso = function (t) { return t.toISOString().slice(0, 10); };
    return { ganancia: centimos(g), impuesto: cuota, retencion: ret, saldo: centimos(cuota - ret), desde: iso(sumaMeses(f, 1)), hasta: iso(sumaMeses(f, 4)) };
  }

  /* ---------- Compra: tipos generales de 2026 (Ministerio de Hacienda, Tributación Autonómica 2026) ----------
     Tramos marginales [hasta, tipo]. salto: por encima de ese precio, un solo tipo sobre todo. ajd: documento notarial. */
  var F = Infinity, REGIONES = {
    andalucia: { t: [[F, 7]], ajd: 1.2 }, aragon: { t: [[400000, 8], [450000, 8.5], [500000, 9], [750000, 9.5], [F, 10]], ajd: 1.5 },
    asturias: { t: [[300000, 8], [500000, 9], [F, 10]], ajd: 1.2, dudosa: true },
    baleares: { t: [[400000, 8], [600000, 9], [1000000, 10], [2000000, 12], [F, 13]], ajd: [[999999.99, 1.5], [F, 2]] },
    canarias: { t: [[F, 6.5]], ajd: null }, cantabria: { t: [[F, 9]], ajd: 1.5 },
    clm: { t: [[F, 9]], ajd: 1.5 }, cyl: { t: [[250000, 8], [F, 10]], ajd: 1.5 },
    cataluna: { t: [[600000, 10], [900000, 11], [1500000, 12], [F, 13]], ajd: 1.5 },
    valencia: { t: [[F, 9]], salto: [1000000, 11], ajd: 1.4 },
    extremadura: { t: [[360000, 8], [600000, 10], [F, 11]], ajd: 1.5 }, galicia: { t: [[F, 8]], ajd: 1.5 },
    larioja: { t: [[F, 7]], ajd: 1 }, madrid: { t: [[F, 6]], ajd: [[120000, 0.4], [180000, 0.5], [F, 0.75]] },
    murcia: { t: [[F, 7.75]], ajd: 1.5 }
  };
  function tramos(base, t) {
    var r = 0, desde = 0;
    t.forEach(function (x) { if (base > desde) r += (Math.min(base, x[0]) - desde) * x[1] / 100; desde = x[0]; });
    return r;
  }
  function tipoUnico(base, t) { return t.filter(function (x) { return base <= x[0]; })[0][1]; }
  function compra(d) {
    var r = REGIONES[d.region];
    if (!r) return { error: "region" };
    if (!(d.precio > 0) || !isFinite(d.precio)) return { error: "precio" };
    if (!(d.otros >= 0 && d.otros <= 20)) return { error: "otros" };
    var x = { iva: 0, ajd: 0, itp: 0, itpMax: 0, otros: centimos(d.precio * d.otros / 100) };
    if (d.nueva) {
      if (r.ajd === null) return { error: "canarias" };
      x.iva = centimos(d.precio * 0.1);
      x.ajd = centimos(d.precio * (Array.isArray(r.ajd) ? tipoUnico(d.precio, r.ajd) : r.ajd) / 100);
    } else {
      x.itp = centimos(r.salto && d.precio > r.salto[0] ? d.precio * r.salto[1] / 100 : tramos(d.precio, r.t));
      x.itpMax = r.dudosa ? centimos(d.precio * tipoUnico(d.precio, r.t) / 100) : x.itp;
    }
    x.min = centimos(x.iva + x.ajd + x.itp + x.otros);
    x.max = centimos(x.iva + x.ajd + (d.nueva ? 0 : x.itpMax) + x.otros);
    x.total = centimos(d.precio + x.max);
    return x;
  }
  var api = { calcula: calcula, escala2027: escala2027, calendario: calendario, PLAZOS: PLAZOS, atrasados: atrasados,
    aniosAbiertos: aniosAbiertos, alquiler: alquiler, venta: venta, compra: compra, REGIONES: REGIONES };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else raiz.Motor = api;
})(this);
