/**
 * CRM gratuito: recibe el formulario, lo guarda en Google Sheets y te avisa por correo.
 *
 * 1. Crea una hoja de cálculo > Extensiones > Apps Script > pega este código.
 * 2. Cambia AVISAR_A.
 * 3. Ejecuta "preparar" una vez y acepta los permisos.
 * 4. Implementar > Nueva implementación > Aplicación web.
 *    Ejecutar como: yo. Acceso: cualquier usuario. Copia la URL que termina en /exec.
 * 5. Pega esa URL en CONFIG.formulario de index.html.
 *
 * Cuando un contacto pague, escribe el importe en "Venta €" y la fecha en "Fecha venta".
 * La hoja "Ventas Google" se actualiza con "actualizarVentas" (menú Anuncios).
 */
const AVISAR_A = "TU-CORREO@example.com";
const NOMBRE_CONVERSION = "Venta real"; // Igual que la acción de conversión en Google Ads
const COLUMNAS = ["Fecha", "ID", "Nombre", "Teléfono", "Mensaje", "Servicio", "gclid", "gbraid", "wbraid",
  "Campaña", "Término", "Privacidad", "Estado", "Venta €", "Fecha venta"];

function preparar() {
  const libro = SpreadsheetApp.getActive();
  const contactos = libro.getSheetByName("Contactos") || libro.insertSheet("Contactos");
  if (contactos.getLastRow() === 0) contactos.appendRow(COLUMNAS);
  contactos.setFrozenRows(1);
  if (!libro.getSheetByName("Ventas Google")) libro.insertSheet("Ventas Google");
}

function onOpen() {
  SpreadsheetApp.getUi().createMenu("Anuncios").addItem("Actualizar ventas para Google", "actualizarVentas").addToUi();
}

function doPost(e) {
  const p = e.parameter;
  if (p.web) return json({ ok: true }); // robot: rellenó el campo trampa
  if (!p.nombre || !p.telefono || !p.privacidad) return json({ ok: false });
  const limpio = v => String(v || "").slice(0, 1000).replace(/^\s*[=+\-@]/, "'$&"); // evita fórmulas maliciosas
  const cierre = LockService.getScriptLock();
  cierre.waitLock(10000);
  try {
    SpreadsheetApp.getActive().getSheetByName("Contactos").appendRow([
      new Date(), limpio(p.id), limpio(p.nombre), limpio(p.telefono), limpio(p.mensaje), limpio(p.servicio),
      limpio(p.gclid), limpio(p.gbraid), limpio(p.wbraid), limpio(p.utm_campaign), limpio(p.utm_term),
      limpio(p.privacidad), "Nuevo", "", ""]);
  } finally {
    cierre.releaseLock();
  }
  try {
    MailApp.sendEmail(AVISAR_A, "LLAMAR YA: " + p.nombre,
      "Nombre: " + p.nombre + "\nTeléfono: " + p.telefono + "\nServicio: " + p.servicio + "\n\n" + (p.mensaje || ""));
  } catch (err) {
    console.error(err); // el contacto ya está guardado aunque falle el aviso
  }
  return json({ ok: true });
}

function actualizarVentas() {
  const libro = SpreadsheetApp.getActive();
  const [cab, ...filas] = libro.getSheetByName("Contactos").getDataRange().getValues();
  const i = n => cab.indexOf(n);
  const salida = [["Google Click ID", "Conversion Name", "Conversion Time", "Conversion Value", "Conversion Currency"]];
  filas.forEach(f => {
    const fecha = f[i("Fecha venta")];
    if (f[i("gclid")] && Number(f[i("Venta €")]) > 0 && fecha instanceof Date) {
      salida.push([f[i("gclid")], NOMBRE_CONVERSION,
        Utilities.formatDate(fecha, "Europe/Madrid", "yyyy-MM-dd HH:mm:ssXXX"), Number(f[i("Venta €")]), "EUR"]);
    }
  });
  const hoja = libro.getSheetByName("Ventas Google");
  hoja.clearContents();
  hoja.getRange(1, 1, salida.length, 5).setNumberFormat("@").setValues(salida);
}

function json(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
