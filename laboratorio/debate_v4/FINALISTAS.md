# Finalistas · Debate V4 · máquinas que facturan solas (30/11/2026)

Hubo 4 rondas y 4 ideas. Criterio: primero **autonomía + viabilidad** (sumadas) y, si empatan, **originalidad**.

| # | Idea | Autonomía | Viabilidad | Originalidad | Queda |
|---|---|---|---|---|---|
| 3 | Cantalo | 9 | 6 | 7 | **1.ª** |
| 4 | El Cielo de la Fecha | 9 | 6 | 6 | **2.ª** |
| 2 | El Cartelero | 8 | 6 | 7 | **3.ª** (empata en suma con la 1, gana por originalidad) |
| 1 | La Última Nafta / el Parte del Tramo | 9 | 5 | 6 | afuera |

Las cuentas de los US$20/día salen de supuestos (visitas, conversión, RPM) que **nadie midió todavía**: son el
objetivo a validar, no una promesa. Las tres se pueden empezar con US$0.

---

## 1. Cantalo · canciones para aprender, con melodías que ya conocés

**Qué es.** Una web de una sola pantalla: el docente o el estudiante escribe lo que hay que aprender ("los planetas
en orden", "los huesos del brazo") y la herramienta le devuelve una canción con una **melodía tradicional de dominio
público que el chico ya sabe** (Arroz con leche, Los pollitos dicen, Aserrín aserrán), con la letra acomodada por
sílabas y acentos, partitura simple, karaoke con la sílaba resaltada y audio que suena en el navegador.

**Cómo consigue usuarios sola.** Cada canción tiene un link para compartir ("escuchá cómo me aprendí los huesos") que
circula en grupos de docentes, de padres y de compañeros. SEO con páginas de canciones ya armadas por tema ("canción
para aprender las tablas", "canción de los planetas") generadas desde las que más se piden.

**Cómo cobra.** Gratis con publicidad. **Cancionero por materia** en PDF (partituras, letras y audios para proyectar)
de pago único en Payhip (~US$5). Más adelante, plan anual para escuelas.

**La cuenta de los US$20/día.** ~10.000 visitas/día → publicidad ~US$7 (RPM US$0,7) + 2-5 cancioneros de US$5
(US$10-25) + sponsors ~US$3. Ojo: de diciembre a marzo el tráfico escolar se cae (para eso, el pack de "finales" de
diciembre).

**Paso a paso para la primera versión (~30 h, US$0):**
1. (5 h) Juntar 20 melodías tradicionales sin derechos y pasarlas a JSON: nota, duración y si cae en tiempo fuerte.
   Verificar el dominio público de cada una antes de cargarla.
2. (10 h) Motor de sílabas en Python: separar en sílabas en español (pyphen o reglas propias), marcar la tónica y
   puntuar qué melodía calza mejor con el texto; si no calza, sugerir reordenar palabras.
3. (8 h) Página única en GitHub Pages: caja de texto, resultado con letra alineada, karaoke y audio con Tone.js (lo
   toca el navegador, no hay servidor de audio). El motor corre en PythonAnywhere como API simple.
4. (4 h) Botón de compartir con link propio por canción y la descarga en PDF de la ficha.
5. (3 h) AdSense y el Cancionero en Payhip.

**Qué hace Pablo una sola vez.** Elegir y verificar las melodías, probar el ajuste de sílabas con 30 textos reales
(lo difícil es que suene bien), dar de alta AdSense y Payhip, y compartir las primeras canciones en 3-4 grupos de
docentes.

## 2. El Cielo de la Fecha · elegir la fecha del casamiento con datos

**Qué es.** Los novios cargan 2 o 3 fechas posibles y el lugar, y la herramienta compara: **probabilidad histórica de
lluvia** ese día del año en ese punto, temperatura, viento, **puesta del sol** y **luna**. Con la fecha elegida propone
el horario ("ceremonia 18:40, fotos en la hora dorada, brindis con la luna saliendo") y genera el **Relato del Día**,
un texto lindo armado con plantillas y datos reales.

**Cómo consigue usuarios sola.** Páginas SEO por lugar y mes generadas con datos ("¿Llueve en marzo en Luján?
Probabilidad por día para casamientos", "Puesta del sol en Pilar en noviembre"). La comparación se comparte con la
familia y el Relato se manda a los invitados.

**Cómo cobra.** Suscripción de **US$2/mes** durante la organización (cuenta regresiva semanal y, en los últimos 16
días, el parte diario de la boda) y el **Relato del Día** en PDF de pago único (~US$10).

**La cuenta de los US$20/día.** ~150 parejas suscriptas a la vez (US$10/día) + ~1 Relato por día (US$10/día), con
unas 3.000-5.000 visitas diarias. La suscripción se termina sola después de la boda: hay que reponer parejas siempre.

**Paso a paso para la primera versión (~40 h, US$0):**
1. (8 h) Datos: histórico diario de lluvia, temperatura y viento por coordenadas (NASA POWER y archivo de
   Open-Meteo), puesta del sol y luna con una librería de astronomía en Python, y lugar → coordenadas con Nominatim.
2. (10 h) Comparador de fechas y propuesta de horario.
3. (8 h) Relato del Día: 30-40 plantillas de frases que se combinan según luna, estación, clima y hora de la puesta.
4. (6 h) Páginas SEO por lugar y mes, generadas en GitHub Pages para 50 lugares de eventos de Buenos Aires.
5. (8 h) Cobro de la suscripción con Mercado Pago o Stripe (webhook a PythonAnywhere) y mails automáticos (cuenta
   regresiva y parte diario) con un plan gratis de envío.

**Qué hace Pablo una sola vez.** Escribir las plantillas del Relato, elegir los 50 lugares iniciales, dar de alta el
cobro y el envío de mails, y revisar que la "probabilidad de lluvia" se explique bien (es histórica, no un pronóstico).

## 3. El Cartelero · los carteles de la vidriera llegan solos

**Qué es.** Cada comercio de barrio tiene una **página propia que se renueva sola cada lunes** con los carteles de la
semana listos para imprimir y en formato para el estado de WhatsApp, con su nombre y su horario: feriados y puentes,
fechas comerciales (Día de la Madre, Hot Sale, vuelta a clases), clima (ola de calor, lluvia) y un **gancho con
humor** por rubro, elegido de una lista de frases aprobadas.

**Cómo consigue usuarios sola.** Una página por feriado que se genera sola y regala el cartel ("cartel cerrado por
feriado 8 de diciembre para imprimir"), que es lo que miles de comercios buscan en cada feriado. Cada cartel pegado
lleva un QR chiquito de "Hecho con El Cartelero": la vidriera hace la publicidad.

**Cómo cobra.** **Pase anual de pago único** (~US$12) en Payhip o Mercado Pago: un código que activa la página semanal
del comercio por 12 meses. Desde el segundo año se suman las renovaciones.

**La cuenta de los US$20/día.** ~1,6 pases por día (50 por mes). Con 5% de conversión, hacen falta ~1.000 comercios
nuevos probando el cartel gratis por mes. El supuesto más flojo es ese embudo.

**Paso a paso para la primera versión (~25 h, US$0):**
1. (5 h) 10 plantillas en SVG (feriado, horario especial, calor, lluvia, fecha comercial) con lugar para nombre,
   horario y QR.
2. (6 h) Calendario: feriados nacionales (API pública de feriados), fechas comerciales cargadas una vez por año y
   pronóstico de Open-Meteo por localidad.
3. (6 h) Script de los lunes en PythonAnywhere: arma los PDF y las imágenes de cada comercio y actualiza su página.
4. (4 h) Páginas SEO por feriado con el cartel gratis y el formulario de alta.
5. (4 h) Cobro del pase con webhook y aviso semanal por mail.

**Qué hace Pablo una sola vez.** Diseñar las 10 plantillas, escribir la lista de ganchos por rubro (sin IA suelta),
cargar las fechas comerciales del año y probar el cartel gratis con 10 comercios de Luján para ver si lo pegan.

---

**Afuera:** La Última Nafta / el Parte del Tramo (#1), porque es muy estacional y ya existe
[Ruta0](https://www.ruta0.com/ruta/argentina/) con el costo por ruta. El detalle de todas está en `PLANES.md`.
