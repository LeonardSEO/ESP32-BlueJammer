# Voorlopige OLED-steunen voor de DIY-behuizing

Het behuizingsconcept heeft nu vier **lokalisatiesteunen** voor de voorlopige [Adafruit 326 STEMMA QT](https://www.adafruit.com/product/326). De steunen passen niet automatisch bij andere 0,96 inch schermen. De exacte schermrevisie, printdikte en montagehoogte zijn nog niet gemeten, en de pennen **borgen het scherm niet**. Een geschikte borging en een fysieke montageproef zijn nog nodig.

## Voorlopige maatvoering

In de [vastgelegde Adafruit-printtekening](https://github.com/adafruit/Adafruit-128x64-Monochrome-OLED-PCB/blob/51ef8e242dcf460d5effc298d8565110624e6b23/Adafruit%200.96in%20128x64%20OLED%20STEMMA%20QT.brd) staan vier gaten met een nominale boor van **2,5 mm**, op een patroon van 24,13 × 26,67 mm. Het concept gebruikt de eerder aangenomen plaatsing van het actieve beeld in het venster; de coördinaten van de steunharten ten opzichte van het midden van de voorkant zijn:

| Steun | X | Y |
|---|---:|---:|
| 1 | −12,315 mm | 3,389 mm |
| 2 | −12,315 mm | 30,059 mm |
| 3 | 11,815 mm | 3,389 mm |
| 4 | 11,815 mm | 30,059 mm |

Elke kunststof steun heeft een nominale diameter van **3,2 mm** en een pen van **2,0 mm**. In een ideaal 2,5 mm gat geeft de pen dus 0,25 mm radiale ruimte. De veronderstelde voorkant van de OLED-print ligt op 4,0 mm diepte vanaf de buitenzijde van het front; bij een aangenomen 1,6 mm dikke OLED-print steekt de pen er 0,2 mm achteruit. De steunring rondom het nominale gat is 0,35 mm breed. Dit zijn ontwerpwaarden, geen gemeten toleranties of een advies om de pen vast te smelten.

De OLED-glasdikte in de [Univision-specificatie](https://cdn-shop.adafruit.com/datasheets/UG-2864HSWEG01.pdf) is nominaal 1,45 mm. De montage van dat glas op de feitelijke Adafruit-revisie en de totale afstand van glasvlak tot PCB-vlak zijn niet vastgelegd. Meet die afstand en pas `oled_print_voorkant` zo nodig aan; controleer dat het glas geen kracht van de behuizing krijgt. De fabrikantpagina en de printtekening geven verschillende totale printmaten; zie `oled-keuze-en-passing.md`.

## Uitgevoerde controle

`python3 controle/controle-oled-steunen.py` controleert de huidige SCAD-parameters, de headerposities en het hash-gecontroleerde originele DIY-STL. Op een 0,1 mm XY-raster liggen de vier voetvlakken op het ongewijzigde front; de uitgebreidere Ø3,2 mm envelop raakt op de bemonsterde dieptes 1,6–5,8 mm geen ander deel van die oorspronkelijke voorkant. De eenvoudige projectie naar het paneelglas laat nominaal ten minste **0,677 mm** tussen glascontour en steun; de vereenvoudigde J3/J4/J5-headerlichamen blijven nominaal ten minste **1,746 mm** weg in XY. Kabelstekkers, losse componenten, toleranties, de achterkant van de behuizing en de complete assemblage zijn niet gecontroleerd.

De aangepaste Bambu-concept-3MF bevat de vier steunen en vier pennen als afzonderlijke positieve volumes. Een tijdelijke slicevergelijking met en zonder de OLED-delen toont extrusiehartlijnen bij alle vier de locaties en op drie bemonsterde hoogtes. `controle-bambu-oled-steunen.py` vergelijkt hun nominale volumes en bevestigt dat de twee build-items uitgeschakeld zijn. Deze controles tonen geen fysieke sterkte, geprinte maat, borging of volledige meshboolean aan. De test-G-code is niet bruikbaar voor een echte printer.

Het concept staat in `behuizing-vepando-concept.scad` en `behuizing-vepando-BAMBU-concept-NIET-PRINTEN.3mf`. Kies en meet het echte scherm, controleer de pennen en gatmaten met een proefstuk, ontwerp een geschikte borging zonder druk op glas of componenten, bevestig de connector en kabelruimte en test beide schalen gesloten voordat dit als passend wordt gezien.
