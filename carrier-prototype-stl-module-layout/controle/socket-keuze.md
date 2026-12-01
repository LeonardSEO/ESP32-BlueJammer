# Voorlopige keuze: devboard-sockets

Voor J1 en J2 is **Samtec SSW-119-01-G-S** voorlopig geselecteerd: een rechte, enkelrijige socket met 19 contacten op 2,54 mm steek. De schema- en PCB-velden dragen dit fabrikantnummer en `BOM_Choice = PROVISIONAL`. Dit is geen bevestiging van leverbaarheid of van de aansluitpinnen op het nog te kiezen ESP32-devboard.

**Aanvullende pasproef:** met een voorbeeld van volledig ingestoken TSW-headers kan de huidige 8,51 mm hoge SSW-socket in het model een overlap van de module-envelop met het deksel veroorzaken. Een kortere SLW/MTLW-combinatie staat in een afzonderlijk KiCad-alternatief en is niet in deze PCB verwerkt; zie `devboard-hoogte-en-keuzes.md`.

## Fabrikantgegevens en voetafdruk

De [Samtec-productpagina](https://www.samtec.com/products/ssw-119-01-g-s) verwijst naar de [SSW-S-layout voor één rij](https://suddendocs.samtec.com/prints/ssw-s.pdf), revisie A. Die laat 2,54 mm steek en een **nominaal 1,04 mm** rond gat zien. De carrier heeft daarom voor J1 en J2 elk 19 geplateerde gaten van 1,04 mm, met 1,70 mm ronde of vierkante koperpads. De minimale nominale ring is (1,70 − 1,04) / 2 = **0,33 mm**. De fabrikanttekening noemt de gaten typisch; laat de fabrikant de daadwerkelijke gatmaat en zijn boor-/platingtolerantie bevestigen.

De [seriecatalogus](https://suddendocs.samtec.com/catalog_english/ssw_th.pdf) geeft voor 19 posities een nominale body van 48,77 × 2,41 mm en een hoogte van 8,51 mm; de -01-uitvoering heeft nominaal 2,64 mm soldeerstaart. De `F.Fab`-omtrek in de PCB en lokale footprint toont de nominale 48,77 × 2,41 mm body. Het gekoppelde lokale STEP-model is een zelfgemaakt **nominaal envelopmodel**: een massief blok van 48,77 × 2,41 × 8,51 mm met 19 vierkante pen-enveloppen van 0,79 × 0,79 × 2,64 mm. De echte gespecificeerde staart is rechthoekig, circa 0,79 × 0,41 mm; de vierkante doorsnede is bewust ruimer omdat de oriëntatie niet als exact onderdeelmodel is overgenomen. Het model heeft geen insteekopeningen, contactdetails, afrondingen of toleranties. Het is geen fabrikant-STEP en kan daardoor schijnbare raakvlakken met ingestoken devboardpennen tonen.

De carrier is 48,30 mm breed in de richting van de socketrijen. De nominale Samtec-body steekt daardoor aan beide kanten circa **0,235 mm** over de printrand. De eerdere rasterstudie voor dezezelfde body gaf minimaal 0,7 mm bemonsterde afstand in XY tot de oorspronkelijke behuizingsschalen bij de gebruikte dieptes. Dat is geen ruimtegarantie met maattoleranties of een gesloten proefbehuizing. De KiCad-courtyard is ruimer dan de body en loopt eveneens buiten de printrand.

## Nog te bevestigen

- Samtec specificeert deze serie voor 0,025 inch (0,635 mm) vierkante mating-pennen en noemt 3,68–6,35 mm als insteekdiepte. Meet de doorsnede en bruikbare lengte van de daadwerkelijk geleverde ESP32-headerpennen; een 38-pins aanduiding of foto bewijst de contactpassing niet.
- Vergelijk alle gebruikte signalen en de rijafstand met de exacte devboardrevisie. Controleer daarnaast de USB-C-opening, plug en powerbank; de sockets zeggen niets over de USB- of 3,3 V-schakeling op het devboard.
- De gaten van de voorlopige Alps-drukknop en andere headers zijn afzonderlijke onderdelen en behouden hun eigen gaten van 1,00 mm. Vergelijk ook hun daadwerkelijke pennen en fabrikantadvies.
- Controleer de geassembleerde hoogte, de overhang en de afstand tot de behuizingswand met de echt gekozen sockets, solderingen, devboard en gesloten behuizing.

`controle-samtec.py` vergelijkt de 38 socketgaten, koperpads, nominale `F.Fab`-contouren en onderdeelvelden tussen de PCB, netlijst en lokale bibliotheek. `controle-socket-3d.py` controleert de KiCad-STL-export op de buitenmaat van beide blokken en de uitlijning van alle 38 vierkante pen-enveloppen. De bron `maak-socket-envelop.py` maakt het lokale STEP-model opnieuw aan. `controle-devkit-pinnen.py` controleert de 38 veronderstelde padposities en carrier-netten. Geen van deze controles test een fysiek onderdeel.

Het complete `carrier-3d-concept.step` is een export van de carrier en enkele voorlopige onderdeelmodellen. Bij de standaard KiCad-export ligt de bodem van de sokkel in deze versie circa 0,085 mm boven het geëxporteerde kale substraat; de representatie van koper/masker en de echte montagehoogte zijn niet afzonderlijk vastgesteld. Het devboard, OLED, losse knoppen, kabels en de behuizing zijn niet opgenomen. Gebruik dit bestand voor een eerste beoordeling, niet als sluitende botsings- of pascontrole.
