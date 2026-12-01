# Alternatief: lage doorsteeksockets voor voorbeeldpinnen

**Concept voor beoordeling, niet voor fabricage of bestelling.** Dit afzonderlijke KiCad-project gebruikt twee lage doorsteeksockets en behoudt de oorspronkelijke carrierindeling, witte opdruk, reguliere DIY-behuizing, USB-C-voeding via het devboard en de scope zonder batterij of RF-schakeling. De werkelijke ESP32-32U USB-C-uitvoering is nog niet gekozen.

## Bestanden

- `carrier_doorsteek.kicad_pro`, `.kicad_sch`, `.kicad_pcb` en `.kicad_dru`: dit alternatieve KiCad 10-project. Houd `fp-lib-table`, `CarrierLocal.pretty/` en `CarrierLocal.3dshapes/` erbij.
- `carrier-doorsteek-3d-concept.step`: een export van de carrier met voorlopige onderdeelmodellen. De zwarte socketmodellen zijn zelfgemaakte massieve enveloppen; het devboard, de ingestoken pinnen, het scherm, de kabels en de behuizing ontbreken. Dit is geen volledige assemblage of botsingsbewijs.
- `schema-doorsteek-ter-beoordeling.pdf`: schema-export van deze versie met de 17 mm SW2.
- `PCB-pasmodel-doorsteek-1.6mm.stl`: maatmodel van alleen de kale print met de gaten van dit alternatief, geen geassembleerde print. KiCad exporteerde een substraat van 1,51 mm; alleen de Z-maat van de kopie is geschaald naar 1,60 mm. XY en gaten zijn niet geschaald; via-gaten zijn niet opgenomen. De ruwe export en omzetting staan in `controle/`.
- `onderdelen-doorsteek-concept.csv`: voorlopige BOM voor de carrier; het devboard, het scherm en andere losse delen ontbreken. Controleer prijs en beschikbaarheid van twee exemplaren: die zijn nog niet bevestigd.
- `controle/devboard-hoogte-en-keuzes.md`: de voorlopige vergelijking van de verschillende stapelingen en de beperkingen van de digitale pasproef.
- `controle/schakelaar-lang-alternatief.md`: de geselecteerde voorlopige 17 mm SW2, fabrikantmaten en de beperkingen van de digitale pasproef. Het 3D-model is een vereenvoudigde envelop.
- `controle/erc-doorsteek.json`, `controle/drc-doorsteek.json` en `controle/netlijst-doorsteek.xml`: controles van dit alternatieve project. `controle/gerber-doorsteek/` bevat een afzonderlijke **concept**-Gerberexport met boorbestanden en een uitleg van de uitgevoerde en resterende controles. De gerbers in `controle/gerber-concept/` horen bij het SSW-hoofdproject en mogen niet voor deze variant worden gebruikt.

## Connector en uitgangspunten

J1 en J2 zijn in dit alternatief voorlopig [Mill-Max 834-43-019-10-001000](https://www.mill-max.com/sites/default/files/external/catalog/2018-07/029-087.pdf): 19 posities op 2,54 mm raster, met een nominale body van **48,26 × 2,54 × 3,30 mm**. De fabrikant specificeert deze serie voor 0,64 mm vierkante pinnen en beschrijft hand-, golf- en reflow-soldering. De lokale footprint gebruikt **1,17 mm nominale afgewerkte PTH-gaten**, afgerond uit de nominale 0,046 inch in de fabrikanttekening; bevestig diameter en fabricagetoleranties met de gekozen PCB-fabrikant.
De koperpads zijn 1,70 mm in diameter, met nominaal 0,265 mm koper tussen gat en padrand. De aangehaalde tekening onderbouwt de gatmaat; controleer de pad-, masker- en soldeergeometrie en de fabricagetoleranties met de fabrikant en assembleur.

De hoogtestudie gebruikt als voorbeeld [Samtec TSW-119-07](https://suddendocs.samtec.com/catalog_english/tsw_th.pdf) met een 2,54 mm dikke isolator en een 5,84 mm lange vierkante insteekpen. Bij volledig aangezette vlakken is de berekende afstand van carrierbovenzijde tot devboardonderzijde dan **3,30 + 2,54 = 5,84 mm**. De pin steekt in dat voorbeeld ongeveer 0,94 mm onder de 1,6 mm carrier uit. Dat is een berekening voor dit specifieke voorbeeld, geen maat van het nog niet gekozen devboard. De pennen blijven elektrisch bereikbaar aan de achterzijde; beoordeel soldeer, isolatie en afstand tot andere onderdelen.

Het doorsteekontwerp kan geschikt zijn voor een reeds gepinde devboard met overeenkomstige 0,64 mm vierkante pennen, voldoende maar niet te lange insteeklengte en een passende 38-pinsindeling. **Niet elk 38-pins ESP32-board is daarmee bevestigd.** Controleer alle gebruikte pinnamen, rijafstand, penlengte, isolator, USB-C-positie en 3,3 V-voeding op de exacte USB-C-revisie. De fabrikant beschrijft een uitdrukbare vezelbarrière die de contactopening tijdens het solderen beschermt; volg de aanwijzingen voor het echte onderdeel.

## Uitgevoerde controle

KiCad gaf **0 ERC-meldingen, 0 DRC-meldingen, 0 niet-verbonden onderdelen en 0 schema/print-pariteitsproblemen** voor dit project. `controle/controle-doorsteek.py` vergelijkt de 38 boringen, padposities, netten, footprint en 3D-enveloppen met het hoofdproject. Buiten de twee socketfootprints en de SW2-onderdeelgegevens en het 3D-model is de PCB inhoudelijk onveranderd; SW2 behoudt zijn padposities en netten. `controle/controle-skhhdha.py` controleert de nieuwe SW2-gegevens en de nominale 3D-envelop.
De ruwe rapporten vermelden uitgeschakelde controles, waaronder de ingebouwde footprintfiltercontrole; de aparte controle vergelijkt hier de gemaakte footprint, padposities en modellen met de projectgegevens.

De KiCad-MCP-structuurcontrole meldt bij de bestaande `Conn_01x03`-bibliotheekdefinitie een inspringingsfout rond regel 1850. Dezelfde melding was aanwezig vóór de SW2-aanpassing; KiCad zelf laadt het schema, exporteert de netlijst en geeft 0 ERC-meldingen. Een aparte S-expressieparser vindt de `pin_names`-definitie binnen de juiste bibliotheeksymbolen. Dit lijkt een formatteringsmelding van de MCP-controle, maar die controle gaf dus geen volledig groen resultaat.

Met de hierboven genoemde voorbeeldpinnen vond `controle/controle-devboard-hoogte.py` geen bemonsterde overlap van de vereenvoudigde devboard-/moduleblokken of socket- en penguards met de oorspronkelijke schalen. Dat resultaat hangt af van de aangenomen schaalpositie, de hypothetische modulepositie en de gebruikte rasterstappen. De werkelijke USB-C-poort en kabel, het scherm, de bedrading, antenne/pigtail, productietoleranties, de aangepaste behuizing en de werkelijk gesloten assemblage zijn niet gecontroleerd. De afzonderlijke SCAD-bron bevat een voorlopige 14 × 10 mm USB-opening, onderbouwd met een voorbeeldkabel in `controle/usb-c-passtudie.md`. De aangepaste behuizing is nog geen gerenderde STL.

`controle/controle-pasmodel-doorsteek.py` controleert de buitenmaat, de 38 socketgaten en zes montagegaten op beide vlakken en of afgeronde meshranden tweemaal voorkomen met consistente richting. Dit spoort niet alle zelfdoorsnijdingen op en test geen assemblage of printtoleranties.
