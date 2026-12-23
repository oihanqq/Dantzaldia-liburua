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
