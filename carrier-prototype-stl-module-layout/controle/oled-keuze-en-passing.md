# Voorlopige OLED-keuze en passtudie

De [Adafruit 0,96 inch OLED, product 326](https://www.adafruit.com/product/326) is een kandidaat voor de bestaande opening: een 128 × 64 SSD1306-module met I²C als standaardinstelling en aansluiting voor 3,3 V-logica. De keuze is **nog niet vrijgegeven**. Er is geen OLED bevestigd of fysiek gemeten en de modulemontage en kabelruimte zijn niet uitgewerkt.

## Bronnen en maten

- De productpagina noemt 29,2 × 26,7 mm voor de PCB en 6,2 mm dikte. De [Adafruit-printtekening, vastgelegde revisie](https://github.com/adafruit/Adafruit-128x64-Monochrome-OLED-PCB/blob/51ef8e242dcf460d5effc298d8565110624e6b23/Adafruit%200.96in%20128x64%20OLED%20STEMMA%20QT.brd), heeft daarentegen een buitencontour van **29,21 × 31,75 mm**, inclusief twee uitstekende montageoren. De reden van het verschil is niet vastgesteld. De studie gebruikt de ruimere tekening; meet de daadwerkelijk geleverde revisie na.
- Dezelfde tekening bevat vier nominale bevestigingsgaten van 2,5 mm met hart-op-hart 24,13 × 26,67 mm. Vier voorlopige lokalisatiesteunen zijn toegevoegd aan het behuizingsconcept; zij borgen het scherm nog niet. Zie `oled-steunen.md`. De bestaande voorstudie-afbeelding met een 27 × 27 mm rechthoek is een oudere, generieke indicatie en geeft deze module niet exact weer.
- De [Univision-specificatie voor het glaspaneel UG-2864HSWEG01](https://cdn-shop.adafruit.com/datasheets/UG-2864HSWEG01.pdf) en de beeldcontour in Adafruits tekening geven een actief beeld van 21,744 × 10,864 mm. In een doorsnede van de gekozen STL is het venster op het raster circa 23,4 × 12,0 mm. Bij exact gecentreerde montage is er nominaal ongeveer 0,83 mm horizontale en 0,57 mm verticale ruimte per zijde. De daadwerkelijke positie van het actieve beeld, het glas en de bevestiging moet worden gemeten.

## Elektrische aansluiting

J3 op de carrier is een gewone 2,54 mm vierpins header; de module heeft onder meer een 1,0 mm STEMMA QT/JST-SH-aansluiting. Een mogelijke verloopkabel is de [Adafruit 4397](https://www.adafruit.com/product/4397) met losse vrouwelijke 2,54 mm-contacten en een JST-SH-stekker. De lengte van 150 mm, de contacthoogte en de kabelbuiging zijn nog niet in de behuizing getoetst. Een aanvullende rasterproef van een voorbeeldstekker aan de OLED-zijde staat in `oled-stekker-ruimte.md`; het echte onderdeel en de kabelzijde bij J3 zijn daarin niet getoetst. Controleer elke ader op continuïteit en signaal, zodat de aansluitvolgorde niet wordt verwisseld. De padnummers en netnamen hieronder komen uit de genoemde Adafruit-tekening; gebruik geen draadkleur als enige bewijs.

| Carrier J3 | Signaal | OLED STEMMA QT |
|---|---|---|
| 1 | 3V3 | pin 2, VCC |
| 2 | GND | pin 1, GND |
| 3 | SCL / GPIO22 | pin 4, SCL |
| 4 | SDA / GPIO21 | pin 3, SDA |

Volgens de [bijbehorende Adafruit-schemarevisie](https://github.com/adafruit/Adafruit-128x64-Monochrome-OLED-PCB/blob/51ef8e242dcf460d5effc298d8565110624e6b23/Adafruit%200.96in%20128x64%20OLED%20STEMMA%20QT.sch) staat aan de buitenzijde van de niveauomzetter op beide I²C-lijnen een 10 kΩ pull-up naar VCC. Parallel aan de 4,7 kΩ op de carrier is dat nominaal circa **3,2 kΩ per lijn** wanneer VCC op 3,3 V is aangesloten. Controleer de daadwerkelijk geleverde printrevisie, buscapaciteit en stijgtijd, en of de 3,3 V-uitgang van de gekozen ESP32 de complete belasting aankan. De module trekt volgens de fabrikant typisch ongeveer 20 mA afhankelijk van het beeld; dat is geen maximum voor het voedingsontwerp.

## Voorlopige geometrische proef

`python3 controle/controle-oled-326.py` gebruikt het oorspronkelijke DIY-STL, de beschreven shell-uitlijning, een voorvlak van de carrier op 16,2 mm diepte en een veronderstelde gesloten bodem op 24,0 ± 0,25 mm. Het model centreert het actieve beeld op het bestaande venster en plaatst een vereenvoudigde, conservatieve PCB-contour met twee oren op 2,2–8,4 mm diepte. De laatstgenoemde 6,2 mm dikte komt van de productpagina en is als rechthoekige envelop opgevat, niet als compleet 3D-model.

Met 0,5 mm extra ruimte in het XY-vlak raakt die vereenvoudigde contour de bemonsterde oorspronkelijke schalen niet. Voor generieke J3/J4/J5-headerlichamen is de berekende kleinste nominale afstand in het XY-vlak respectievelijk **0,539 / 0,639 / 0,875 mm**; J3 is dus bijzonder krap. Hiervoor zijn J4 0,6 mm en J5 1,5 mm verschoven ten opzichte van de vorige conceptversie; de aansluitingen zijn opnieuw gerouteerd en gecontroleerd.

Deze proef controleert geen daadwerkelijke stekkers, kabelbuiging, schermcomponenten, glasdruk, bevestiging, toleranties, definitieve devboard, complete samenstelling of de werkelijk gesloten behuizing. De tekenafmetingen en gekozen positie moeten met het fysieke OLED en de kabel worden geverifieerd; beoordeel de voorlopige steunen, ontwerp een borging en voer een proefpassing uit. De oorspronkelijke 3MF bevat afzonderlijke behuizingsdelen op een printplaat, geen gevalideerde gesloten assemblage.
