# El Cielo de la Fecha · versión 1

Finalista #2 del Debate V4 (ver `../../debate_v4/FINALISTAS.md`). Una página que compara hasta tres fechas posibles
de casamiento en un lugar, con 30 años de clima de ese punto, la puesta del sol, la hora dorada y la luna.

## Qué hace hoy

- Buscador de lugares (Open-Meteo Geocoding, prioriza Argentina).
- Por cada fecha, con los días de 1995 a 2024 que caen 3 días antes y después (≈ 210 días):
  % de días con lluvia (≥ 1 mm), % con lluvia fuerte (≥ 10 mm), temperatura típica (mediana) y % de días con
  ráfagas de 50 km/h o más.
- Puesta del sol, hora dorada y luna (fase, % iluminada, hora de salida), calculadas con SunCalc en el navegador.
- Marca "la mejor según el cielo", arma el horario (ceremonia, fotos en la hora dorada, brindis con la luna) y
  escribe el relato del día con plantillas.
- Link para compartir (copiar o mandar por WhatsApp) que reconstruye la comparación.
- **Todo corre en el navegador:** un solo archivo `index.html`, sin servidor, sin claves y sin costo.

## Cómo probarlo

- Abrí `index.html` en el navegador (funciona incluso como archivo suelto en el celular).
- Pruebas automáticas (Chromium con Open-Meteo simulado):
  `node pruebas/prueba_navegador.js` (necesita Playwright).

## Publicarlo en PythonAnywhere (una sola vez)

1. Consola Bash: `cd ~/laboratorio && git pull`
2. Pestaña **Web** → tu web app (o *Add a new web app* si te queda lugar) → sección **Static files** → agregar:
   - URL: `/cielo/`
   - Directory: `/home/pochopablo/laboratorio/laboratorio/productos/cielo_de_la_fecha/`
3. **Reload** y abrir `https://<tu-dominio>/cielo/index.html`.
4. Probar con un lugar real (por ejemplo Luján y dos fechas) y comprobar que aparecen los porcentajes.

## Lo que falta (en orden)

1. **Páginas SEO generadas con datos** (lo que trae usuarios sin intervención): un script en Python que, para
   50 lugares de eventos de Buenos Aires × 12 meses, genere páginas del tipo *"¿Llueve en marzo en Luján? Probabilidad
   por día para casamientos"* con la tabla de los 31 días y un botón a la herramienta. Datos reales, una vez por año.
2. **Dominio propio** (un `.com.ar` es barato) y alta en Google Search Console + sitemap.
3. **Cobro:** Relato del Día en PDF (pago único) y suscripción de US$2/mes con cuenta regresiva y parte diario los
   últimos 16 días (Mercado Pago o Stripe + mails automáticos).
4. Publicidad (AdSense) cuando haya tráfico.

## Métrica para frenar

Desde que las páginas SEO estén publicadas e indexadas: si a los **60 días** no llega a **50 visitas por día desde
Google**, se guarda en el cajón y se pasa a la siguiente finalista (Cantalo o El Cartelero).

## Créditos

Clima: Open-Meteo (reanálisis ERA5). Lugares: Open-Meteo Geocoding (GeoNames). Sol y luna: SunCalc 1.9.0
(BSD-2-Clause, incluido dentro de `index.html` con su licencia).
