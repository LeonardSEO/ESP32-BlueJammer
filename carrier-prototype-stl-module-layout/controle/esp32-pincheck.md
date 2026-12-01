# Verwachte ESP32-aansluitingen

De carrier is voorlopig ingedeeld volgens de 38-pins [Espressif ESP32-DevKitC V4](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html). Espressifs beschreven bord heeft **micro-USB**. Een USB-C-bord met 38 pinnen kan anders zijn; zijn exacte documentatie of het geleverde exemplaar blijft beslissend.

De [opgegeven AliExpress-link](https://nl.aliexpress.com/item/1005006613312645.html) komt uit bij een advertentie met meerdere uitvoeringen. Bij de controle was de volledige productpagina afgeschermd door een verificatiescherm; daardoor zijn de afzonderlijke optie, haar maten en het schema niet bevestigd. Het gewenste uitgangspunt blijft **ESP32-32U, CP2102, USB-C en 38 pinnen**. Leg vóór fabricage de exacte gekozen optie/revisie vast en vergelijk die met onderstaande tabel.

Een concreet tegenvoorbeeld voor de keuze: de [ADIY Nodemcu ESP32U–CP2102](https://adiy.in/wp-content/uploads/2024/03/ADIY-ESP32U_Datasheet.pdf) heeft volgens zijn fabrikant een ESP32-32U-module, USB-C en **30 pinnen**. Dat is een ander bord dan de voorlopige 38-pins EI-OT-kandidaat hieronder en past niet op deze socketindeling. De aanduidingen 32U, CP2102 en USB-C zijn dus op zichzelf onvoldoende om de carriercompatibiliteit vast te stellen.

## Mogelijke concrete USB-C-variant

[EI-OT biedt een ESP-32U DevKitC V4 met 38 pinnen, USB-C en CP2102 aan](https://ei-ot.de/shop/esp32-devkitc-esp-32u-38pin-wroom32-uf-l-usb-c-cp2102-32mb-4mb-adapter-board/). Kies op die pagina de **ESP-32U-devboardvariant**, niet de losse adapterprint. Dit is een mogelijke leverancier naast de opgegeven AliExpress-link, geen bestelling en geen bevestiging dat beide links hetzelfde bord leveren. De verkopersfoto toont een module met opschrift `ESP-32U`; dat is geen bewijs dat het exact de Espressif `ESP32-WROOM-32U` is.

Op de [afgebeelde ESP-32U-variant](https://ei-ot.de/wp-content/uploads/2026/04/esp32-ESP-32U-devkitc-v4-USB-C-CP2102-Entwicklerboard-top-scaled.jpg) zijn op de ene rij onder meer 3V3, EN, 25, 26, 27 en GND te lezen en op de andere rij onder meer GND, 22 en 21. Die zichtbare volgorde strookt voor die aansluitingen met de gekozen carrierreferentie. Dit is uitsluitend een vergelijking van foto-opdruk, zonder bewijs van elektrische continuïteit of van de daadwerkelijk geleverde revisie; sommige posities in de foto zijn afgedekt. De verkoper toont daarnaast een pinoutafbeelding voor een **32D** en geen maatvaste fabrikanttekening van de aangeboden 32U USB-C-variant. Vraag om de volledige pinout en een maat-/zijaanzicht van die exacte variant, of meet het exemplaar na ontvangst. Controleer met name rijafstand, volledige pinvolgorde, pennenhoogte, USB-C-positie en C-naar-C-werking met de powerbank.

In de afbeelding `opdruk-en-montage.png` is de pijl naar USB-C links. Carrier-J1 is de bovenste socketrij en carrier-J2 de onderste. Bij beide ligt pin 1 rechts bij de vierkante pad; pin 19 ligt links. Deze referentienamen zijn van de **carrier**: in de Espressif-documentatie heten de overeenkomstige rijen respectievelijk J2 en J3.

| Pinnummer | Verwacht op devboard bij carrier J1 | Carrierfunctie | Verwacht op devboard bij carrier J2 | Carrierfunctie |
|---:|---|---|---|---|
| 1 | 3V3 | 3,3 V voor carrier | GND | massa |
| 2 | EN | J5 reset | IO23 | niet verbonden |
| 3 | VP / IO36 | niet verbonden | IO22 | J3 SCL |
| 4 | VN / IO39 | niet verbonden | TX / IO1 | niet verbonden |
| 5 | IO34 | niet verbonden | RX / IO3 | niet verbonden |
| 6 | IO35 | niet verbonden | IO21 | J3 SDA |
| 7 | IO32 | niet verbonden | GND | niet verbonden |
| 8 | IO33 | niet verbonden | IO19 | niet verbonden |
| 9 | IO25 | SW2 USER | IO18 | niet verbonden |
| 10 | IO26 | J4 MODE | IO5 | niet verbonden |
| 11 | IO27 | D2 STATUS | IO17 | niet verbonden |
| 12 | IO14 | niet verbonden | IO16 | niet verbonden |
| 13 | IO12 | niet verbonden | IO4 | niet verbonden |
| 14 | GND | massa | IO0 | J5 boot |
| 15 | IO13 | niet verbonden | IO2 | niet verbonden |
| 16 | D2 / IO9 | niet verbonden | IO15 | niet verbonden |
| 17 | D3 / IO10 | niet verbonden | D1 / IO8 | niet verbonden |
| 18 | CMD / IO11 | niet verbonden | D0 / IO7 | niet verbonden |
| 19 | 5V | niet verbonden | CLK / IO6 | niet verbonden |

De namen D0–D3, CMD en CLK betreffen bij de referentie de interne flashverbindingen en worden hier niet gebruikt. De 5V-pad van de carrier is bewust ongebruikt: de powerbank voedt het devboard uitsluitend via diens eigen USB-C-poort en de carrier wordt vanaf de 3V3-uitgang gevoed.

`controle-devkit-pinnen.py` vergelijkt alle 38 padnummers, posities en netten van de carrier met de opgeslagen schema-netlijst en de bovenstaande aanname. Een succesvolle controle zegt niets over het werkelijke USB-C-devboard. Vergelijk bij ontvangst de opschriften en, waar nodig, het schema of de continuïteit van de exacte revisie; meet daarnaast de pinsteek, rijafstand, pinnendiameter en -lengte, totale bordafmetingen en USB-C-positie. Test ook de werking met de gekozen USB-C-kabel en powerbank.
