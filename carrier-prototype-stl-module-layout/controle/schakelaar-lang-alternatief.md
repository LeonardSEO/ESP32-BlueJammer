# Langere drukknop voor het DIY-front

Het schema, de BOM en het PCB-model van de **doorsteekvariant** gebruiken nu de [Alps Alpine SKHHDHA010](https://tech.alpsalpine.com/e/products/detail/SKHHDHA010/), een voorlopige **17 mm hoge** knop: mogelijk is daarmee geen losse verlenger nodig. Het SSW- en lage-socketproject behouden de 13 mm SKHHDTA010. De knop, de shellsluiting en de bediening zijn nog niet fysiek bevestigd. De fabrikantcatalogus adviseert de actuele formele productspecificatie op te vragen en gebruik op een 1,6 mm dikke print vooraf te toetsen.

| Onderwerp | 13 mm in SSW/lage socket | 17 mm in doorsteekvariant |
|---|---|---|
| Fabrikantnummer | SKHHDTA010 | SKHHDHA010 |
| Hoogte boven de print, nominaal | 13,0 mm | 17,0 mm |
| Montage | 6 × 6 mm body, 6,5 × 4,5 mm patroon met 4 gaten van 1,0 ± 0,05 mm | Zelfde nominale body en gatenpatroon volgens de [fabrikantcatalogus, tekeningen 5 en 6](https://tech.alpsalpine.com/assets/catalog/product-catalog-ta-01.en.pdf) |
| Bediening | Circa 3,2 mm onder het aangenomen buitenvlak | Circa 0,8 mm erboven; slag 0,25 mm en bedieningskracht 0,98 N volgens de fabrikant |

De afstand tot het buitenvlak volgt uit de **aangenomen** 16,2 mm diepte van de carrier en is geen maat van een gemonteerde behuizing. De nominale afstand bij indrukken is dan 0,8 − 0,25 = 0,55 mm boven het vlak. De werkelijke sluitstand, toleranties, bewegingsvrijheid, vingertoegang en kracht op de switch zijn daarmee niet bewezen. De fabrikant schrijft voor de stift niet zijdelings te belasten. Het 3D-model van de doorsteekvariant is een zelfgemaakte nominale envelop met een Ø3 mm stift, geen fabrikantmodel; de aansluiting en exacte vorm van de pennen zijn vereenvoudigd.

## Aanvullende rasterproef

`python3 controle/controle-lange-schakelaar.py` gebruikt dezelfde geselecteerde STL en dezelfde veronderstelde uitlijning als de eerdere controle. Aan de bestaande proef, die de stift vanaf 2,7 mm diepte controleert met 0,5 mm extra radiale ruimte, is de voorste strook van 0,1 t/m 2,7 mm toegevoegd:

- Een nominale cilindrische stift van 3,0 mm diameter heeft geen bemonsterde overlap met de voorste schaal; de kleinste **aanvullende** afstand op het 0,1 mm XY-raster is 0,58 mm.
- Met een extra radiale envelop van 0,2 mm is geen bemonsterde overlap gevonden; de kleinste aanvullende rasterafstand is 0,36 mm. Dit is geen volledige tolerantiestapeling.
- Tot de vereenvoudigde Adafruit-326-printcontour uit de aparte OLED-studie is de nominale afstand in het XY-vlak tot die uitgebreidere stift 1,33 mm. Schermonderdelen, connector, kabel en bevestiging zijn hierin niet opgenomen.

De proef beoordeelt alleen de genoemde rasterdoorsneden, de oorspronkelijke voorkant en een vereenvoudigde stift. Zij bewijst geen definitieve drukknopbediening, aanraking van andere onderdelen, montage of passing van een gesloten geprinte behuizing. Controleer het echte onderdeel en de maat van de gesloten behuizing; druk de knop enkele keren in zonder zijdelingse kracht. `controle/controle-skhhdha.py` toetst de vier padposities en netten en de afmetingen van de vereenvoudigde 3D-export.

Een mogelijke leverancier is [Farnell Nederland, SKHHDHA010](https://nl.farnell.com/en-NL/alps/skhhdha010/switch-tactile-6x6mm-vert-blk/dp/2056822). Prijs, voorraad en minimumafname zijn niet vastgezet; er is niets besteld.
