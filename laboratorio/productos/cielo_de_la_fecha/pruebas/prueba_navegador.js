// Prueba la página en Chromium con Open-Meteo simulado (no sale a internet).
// Uso: node pruebas/prueba_navegador.js [carpeta_para_capturas]
const { chromium } = require("playwright");
const path = require("path");

const PAGINA = "file://" + path.resolve(__dirname, "..", "index.html");
const CAPTURAS = process.argv[2] || __dirname;

function climaSimulado() {
  // 1995-2024: llueve (>=1 mm) exactamente 1 de cada 5 días, 12 mm cada 20 días, ráfagas de 55 km/h cada 10 días
  const time = [], precipitation_sum = [], temperature_2m_max = [], temperature_2m_min = [], wind_gusts_10m_max = [];
  let i = 0;
  for (let t = Date.UTC(1995, 0, 1); t <= Date.UTC(2024, 11, 31); t += 86400000, i++) {
    time.push(new Date(t).toISOString().slice(0, 10));
    precipitation_sum.push(i % 20 === 0 ? 12 : i % 5 === 0 ? 3 : 0);
    temperature_2m_max.push(28); temperature_2m_min.push(16);
    wind_gusts_10m_max.push(i % 10 === 0 ? 55 : 25);
  }
  return { latitude: -34.57, longitude: -59.11, timezone: "America/Argentina/Buenos_Aires",
    daily: { time, precipitation_sum, temperature_2m_max, temperature_2m_min, wind_gusts_10m_max } };
}
const GEO = { results: [
  { id: 1, name: "Luján", latitude: -34.5703, longitude: -59.105, country_code: "AR", country: "Argentina",
    admin1: "Buenos Aires", admin2: "Partido de Luján", timezone: "America/Argentina/Buenos_Aires" },
  { id: 2, name: "Luján de Cuyo", latitude: -33.04, longitude: -68.88, country_code: "AR", country: "Argentina",
    admin1: "Mendoza", timezone: "America/Argentina/Mendoza" } ] };

function ok(cond, msg) { if (!cond) { console.error("FALLA: " + msg); process.exitCode = 1; } else console.log("ok  " + msg); }

(async () => {
  const navegador = await chromium.launch();
  const ctx = await navegador.newContext({ viewport: { width: 390, height: 844 } });
  const page = await ctx.newPage();
  const errores = [];
  page.on("pageerror", (e) => errores.push(e.message));
  let pedidosClima = 0;
  await ctx.route("https://geocoding-api.open-meteo.com/**", (r) => r.fulfill({ json: GEO }));
  await ctx.route("https://archive-api.open-meteo.com/**", (r) => { pedidosClima++; r.fulfill({ json: climaSimulado() }); });

  await page.goto(PAGINA);
  // cálculos puros
  const calc = await page.evaluate(() => {
    const c = window.__cielo.cielo("2026-12-19", -34.5703, -59.105);
    const f = new Intl.DateTimeFormat("es-AR", { hour: "2-digit", minute: "2-digit", hour12: false, timeZone: "America/Argentina/Buenos_Aires" });
    const inv = window.__cielo.cielo("2026-06-20", -34.5703, -59.105);
    return { puesta: f.format(c.puesta), dorada: f.format(c.horaDorada), puestaInv: f.format(inv.puesta),
      doy: [window.__cielo.diaDelAnio(1, 1), window.__cielo.diaDelAnio(12, 31), window.__cielo.diaDelAnio(2, 29)] };
  });
  console.log("Luján 19/12/2026 puesta", calc.puesta, "dorada", calc.dorada, "· 20/6 puesta", calc.puestaInv);
  ok(calc.puesta >= "20:00" && calc.puesta <= "20:20", "puesta del sol de diciembre en Luján cerca de las 20:10");
  ok(calc.puestaInv >= "17:45" && calc.puestaInv <= "18:10", "puesta del sol de junio en Luján cerca de las 17:55");
  ok(calc.dorada < calc.puesta, "la hora dorada empieza antes de la puesta");
  ok(JSON.stringify(calc.doy) === "[0,364,58]", "día del año (29/2 cuenta como 28/2)");

  // flujo completo
  await page.fill("#lugar", "Luján");
  await page.waitForSelector("#sugerencias li[data-i]");
  await page.click("#sugerencias li[data-i='0']");
  await page.fill("#fecha1", "2027-03-13");
  await page.fill("#fecha2", "2027-11-20");
  await page.click("#comparar");
  await page.waitForSelector(".fecha");
  const texto = await page.textContent("#resultado");
  ok((await page.$$(".fecha")).length === 2, "muestra dos tarjetas");
  const lluvias = (await page.$$eval(".lluvia-grande", (els) => els.map((e) => parseInt(e.textContent))));
  ok(lluvias.every((x) => x >= 15 && x <= 25), "probabilidad de lluvia cerca del 20% del clima simulado " + JSON.stringify(lluvias));
  ok(texto.includes("Sábado, 13 de marzo de 2027"), "fecha bien escrita");
  ok(texto.includes("La mejor según el cielo"), "marca la mejor fecha");
  ok(texto.includes("Horario armado por el cielo"), "muestra el horario");
  ok(/El sábado|El \w+, \d+|El \w+ \d+/i.test(texto), "muestra el relato");
  ok(page.url().includes("#") && page.url().includes("fechas=2027-03-13%2C2027-11-20"), "el link se puede compartir");
  await page.screenshot({ path: path.join(CAPTURAS, "captura_celular.png"), fullPage: true });

  // abrir el link compartido en otra pestaña
  const page2 = await ctx.newPage();
  page2.on("pageerror", (e) => errores.push(e.message));
  await page2.goto(page.url());
  await page2.waitForSelector(".fecha");
  ok((await page2.$$(".fecha")).length === 2, "el link compartido reconstruye la comparación");

  ok(errores.length === 0, "sin errores de JavaScript " + (errores.length ? JSON.stringify(errores) : ""));
  ok(pedidosClima >= 1, "pidió el clima histórico");
  await navegador.close();
})();
