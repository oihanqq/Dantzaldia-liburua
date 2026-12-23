(function () {
  "use strict";
  var f = document.querySelector("form.calc"), r = document.getElementById("res"), M = window.Motor;
  if (!f || !r) return;
  var T = JSON.parse(document.getElementById("textos").textContent), tocado = false;
  var eur = function (n) { return new Intl.NumberFormat(T.locale, { style: "currency", currency: "EUR" }).format(n); };
  var dia = function (s) { return new Intl.DateTimeFormat(T.locale, { dateStyle: "long", timeZone: "UTC" }).format(new Date(s + "T00:00:00Z")); };
  var entre = function (a, b) { return a === b ? eur(a) : eur(a) + " " + T.r_entre + " " + eur(b); };
  var c = function (n) { return f.elements[n]; };
  var num = function (n) { return c(n).value.trim() === "" ? NaN : Number(c(n).value); };
  function el(t, texto, clase, padre) { var e = document.createElement(t); if (texto != null) e.textContent = texto; if (clase) e.className = clase; (padre || r).appendChild(e); return e; }
  function tabla(cab, filas) {
    var caja = el("div", null, "ancha-t"), t = el("table", null, null, caja), tr;
    if (cab) { tr = el("tr", null, null, el("thead", null, null, t)); cab.forEach(function (x) { el("th", x, null, tr).scope = "col"; }); }
    var b = el("tbody", null, null, t);
    filas.forEach(function (fila) { tr = el("tr", null, null, b); fila.forEach(function (x) { el("td", x, null, tr); }); });
  }
  function descarga(texto, nombre) {
    var a = document.createElement("a"), u = URL.createObjectURL(new Blob([texto], { type: "text/calendar" }));
    a.href = u; a.download = nombre; a.click(); setTimeout(function () { URL.revokeObjectURL(u); }, 1000);
  }
  var lang = function (n) { return f.querySelector("#c-" + n); };

  var UTIL = {
    propio: {
      lee: function () {
        var y = Number(c("anio").value);
        lang("otros").hidden = y < 2027; lang("rev").hidden = y >= 2027 || c("sin").checked;
        return M.calcula({ anio: y, valor: num("valor"), sinCatastral: c("sin").checked, dias: num("dias"), cuota: num("cuota"), otros: y >= 2027 ? num("otros") : 0, tipo: Number(c("tipo").value), revisado: c("rev").value });
      },
      pinta: function (x) {
        var y = Number(c("anio").value);
        el("h2", T.r_impuesto + " · " + y); el("p", entre(x.min, x.max), "total");
        var filas = [[T.r_renta, entre(x.rentaMin, x.rentaMax)], [T.r_plazo, dia(x.plazo[0]) + " – " + dia(x.plazo[1])]];
        if (y === 2026) {
          var z = M.calcula({ anio: 2027, valor: num("valor"), sinCatastral: c("sin").checked, dias: num("dias"), cuota: num("cuota"), otros: 0, tipo: Number(c("tipo").value), revisado: "si" });
          filas.push([T.r_comp, entre(x.min, x.max) + " → " + eur(z.min)]);
        }
        tabla(null, filas);
        if (y >= 2026) el("p", T.r_aviso2027, "nota");
      },
      boton: [function () { return T.r_cal; }, function () { var y = c("anio").value; descarga(M.calendario(Number(y), T.evento), "modelo-210-" + y + ".ics"); }]
    },
    atrasados: {
      lee: function () {
        var abiertos = c("presenta").value ? (function () { try { return M.aniosAbiertos(c("presenta").value); } catch (e) { return []; } })() : [];
        f.querySelectorAll("[name=anios]").forEach(function (e) { e.parentNode.hidden = abiertos.indexOf(Number(e.value)) < 0; });
        return M.atrasados({ valor: num("valor"), revisado: c("rev").value, cuota: num("cuota"), tipo: Number(c("tipo").value), compra: c("compra").value, presenta: c("presenta").value,
          anios: Array.from(f.querySelectorAll("[name=anios]:checked")).map(function (e) { return Number(e.value); }) });
      },
      pinta: function (x) {
        var a = x.min, b = x.max;
        el("h2", "Estimated cost of catching up, for you"); el("p", entre(a.total, b.total), "total");
        el("p", "Tax, late surcharge and interest if you file before the tax office writes, and pay everything on time.", "nota");
        tabla(["Year", "Tax", "Surcharge", "Interest"], a.filas.map(function (p, i) {
          var s = b.filas[i];
          return [String(p.anio), entre(p.cuota, s.cuota), p.pct ? entre(p.reducido, s.reducido) : "On time", p.interes || s.interes ? entre(p.interes, s.interes) : "–"];
        }));
        tabla(null, [["Tax only", entre(a.cuota, b.cuota)], ["Surcharge, with the 25% reduction", entre(a.reducido, b.reducido)], ["Interest", entre(a.interes, b.interes)], ["Total without that reduction", entre(a.totalSin, b.totalSin)]]);
        el("p", "One form per person and per year. Two owners means two sets.", "nota");
      }
    },
    alquiler: {
      lee: function () { return M.alquiler({ ingresos: num("ingresos"), gastos: num("gastos"), alquilados: num("alquilados"), valor: num("valor"), revisado: c("rev").value, cuota: num("cuota"), tipo: Number(c("tipo").value) }); },
      pinta: function (x) {
        el("h2", "Estimated tax for 2026, for you"); el("p", entre(x.min, x.max), "total");
        tabla(["What", "Tax", "File between"], [["Rent", eur(x.renta), "1–20 April 2027"], ["Own use, " + x.dias + " days", entre(x.propioMin, x.propioMax), "1 April – 31 December 2027"]]);
        el("p", x.siSupremo === null ? "Your expenses have been deducted. You need a tax residence certificate from your country." :
          "Your expenses have not been deducted, because the tax office does not accept them today for residents outside the EU and EEA. If the Supreme Court ends up allowing them, the tax on the rent would be about " + eur(x.siSupremo) + " instead of " + eur(x.renta) + ".", "nota");
      }
    },
    venta: {
      lee: function () { return M.venta({ precio: num("precio"), gventa: num("gventa"), coste: num("coste"), gcompra: num("gcompra"), mejoras: num("mejoras"), amort: num("amort"), cuota: num("cuota"), fecha: c("fecha").value }); },
      pinta: function (x) {
        var devuelve = x.saldo < 0;
        el("h2", devuelve ? "Estimated refund to claim" : "Estimated amount left to pay"); el("p", eur(Math.abs(x.saldo)), "total");
        tabla(null, [[x.ganancia < 0 ? "Loss" : "Taxable gain", eur(Math.abs(x.ganancia))], ["Tax at 19%", eur(x.impuesto)], ["3% the buyer keeps back", "– " + eur(x.retencion)], ["Return due by about", dia(x.hasta)]]);
        el("p", (devuelve ? "You only get this back if you file the return. " : "") + "The town hall's plusvalía tax on the land is separate and not included.", "nota");
      }
    },
    compra: {
      lee: function () { return M.compra({ region: c("region").value, precio: num("precio"), nueva: c("nueva").value === "1", otros: num("otros") }); },
      pinta: function (x) {
        var p = num("precio");
        el("h2", "Estimated costs on top of the price"); el("p", entre(x.min, x.max), "total");
        var filas = c("nueva").value === "1" ? [["VAT (10%)", eur(x.iva)], ["Stamp duty on the deed (AJD)", eur(x.ajd)]] : [["Transfer tax (ITP)", entre(x.itp, x.itpMax)]];
        filas.push(["Notary, registry, lawyer (your %)", eur(x.otros)], ["Price plus costs", eur(x.total)], ["Costs as a share of the price", (x.max / p * 100).toFixed(1) + "%"]);
        tabla(null, filas);
        if (x.min !== x.max) el("p", "Two figures: the published scale for Asturias can be read in two ways. Ask your lawyer which applies.", "nota");
      }
    }
  };
  var U = UTIL[f.dataset.util];
  function calcula(enfoca) {
    var x = U.lee();
    r.textContent = ""; f.querySelectorAll("[aria-invalid]").forEach(function (e) { e.removeAttribute("aria-invalid"); });
    if (x.error) {
      el("p", T["e_" + x.error], "error");
      var campo = x.error === "anios" ? f.querySelector("[name=anios]") : c(x.error);
      if (campo && campo.setAttribute) { campo.setAttribute("aria-invalid", "true"); if (enfoca) campo.focus(); }
      return;
    }
    if (!tocado) el("p", T.r_ejemplo, "ej");
    U.pinta(x);
    if (T.r_imprimir) {
      var g = el("div", null, "btns"), b = el("button", U.boton ? U.boton[0]() : T.r_imprimir, null, g); b.type = "button";
      b.addEventListener("click", U.boton ? U.boton[1] : function () { window.print(); });
      if (U.boton) { b = el("button", T.r_imprimir, null, g); b.type = "button"; b.addEventListener("click", function () { window.print(); }); }
    }
    if (enfoca && matchMedia("(max-width:860px)").matches) r.scrollIntoView({ block: "start" });
  }
  if (c("presenta") && c("presenta").dataset.hoy) {
    var h = new Date(); c("presenta").value = h.getFullYear() + "-" + String(h.getMonth() + 1).padStart(2, "0") + "-" + String(h.getDate()).padStart(2, "0");
  }
  f.addEventListener("change", function () { tocado = true; calcula(false); });
  f.addEventListener("submit", function (e) { e.preventDefault(); tocado = true; calcula(true); });
  calcula(false);
})();
