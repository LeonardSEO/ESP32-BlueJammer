# Hoogteproef: devboard onder het deksel

**Resultaat: mogelijke botsing in de huidige configuratie.** Met de huidige SSW-sockets en een voorbeeld van een volledig ingestoken pinheader snijdt een vereenvoudigd blok voor de 32U-module op het raster door het oorspronkelijke deksel. Omdat het werkelijke USB-C-devboard en de posities en vorm van zijn onderdelen ontbreken, is dit geen bewijs dat een concreet gekocht bord wel of niet past. Het is wel een reden om de huidige socketkeuze en dekselpassing niet vrij te geven.

## Aannames

- De bron is uitsluitend de reguliere, ongewijzigde DIY-STL. Net als bij de andere rasterproeven ligt de bovenzijde van de carrier op een aangenomen 16,2 mm vanaf de buitenzijde van het deksel en ligt de bodem op 24,0 ± 0,25 mm. De werkelijk gesloten positie is onbekend.
- De devboardcontour is de **48,26 × 27,94 mm** print van Espressifs [DevKitC V4-maattekening](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf), geplaatst op de bestaande twee 19-pinsrijen. Deze officiële referentie heeft micro-USB en is geen maattekening van de nog te kiezen USB-C-uitvoering. De 1,6 mm dikte van het devboard is een rekenaanname.
- Voor de module wordt het volledige nominale rechthoekige omhullende blok **19,2 × 18,0 × 3,2 mm** van de [ESP32-WROOM-32U-datasheet](https://documentation.espressif.com/esp32-wroom-32d_esp32-wroom-32u_datasheet_en.pdf) aangenomen, gecentreerd tussen de rijen en met het uiteinde gelijk aan de devboardrand tegenover USB. De werkelijk gemonteerde module, haar leverancier en haar exacte ligging zijn niet bekend. Een rechthoekig blok kan meer ruimte innemen dan de echte vorm.
- Onderstaande *stapelhoogte* is de afstand van de bovenzijde van de carrier tot de onderzijde van het devboard. De doorsneden gebruiken 0,1 mm stappen in XY en diepte. Een raakvlak in dit model is een risico voor deze aannames; geen raakvlak is geen pasgarantie.

## Resultaat

| Voorbeeld | Stapelhoogte | Proef met de module-envelop |
|---|---:|---|
| Huidige SSW-119-01-G-S-sockets en een voorbeeld van TSW-119-07-header, volledig ingestoken met isolator tussen beide printen | 11,05 mm | **12 bemonsterde dieptes met overlap** met het oorspronkelijke deksel. |
| Lagere SLW-119-01-L-S-sockets met TSW-119-07-L-S-header | 10,03 mm | **2 bemonsterde dieptes met overlap**. Alleen een lagere socket kiezen is dus niet voldoende in deze aannames. |
| Lagere SLW-119-01-L-S-sockets met passende MTLW-119-06-L-S-125-header | 6,35 mm | Geen bemonsterde overlap voor de devboardprint en de module-envelop. Andere onderdelen en toleranties zijn niet getest. |
| Mill-Max 834-doorsteeksockets met voorbeeld TSW-119-07-header | 5,84 mm | Geen bemonsterde overlap voor de devboardprint en de module-envelop. Andere onderdelen en toleranties zijn niet getest. |

Voor de eerste rij is 11,05 mm berekend als de nominale 8,51 mm socketbody plus 2,54 mm isolator van de TSW-07-header, bij volledig aangesloten vlakken. De TSW-contactlengte is 5,84 mm en ligt binnen de door Samtec genoemde 3,68–6,35 mm insteekdiepte van SSW. Controleer deze montage en de werkelijke pinnen: een andere header levert een andere stapelhoogte. Bronnen: [SSW-catalogus](https://suddendocs.samtec.com/catalog_english/ssw_th.pdf) en [TSW-catalogus](https://suddendocs.samtec.com/catalog_english/tsw_th.pdf).

De hoogtes van de tweede en derde rij komen uit Samtecs tabellen voor de [TSW/SLW-combinatie](https://kinetictest.samtec.com/jp/products/tsw?3d=true) en de [MTLW/SLW-combinatie](https://www.samtec.com/products/mtlw); de betrokken 19-pins onderdelen worden door Samtec als samenpassend genoemd op de [SLW-productpagina](https://www.samtec.com/products/slw-119-01-l-s). Er is geen onderdeel besteld of fysiek gemonteerd.

## Gevolg voor de PCB

Het hoofdproject gebruikt **nog steeds SSW**. Een afzonderlijk KiCad-alternatief met SLW en aangepaste gaten staat in `carrier_lage_socket.kicad_pro`; zie `LAGE-SOCKET-LEES-EERST.md`. Beide uitvoeringen zijn niet vrijgegeven. De [SLW-maattekening](https://suddendocs.samtec.com/prints/slw-1xx-01-x-x-mkt.pdf) noemt een nominale bodyhoogte van 4,57 mm en Samtec adviseert voor SLW een [afgewerkt gat van 0,86 mm](https://suddendocs.samtec.com/prints/slw-1xx-01-x-x-footprint.pdf); de huidige SSW-footprint gebruikt 1,04 mm. Wissel het onderdeel dus niet stilzwijgend op basis van alleen de pensteek. De SLW-specificatie geeft 2,16–2,92 mm insteekdiepte; controleer de werkelijke pennen en montage.

Samtec vermeldt voor de SLW-socket in de [catalogus](https://suddendocs.samtec.com/catalog_english/slw.pdf): niet loodvrij soldeerbaar, uitsluitend loodhoudend golfsolderen. Bevestig het geplande soldeerproces of kies een geschikt alternatief voordat je deze socket toepast.

De 6,35 mm combinatie veronderstelt dat op het devboard de bijbehorende **MTLW-pennen** worden gemonteerd. Een USB-C-devboard met reeds gesoldeerde, langere headerpennen heeft niet vanzelf deze stapelhoogte. Kies zo nodig een bord zonder voorgemonteerde headers of beoordeel vervanging van de headers; zaag of knip pennen niet op basis van deze proef. Vergelijk ook de soldeerstaart en devboardgaten met de tekening.

Een aanvullende rasterproef van de nominale SLW-body en een cirkelvormige bescherming met 1 mm straal rond elke soldeerstaart vond geen bemonsterde doorsnijding van de oorspronkelijke schalen. De minimale bemonsterde XY-afstand voor de bodies is 1,7 mm bij J1 en 0,9 mm bij J2; voor de staartproefgebieden respectievelijk 0,9 en 1,0 mm. De SLW-staarten steken nominaal 1,32 mm onder een 1,6 mm carrier uit. Deze getallen zijn afhankelijk van de aangenomen schaalpositie en zijn geen 3D-speling inclusief soldeer en toleranties.

Een afzonderlijk alternatief met [Mill-Max 834](https://www.mill-max.com/sites/default/files/external/catalog/2018-07/029-087.pdf) accepteert volgens de fabrikant 0,64 mm vierkante doorsteekpennen en is bedoeld voor hand-, golf- of reflow-soldering. Met de voorbeeld-TSW-header wordt 3,30 + 2,54 = 5,84 mm stapelhoogte aangenomen. Bij een 5,84 mm lange insteekpen steekt de pen dan circa 0,94 mm onder een 1,6 mm carrier uit. In dezelfde rasterproef gaven de body en 1 mm-radiusbeschermingen voor staarten en voorbeeldpinnen geen bemonsterde overlap. De minimale XY-afstand voor de bodies is 1,7 mm bij J1 en 0,9 mm bij J2; voor de penbeschermingen 0,9 en 1,2 mm. Het KiCad-alternatief gebruikt 1,17 mm nominale afgewerkte gaten; controleer de werkelijk geleverde pennen, fabrieksmaat, prijs en beschikbaarheid. Zie `DOORSTEEK-LEES-EERST.md`.

Ook met de lage combinatie ontbreken de werkelijke USB-C-connector en stekker, scherm en stekker, antenne/pigtail, onderste modulebevestiging, toleranties, aangepaste behuizing en de fysieke sluitproef. De positie en hoogte van de USB-opening moeten na de uiteindelijke stapeling opnieuw worden bepaald. Herhaal de proef met `python3 controle/controle-devboard-hoogte.py`; het script controleert de huidige socketposities en aannames, en meldt zowel overlap als geen overlap zonder daarmee de passing vrij te geven.
