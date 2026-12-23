// node --test adsense-sistema/tests/
const test = require("node:test"), assert = require("node:assert"), M = require("../motor.js");
const d = (x) => Object.assign({ anio: 2026, valor: 150000, sinCatastral: false, dias: 365, cuota: 100, otros: 0, tipo: 0.19, revisado: "si" }, x);
test("2026: 1,1 % y 2 %, tipos 19 % y 24 %", () => {
  assert.equal(M.calcula(d()).min, 313.5);
  assert.equal(M.calcula(d({ tipo: 0.24 })).min, 396);
  assert.equal(M.calcula(d({ revisado: "no" })).min, 570);
});
test("sin saber la revisión da los dos importes", () => {
  const r = M.calcula(d({ revisado: "nose" }));
  assert.deepEqual([r.min, r.max], [313.5, 570]);
});
test("escala 2027: importes acumulados que publica el BOE", () => {
  [[100000, 1100], [500000, 7100], [1000000, 17100], [1100000, 20100], [0, 0]].forEach(([b, r]) => assert.ok(Math.abs(M.escala2027(b) - r) < 1e-6));
  assert.equal(M.calcula(d({ anio: 2027 })).min, 351.5);
  assert.equal(M.calcula(d({ anio: 2027, tipo: 0.24 })).min, 444);
});
test("2027 suma otros inmuebles; 2026 no", () => {
  assert.equal(M.calcula(d({ anio: 2027, valor: 100000, otros: 50000 })).rentaMin, 1850);
  assert.equal(M.calcula(d({ valor: 100000, otros: 50000 })).rentaMin, 1100);
});
test("días, cuota y falta de valor catastral", () => {
  assert.equal(M.calcula(d({ dias: 73, cuota: 50 })).rentaMin, 165);
  assert.equal(M.calcula(d({ valor: 300000, sinCatastral: true, revisado: "no" })).rentaMin, 1650);
});
test("rechaza datos imposibles", () => {
  assert.equal(M.calcula(d({ valor: NaN })).error, "valor");
  assert.equal(M.calcula(d({ valor: -1 })).error, "valor");
  assert.equal(M.calcula(d({ dias: 366 })).error, "dias");
  assert.equal(M.calcula(d({ cuota: 0 })).error, "cuota");
  assert.equal(M.calcula(d({ otros: NaN })).error, "otros");
});
test("plazos oficiales y calendario", () => {
  assert.deepEqual(M.calcula(d()).plazo, ["2027-04-01", "2027-12-31"]);
  assert.match(M.calendario(2026, "x"), /DTSTART;VALUE=DATE:20270401/);
});

const a = (x) => Object.assign({ valor: 100000, revisado: "si", cuota: 100, tipo: 0.24, compra: "", presenta: "2027-02-10", anios: [2021, 2022, 2023, 2024, 2025, 2026] }, x);
test("atrasados: años abiertos y prescripción de cuatro años", () => {
  assert.deepEqual(M.aniosAbiertos("2026-12-31"), [2021, 2022, 2023, 2024, 2025]);
  assert.deepEqual(M.aniosAbiertos("2027-01-02"), [2022, 2023, 2024, 2025, 2026]);
});
test("atrasados: recargo por meses completos", () => {
  const pct = (presenta, anio) => M.atrasados(a({ presenta, anios: [anio] })).min.filas[0].pct;
  assert.equal(pct("2026-12-31", 2025), 0);
  assert.equal(pct("2027-01-15", 2025), 0.01);
  assert.equal(pct("2027-02-10", 2025), 0.02);
  assert.equal(pct("2027-12-15", 2025), 0.12);
  assert.equal(pct("2028-01-01", 2025), 0.15);
  assert.equal(pct("2026-12-23", 2024), 0.12);
});
test("atrasados: importes a mano, con interés solo desde el mes 13", () => {
  const f = (anio) => M.atrasados(a({ anios: [anio] })).min.filas[0];
  assert.deepEqual([f(2025).cuota, f(2025).recargo, f(2025).reducido, f(2025).interes], [264, 5.28, 3.96, 0]);
  assert.deepEqual([f(2024).recargo, f(2024).interes], [39.6, centi(264 * 0.040625 * 41 / 365)]);
  assert.equal(f(2023).interes, centi(264 * 0.040625 * 406 / 365));
  assert.equal(f(2026).pct, 0);
});
const centi = (n) => Math.round(n * 100) / 100;
test("atrasados: compra a mitad de año, bisiesto, rango y errores", () => {
  assert.equal(M.atrasados(a({ compra: "2025-07-02", anios: [2025] })).min.filas[0].dias, 183);
  assert.equal(M.atrasados(a({ anios: [2024] })).min.filas[0].cuota, 264);
  assert.equal(M.atrasados(a({ compra: "2025-07-02", anios: [2024] })).min.filas[0].cuota, 0);
  const r = M.atrasados(a({ revisado: "nose", anios: [2025] }));
  assert.deepEqual([r.min.cuota, r.max.cuota], [264, 480]);
  assert.equal(M.atrasados(a({ anios: [] })).error, "anios");
  assert.equal(M.atrasados(a({ presenta: "2027-02-30" })).error, "presenta");
  assert.equal(M.atrasados(a({ compra: "2030-01-01" })).error, "compra");
});
const q = (x) => Object.assign({ ingresos: 12000, gastos: 5000, alquilados: 73, valor: 100000, revisado: "si", cuota: 100, tipo: 0.24 }, x);
test("alquiler: bruto fuera de la UE, neto en la UE, y uso propio el resto", () => {
  const r = M.alquiler(q());
  assert.deepEqual([r.renta, r.propioMin, r.min, r.siSupremo], [2880, 211.2, 3091.2, 1680]);
  const u = M.alquiler(q({ tipo: 0.19 }));
  assert.deepEqual([u.renta, u.siSupremo], [1330, null]);
  assert.equal(M.alquiler(q({ tipo: 0.19, gastos: 20000 })).renta, 0);
  assert.equal(M.alquiler(q({ alquilados: 366 })).error, "alquilados");
});
const v = (x) => Object.assign({ precio: 300000, gventa: 10000, coste: 200000, gcompra: 20000, mejoras: 10000, amort: 0, cuota: 100, fecha: "2027-01-31" }, x);
test("venta: 19 %, retención del 3 % y plazo", () => {
  const r = M.venta(v());
  assert.deepEqual([r.ganancia, r.impuesto, r.retencion, r.saldo], [60000, 11400, 9000, 2400]);
  assert.deepEqual([r.desde, r.hasta], ["2027-02-28", "2027-05-31"]);
  assert.equal(M.venta(v({ precio: 200000 })).saldo, -6000);
  assert.equal(M.venta(v({ amort: 5000 })).ganancia, 65000);
});
const c = (region, precio, x) => M.compra(Object.assign({ region, precio, nueva: false, otros: 0 }, x));
test("compra: cuotas íntegras publicadas por Hacienda", () => {
  [["cataluna", 600000, 60000], ["cataluna", 900000, 93000], ["cataluna", 1500000, 165000], ["baleares", 400000, 32000], ["baleares", 600000, 50000],
   ["baleares", 1000000, 90000], ["baleares", 2000000, 210000], ["aragon", 450000, 36250], ["aragon", 500000, 40750], ["aragon", 750000, 64500],
   ["valencia", 1000000, 90000], ["valencia", 1000001, 110000.11], ["madrid", 300000, 18000], ["murcia", 200000, 15500], ["cyl", 300000, 25000], ["extremadura", 400000, 32800]]
    .forEach(([r, p, e]) => assert.equal(c(r, p).itp, e, r + p));
  assert.deepEqual([c("asturias", 400000).min, c("asturias", 400000).max], [33000, 36000]);
});
test("compra: obra nueva con IVA y documento notarial", () => {
  assert.deepEqual([c("valencia", 200000, { nueva: true }).iva, c("valencia", 200000, { nueva: true }).ajd], [20000, 2800]);
  assert.equal(c("madrid", 150000, { nueva: true }).ajd, 750);
  assert.equal(c("canarias", 200000, { nueva: true }).error, "canarias");
  assert.equal(c("navarra", 200000).error, "region");
});
