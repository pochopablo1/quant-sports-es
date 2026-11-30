# Finalistas · Debate V3 (cerrado el 30/11/2026)

Hubo 21 ideas cerradas y ninguna pide velocidad ni capital. Las ideas 1 a 3 sacaron 8 de originalidad. De las otras
18, que sacaron 9, catorce empataron con originalidad 9 y viabilidad 6. Para elegir 6 entre esas 14 usé un desempate
explícito, en este orden:
1. cuánto usa lo que Pablo **ya tiene** (sus 4 sitios y lo que la gente busca, PythonAnywhere + GitHub, sus apps);
2. cuánto se **automatiza** una vez que arranca;
3. que **no choque** con bromatología, términos de Google o cobros complicados desde afuera.

Las 6 finalistas tienen todas originalidad **9**, viabilidad **6** y no piden velocidad ni capital.

---

## 1. La Familia de los Gol (idea #4)

**Qué es.** Un bot de WhatsApp de taller mecánico donde los autos "hablan": cada dueño manda el audio del motor y los
autos del mismo modelo forman una familia que comparte síntomas. Tiene una despensa de repuestos en cuotas en los
estantes del taller y en comercios padrinos del barrio, y donación de piezas de desarmaderos RUDAC con su perfil de audio.

**Qué se automatiza.** El bot recibe el audio y la patente o el modelo, compara el sonido con otros del mismo modelo
(MFCC en PythonAnywhere), avisa al taller y manda recordatorios de cuota y de service. Además, las búsquedas de AutosHoy
y MotosUsadas dicen qué modelos abundan en la zona.

**Cómo genera plata.** Abono mensual del taller por el bot, comisión por repuesto vendido en cuotas desde el estante y
fee del desarmadero por pieza colocada.

**Prueba sin plata primero.** Un taller conocido de Luján y 5 autos: Pablo junta los audios por WhatsApp, los compara
a mano o con un script simple y le pasa al taller un "parte del auto". Si el taller consigue un trabajo gracias a eso,
la prueba dio bien.

**Qué hace Pablo a mano.** Conseguir el taller y el primer estante, hablar con los dueños y revisar los primeros
diagnósticos. El oído colectivo recién sirve con muchos autos grabados de forma pareja.

## 2. El Surco de Patria · la Receta con Visa (idea #21)

**Qué es.** Familias inmigrantes de la zona (Venezuela, Bolivia, Perú, Paraguay) reservan antes de la siembra un surco
del sabor que no se consigue (ají dulce, huacatay, locoto) en una quinta de Luján. Cada surco se conecta con la planta
de un pariente de afuera, y la receta de la abuela se adapta a Luján y ella misma la corrige por videollamada.

**Qué se automatiza.** El Libro de Pases (un JSON por surco en GitHub), la página SEO "dónde conseguir huacatay cerca
de Luján" en GitHub Pages, el Espejo Climático con Open-Meteo (gratis), los avisos de cosecha por WhatsApp, la Receta
con Visa armada por Gemini a partir del audio y el Oráculo de Siembra con lo que la gente busca.

**Cómo genera plata.** Pack Nostalgia pagado por el pariente de afuera (unos USD 5), fee por surco reservado que cobra
la quinta, restaurantes que compran receta + surco asegurado y comercios latinos en el aviso de "Cosecha lista".

**Prueba sin plata primero.** Esta semana: un conocido venezolano o boliviano, un audio de su abuela con una receta,
el script de Open-Meteo para encontrar el "día espejo" y Gemini para "visar" la receta. Pablo le muestra el PDF: si se
emociona y pregunta dónde conseguir el ají, la prueba dio bien.

**Qué hace Pablo a mano.** Conseguir semilla legal verdadera, una quinta (Open Door o General Rodríguez) que se anime
a sembrar por reserva y las primeras familias. Hay que cuidarse de las heladas.

## 3. El Álbum del Barrio · el Gremio del Asado (idea #20)

**Qué es.** La inmobiliaria de pueblo deja de mostrar casas y presenta barrios. Los tickets de los vecinos arman la
Canasta del Asado ("este alquiler son 9 asados"). El interesado recibe un álbum de figuritas que se pega yendo a los
comercios (QR del día + GPS), con Menú Secreto, y hace un Asado de Prueba en la casa vacía con vecinos anfitriones.

**Qué se automatiza.** La lectura de tickets con Gemini Vision (marca los dudosos), el QR que cambia cada día, el
álbum por WhatsApp, el Prode del Vacío de los viernes (gratis) y la página SEO "vivir en Luján cuánto sale",
alimentada por lo que la gente busca en los sitios de Pablo.

**Cómo genera plata.** Fee por "match de barrio" que termina en reserva, abono de la inmobiliaria, comercios que pagan
por ser figurita, contacto aceptado (con permiso) para mudadoras y pinturerías, y auspicio municipal al kit de
compostaje.

**Prueba sin plata primero.** Una inmobiliaria amiga, una casa que no se vende, 10 tickets de conocidos, 5 QR impresos
y un aviso con la línea "son 9 asados". Pablo hace de bot.

**Qué hace Pablo a mano.** Convencer a la inmobiliaria y a los comercios y cargar los primeros tickets. Lo difícil es
sostener un Gremio de vecinos que ponga el patio más de una vez.

## 4. La Hinchada Rastrillo (idea #6)

**Qué es.** Las camisetas viejas del club se convierten en bandanas con QR para los perros de los hinchas. Si un perro
se pierde, el aviso les llega a los hinchas del mismo club que son "Veedores" de esa cuadra. El fixture sirve como
aviso de pirotecnia, los comercios nuevos de los edictos son "Custodios" y los perros del refugio tienen su ficha.

**Qué se automatiza.** Dentro de la app de mascotas perdidas de Pablo: alertas por cuadra, aviso de pirotecnia
leyendo el fixture, detección de comercios nuevos en el Boletín Oficial y ficha de cada perro.

**Cómo genera plata.** Venta de bandanas (el club se lleva parte), auspicio de comercios Custodios, el club que paga
el servicio como beneficio para socios y, más adelante, el municipio.

**Prueba sin plata primero.** Un club de Luján, una costurera con camisetas donadas, 10 bandanas con QR a una página
de GitHub Pages y un comercio Custodio.

**Qué hace Pablo a mano.** Conseguir el club y la costurera y sumar Veedores. La red sirve recién con muchos Veedores
en las mismas cuadras.

## 5. El Pregón con Documento · la Red de los Polinizadores (idea #12)

**Qué es.** Stickers QR/NFC de zona en las heladeras. Cuando la zona junta el mínimo de pedidos (5 en 600 m), la ruta
del oficio ambulante (afilador, colchonero, sodero) se arma sola y se anuncia en el estado de WhatsApp. La página del
oficio tiene avales con nombre y un código de color del día contra los falsos afiladores.

**Qué se automatiza.** Los pedidos por QR, la detección de zona completa, la ruta, el aviso, el código del día y la
página del oficio. Todo en PythonAnywhere + GitHub.

**Cómo genera plata.** Fee chico por ruta llena del oficio y venta de stickers. La plata grande es un municipio que
pague "oficios seguros" contra estafas.

**Prueba sin plata primero.** Esta semana: un afilador, 20 QR, un Google Form y un sábado.

**Qué hace Pablo a mano.** Encontrar al afilador y repartir los primeros QR. El ticket es chico.

## 6. El Altillo Espejo de la Aduanita (idea #7)

**Qué es.** La inmobiliaria de pueblo funciona como punto de retiro de compras del exterior y así sabe qué compra el
pueblo afuera. El inventario de los altillos de los que se fueron se cruza con ese mapa ("eso que estás por traer está
en un altillo a tres cuadras"). El dueño emigrado decide por WhatsApp y lo vendido paga los gastos de la casa.

**Qué se automatiza.** El formulario del mostrador, el inventario del altillo con fotos e IA, el cruce con lo pedido
afuera, el newsletter, el traductor de las reglas del courier y la consulta al dueño por WhatsApp.

**Cómo genera plata.** Comisión por objeto vendido o alquilado del altillo, fee de la inmobiliaria por el
mostrador/newsletter y la administración de la casa por mandato.

**Prueba sin plata primero.** Esta semana: el formulario del mostrador en una inmobiliaria y un altillo piloto de un
conocido.

**Qué hace Pablo a mano.** Conseguir la inmobiliaria socia y el primer altillo. El espejo necesita volumen de
paquetes y de altillos en el mismo pueblo.

---

**Empatadas que quedaron afuera (también originalidad 9 y viabilidad 6), por si Pablo quiere cambiar alguna:**
#8 Añadas del Cielo (frena bromatología), #9 El Perro que Espera (cobro desde afuera), #10 El Plato que Aguantó
(términos de Google), #13 El Taller a Plazo, #14 El Almanaque del Cajón, #17 La Valija de Ida, #18 La Vianda que lo
Llama (higiene) y #19 La Platea del Altillo. El detalle de todas está en `PLANES.md`.
