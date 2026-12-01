# Twee grotere modules: mechanische zoekproef

De eigenaar heeft nog geen exacte modules gekozen. Deze proef gebruikt de [Ebyte E01-ML01DP5](https://www.ebyte.com/product/7.html) uitsluitend als **mechanisch voorbeeld**, binnen de gekozen reguliere DIY-behuizing. Er zijn geen RF-schakelingen, controllerverbindingen of firmware ontworpen. De berekening kiest geen onderdeel en gebruikt niet de andere Ebyte-behuizingsvariant.

## Waar de proef naar keek

De [fabrikanttekening](https://datasheet.lcsc.com/datasheet/pdf/61c8d8748fa84bd51a95f2ebdb297fe2.pdf?productCode=C97339) geeft voor het voorbeeld een printcontour van **18,0 × 33,4 mm**, een bodydikte van **3,68 mm** en een uitsteking van circa **9,60 mm** vanaf de printrand tot het uiteinde van de getekende SMA. In het zijaanzicht staat ook **12,8 mm** als totale doorsnedemaat met uitstekende delen. Deze laatste maat is niet dezelfde als de 3,68 mm bodydikte; meet de daadwerkelijk geleverde uitvoering, pennen en SMA afzonderlijk.

`python3 controle/zoek-groot-modulesymmetrisch.py` zoekt paren massieve blokken van 18 × 33,4 × 3,68 mm, onderling gespiegeld met gelijke Y en in één vaste oriëntatie. De diepte is 18,30–21,98 mm vanaf de voorkant, met 0,1 mm extra rondom. De buitendiepte van de schalen is 23,96 mm zoals in de vlakcontactstudie. De rasterstap is 0,1 mm; alleen hartposities met |X| = 11,9–19,6 mm en Y = −18,0–21,0 mm zijn onderzocht. De moduleblokken zijn **geen** modellen van pennen, SMA, soldeer of bevestigingen.

## Uitkomst en gevolgen

- Tegen de oorspronkelijke schalen vindt de proef **6.804** symmetrische paren waarvan alleen de vergrote bodyblokken geen rasteroverlap met de schaal tonen. **Geen** van die paren blijft ook vrij van de vier huidige PCB-steunen. Een analytische benadering van de twee geplande coaxuitsparingen geeft voor dit zoekgebied dezelfde aantallen; die benadering is geen gerenderde mesh.
- Bij die bodyvrije paren is de grootste gevonden |X| **14,5 mm** en de grootste Y **9,3 mm**. De bestaande coaxuitsparingen liggen op X = ±15,3 mm. Dit is dus ten minste 0,8 mm verschil in X onder deze vaste symmetrische opstelling. De werkelijke connectorvorm, zijn hoogte en de benodigde ruimte voor montage bepalen of een andere opstelling of uitsparing nodig is.
- Als het 9,6 mm uitstekende SMA-voorbeeld in positieve Y recht doorloopt, komt zijn uiterste punt bij de grootste gevonden Y ongeveer op **35,6 mm**, tegenover het aangenomen buitenvlak op **37,25 mm**. Het uiteinde ligt dan circa 1,65 mm daarbinnen; of een echte antenne in de opening kan worden gekoppeld is niet getoetst.
- De aangenomen afstand tussen carrierachterzijde en binnenbodem is **4,74 mm**. Een complete module met een doorsnedemaat van 12,8 mm kan niet volledig in die laag liggen. Dat sluit andere montagevormen, een andere module of uitstekende delen buiten die laag niet uit; die mogelijkheden zijn niet ontworpen of beoordeeld.

Dit is een begrensde proef voor een groter voorbeeld. Zij bewijst niet dat alle mogelijke modules of andere posities onmogelijk zijn. Voor een definitieve mechanische oplossing zijn de exacte twee exemplaren en de uitstekende pennen, SMA-vorm, bevestiging en antenne nodig. Daarna kunnen plaatsing, steunpunten en openingen samen worden aangepast en met de echte gesloten behuizing worden getest. De bestaande PCB en steunen zijn op basis van dit niet-gekozen voorbeeld niet gewijzigd.
