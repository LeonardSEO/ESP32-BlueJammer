# OLED-zijstekkers: voorlopige ruimteproef

De kandidaat [Adafruit 326 STEMMA QT](https://www.adafruit.com/product/326) heeft volgens zijn [vastgelegde printtekening](https://github.com/adafruit/Adafruit-128x64-Monochrome-OLED-PCB/blob/51ef8e242dcf460d5effc298d8565110624e6b23/Adafruit%200.96in%20128x64%20OLED%20STEMMA%20QT.brd) twee zijdelingse 1 mm-aansluitingen. In die tekening hebben beide dezelfde signaalvolgorde: **GND, VCC, SDA, SCL** op pin 1–4. De werkelijke revisie en kabel blijven te controleren; de aansluiting op carrier-J3 moet nog steeds volgens signaalnaam worden gemaakt zoals in `oled-keuze-en-passing.md`.

## Voorbeeld en aannames

Voor deze proef is een zijdelings insteekbaar [JST SH-maatvoorbeeld](https://www.jst.com/wp-content/uploads/2021/01/eSH.pdf) gebruikt. De catalogustekening geeft voor een aangesloten connectorcombinatie ongeveer **6,25 mm in de insteekrichting** en **2,95 mm hoogte**; de Adafruit-footprint is in dwarsrichting conservatief afgerond op **6,1 mm**. De tekening identificeert de connector op het geleverde OLED niet als dit exacte fabrikantnummer. Het volume is dus een vergelijking, geen model van de kabel van de gebruiker.

De OLED-plaatsing volgt de eerdere studie: schermprintvoorzijde op 4,0 mm vanaf het buitenvlak van het front en een **aangenomen printdikte van 1,6 mm**. De voorbeeldconnector zit op de andere printzijde en wordt als rechthoekig blok van 5,6 tot 8,55 mm diepte gemodelleerd. Het hele blok wordt in alle richtingen met 0,5 mm uitgebreid. De schalen staan bij de nominale 23,96 mm buitendiepte van de afzonderlijke vlakcontactstudie; ook deze uitlijning is niet fysiek bevestigd.

## Resultaat

`python3 controle/controle-oled-stekkers.py` bemonstert de vergrote blokken tegen de **oorspronkelijke** schalen, niet tegen een gerenderde gewijzigde STL. De 0,1 mm rasterproef vindt voor beide zijden geen snijding met de schalen. De kleinste extra afstand in het XY-raster tussen het vergrote blok en de bemonsterde schaal is **10,1 mm links** en **10,6 mm rechts**. De projecties van de vergrote blokken blijven bovendien uit de buurt van de voorlopige OLED-steunen en de vereenvoudigde J3/J4/J5-headerlichamen.

Dit betreft uitsluitend de statische OLED-zijconnector in de genoemde aanname. De kabel, de buigradius, de vier losse vrouwelijke 2,54 mm-aansluitingen op J3, hun hoogte en overhang, andere schermcomponenten, de aangepaste behuizing en de werkelijk gesloten assemblage zijn niet gecontroleerd. De ruimte bij het gekozen kabeluiteinde aan de **carrierzijde** blijft dus een open punt. Meet en test de echte connectoren en leg de kabel zonder druk of knikken voordat de passing wordt vrijgegeven.
