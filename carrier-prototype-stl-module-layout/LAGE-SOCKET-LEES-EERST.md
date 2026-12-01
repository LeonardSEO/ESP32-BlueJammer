# Alternatief: carrier met lage sockets

**Concept voor vergelijking, niet voor fabricage of bestelling.** Dit afzonderlijke KiCad-project is gebaseerd op dezelfde carrier, dezelfde reguliere DIY-behuizing en dezelfde witte opdruk. Het hoofdproject met de hogere SSW-sockets blijft apart bestaan. Kies pas na beoordeling van de werkelijke ESP32 en de montage welke versie verder moet.

Voor een devboard met bestaande, passende 0,64 mm vierkante pennen is ook een afzonderlijke doorsteekvariant uitgewerkt; zie `DOORSTEEK-LEES-EERST.md`. De exacte pinnen, kosten en fysieke passing blijven te bevestigen.

## Bestanden

- `carrier_lage_socket.kicad_pro`, `.kicad_sch`, `.kicad_pcb` en `.kicad_dru`: het alternatieve KiCad 10-project. Houd `fp-lib-table`, `CarrierLocal.pretty/` en `CarrierLocal.3dshapes/` erbij.
- `carrier-lage-socket-3d-concept.step`: carrier met voorlopige onderdeelmodellen en twee massieve SLW-socketenveloppen. Dit bestand bevat geen devboard, display, kabels, behuizing of ingestoken pennen; het is geen pasbewijs. De vereenvoudigde modellen hebben geen insteekopeningen. Bij KiCads STEP-export is een kleine verticale afwijking ten opzichte van de afzonderlijk geëxporteerde kale substraatbody gezien; gebruik die export niet voor definitieve toleranties.
- `onderdelen-lage-socket-concept.csv`: voorlopige BOM voor de carrier. De twee losse 19-pins MTLW-headers op het devboard, het devboard en de andere losse onderdelen zijn **niet** in die schema-BOM opgenomen.
- `controle/devboard-hoogte-en-keuzes.md`: aannames, vergelijking met de bestaande SSW-variant en de beperkingen van de hoogtestudie.
- `controle/erc-lage-socket.json`, `controle/drc-lage-socket.json` en `controle/netlijst-lage-socket.xml`: controles van dit alternatieve project. Er zijn geen Gerbers voor dit alternatief gemaakt. De gerbers in `controle/gerber-concept/` horen bij het **hoofdproject** en mogen niet voor dit alternatief worden gebruikt. Het bestaande `PCB-pasmodel-1.6mm.stl` heeft eveneens de grotere socketgaten van het hoofdproject.

## Verschil en montagevoorwaarde

J1 en J2 zijn in dit alternatief [Samtec SLW-119-01-L-S](https://www.samtec.com/products/slw-119-01-l-s). De aangepaste lokale footprint gebruikt **0,86 mm afgewerkte PTH-gaten** volgens de [fabrikantaanbeveling](https://suddendocs.samtec.com/prints/slw-1xx-01-x-x-footprint.pdf) in plaats van de 1,04 mm gaten voor SSW. De pincentra, kopergrootte, aansluitingen, tracks, behuizingsgaten, witte opdruk en printcontour blijven gelijk. De nominale socketbody is **48,26 × 2,54 × 4,57 mm**; het 3D-model is een zelfgemaakte omhullende doos, geen fabrikantmodel.

De lage 6,35 mm stapelhoogte in de proef geldt voor de specifieke combinatie **SLW-119-01-L-S + MTLW-119-06-L-S-125**. Daarvoor moet de devboard de passende MTLW-headers krijgen; een willekeurig bord met lange, reeds gesoldeerde pinnen haalt die stapelhoogte niet automatisch. Bevestig het exacte 38-pins USB-C-devboard, de penindeling en de bevestiging van die headers vóór keuze en montage. Knip of vervang geen pennen op basis van de simulatie alleen.

Samtecs [SLW-catalogus](https://suddendocs.samtec.com/catalog_english/slw.pdf) noemt het onderdeel **niet geschikt voor loodvrij solderen** en specificeert uitsluitend loodhoudend golfsolderen. Het soldeerproces en eventuele alternatieve sockets moeten daarom met de fabrikant of assembleur worden bevestigd. De [MTLW-catalogus](https://suddendocs.samtec.com/catalog_english/mtlw_th.pdf) geeft voor die header wel loodvrije soldeerbaarheid. Geen van de onderdelen is besteld of gemonteerd.

## Uitgevoerde controle

KiCad gaf **0 ERC-meldingen, 0 DRC-meldingen, 0 niet-verbonden onderdelen en 0 schema/print-pariteitsproblemen** voor dit alternatieve project. `controle/controle-lage-socket.py` controleert de 38 boringen, padposities en netten tegen het hoofdproject, de lokale footprint en de geïmporteerde 3D-enveloppen; buiten de twee socketfootprints is de PCB inhoudelijk onveranderd. Deze controles tonen geen werkelijk passend devboard aan.

De voorbeeldproef met de lage connectorcombinatie toont geen bemonsterde overlap van de vereenvoudigde devboard-/moduleblokken of SLW-socketenveloppen met de oorspronkelijke schalen. Werkelijke USB-C-positie en stekker, scherm, bedrading, antenne/pigtail, toleranties, aangepaste behuizing en de gesloten fysieke montage zijn niet gecontroleerd. De op maat gemaakte behuizing is nog geen gerenderde STL.
