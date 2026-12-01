# USB-C-opening: voorbeeld bij de doorsteekvariant

**Voorlopige uitkomst:** de oorspronkelijke conceptopening van 12 × 9 mm is te smal voor de mantel van een concreet kabelvoorbeeld als die mantel de wand in moet. De afzonderlijke OpenSCAD-bron is daarom aangepast naar een **14 × 10 mm** snede. De bron is nog niet gerenderd; deze maat is geen garantie voor de uiteindelijk gekozen stekker of het devboard.

## Bronnen en aannames

- De [Same Sky CBL-UC-UC-1](https://www.sameskydevices.com/product/resource/cbl-uc-uc-1.pdf) is een voorbeeld van een USB-C-naar-USB-C-kabel. De tekening geeft voor de buitenmantel **12,2 ± 0,2 mm breed en 6,4 ± 0,2 mm hoog**. Dit is niet per se de kabel die gebruikt gaat worden.
- Als voorbeeld van de hoogte van een connectorhart is de **1,58 mm boven de PCB** uit de [Molex 1054500101-tekening](https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/salesdrawingpdf/105/105450/1054500101_sd.pdf) gebruikt. Het is niet bekend of de uiteindelijke USB-C-ESP32 deze connector bevat.
- De carrier ligt in de studie met zijn voorvlak op 16,2 mm vanaf de buitenzijde van het deksel. De doorsteeksockets en voorbeeldheaders geven samen 5,84 mm tussen de printvlakken; voor het devboard wordt een dikte van 1,6 mm aangenomen. Daarmee komt het voorbeeldhart op **7,18 mm diepte**. De PCB en de USB-poort worden in dit voorbeeld tussen de pinrijen gecentreerd; de werkelijke positie moet worden gemeten.
- De rechthoekige proefmantel gebruikt de maximale opgegeven kabelmaten **12,4 × 6,6 mm**, plus 0,5 mm rondom in de twee richtingen dwars op de stekker. De proef laat deze vergrote rechthoek conservatief van buiten door de wand tot aan de aangenomen devboardrand lopen. Dat is geen nauwkeurig insteek- of stekkermodel en kan ook ruimte omvatten die door de receptacle wordt ingenomen.

## Proefresultaat

`controle-usbc-openingsmaat.py` neemt doorsneden van de ongewijzigde STL-schalen op een raster van 0,1 mm, past de voorgestelde uitsnijding **analytisch** toe op de bovenste schaal en controleert ook de onderzijde bij drie aangenomen sluitdieptes. Met de eerdere 12 × 9 mm snede blijven in het nominale kabelvoorbeeld materiaalsamples in de rechthoekige mantelenvelop over. Met de voorlopige 14 × 10 mm snede en de maximaal opgegeven kabelmantel plus 0,5 mm in beide dwarsrichtingen blijven in de bemonsterde envelop geen materiaalsamples van de oorspronkelijke schalen over.

De nieuwe snede is gecentreerd op de aangenomen pinrijen. Na de extra 0,5 mm proefruimte is er in dit model nog circa **0,30 mm per kant** in de breedte en circa **0,52 mm aan de krapste kant** in de hoogte. Die restmaten zijn berekend uit de aannames, geen productietolerantie of werkelijke maat. De andere socketvarianten hebben een andere poorthoogte en moeten afzonderlijk worden beoordeeld.

De snede blijft op basis van de nominale projectposities minstens 4,43 mm naast de socketbodyprojecties en 4,70 mm vóór het printvoorvlak. Dit is een afzonderlijke geometrische marge, geen beoordeling van de sterkte van de behuizingswand.

De proef omvat **geen** werkelijk gekozen USB-C-receptacle, ingestoken connectorvorm, kabelbuiging, printtoleranties, open- of dichtklikken, draagkracht van de aangepaste wand of gerenderde OpenSCAD-boolean. Controleer met de echte connector, kabel en gesloten print. Voor voeding via een C-naar-C-kabel blijven de CC-aansluiting op het gekozen devboard en de werking van de specifieke powerbank te verifiëren.
