# Doorsteekvariant: Gerberproef — niet voor bestelling

Dit is een **concept voor beoordeling**, geëxporteerd uit `carrier_doorsteek.kicad_pcb`. Deze bestanden zijn niet productievrijgegeven. De werkelijke ESP32-32U USB-C-versie, onderdelen, complete assemblage en gesloten behuizing zijn nog niet bevestigd. De eerdere bestanden in `../gerber-concept/` horen bij het SSW-hoofdproject; gebruik de bestanden van de verschillende varianten niet door elkaar.

## Uitvoer en controle

KiCad 10.0.6 heeft negen Gerber-lagen geëxporteerd: voor- en achterzijde voor koper, soldeermasker, opdruk en soldeerpasta, plus Edge.Cuts. De gescheiden PTH- en NPTH-boorbestanden zijn metrische Excellon-bestanden met absolute oorsprong; de pdf-boorkaarten en het boorrapport zijn voor beoordeling. De pastalagen zijn alleen relevant wanneer er een stencil of machinale montage wordt gebruikt.

De huidige export is opnieuw gemaakt na de keuze van de 17 mm SW2. De opdruk, koper- en boorgeometrie is ongewijzigd ten opzichte van de voorafgaande export, afgezien van aanmaakdatums; het nieuwe onderdeel heeft hetzelfde nominale viergatenpatroon.

`../controle-gerber-doorsteek.py` vergelijkt de bestanden met het opgeslagen KiCad-printontwerp. De controle gebruikt KiCads meegeleverde Python met `pcbnew` en gaf:

- **63 PTH-boringen**: 38 socketgaten van 1,17 mm, 13 andere componentgaten van 1,00 mm en 12 via's van 0,30 mm; de posities en nominale diameters komen overeen.
- **6 NPTH-montagegaten** van 2,20 mm met overeenkomende posities en nominale diameters.
- **63 F.Cu- en 55 B.Cu-padflashes** met overeenkomende posities, padnummers en X2-netlabels. Aan beide zijden hebben alle 38 socketpads het bedoelde 1,70 mm ronde of vierkante koperoppervlak.
- **69 F.Mask- en 61 B.Mask-flashes** met overeenkomende padopeningscentra; vormen en afmetingen van de maskeropeningen zijn niet afzonderlijk getoetst.
- **12 F.Paste- en 4 B.Paste-flashes** met overeenkomende SMD-padposities. De exacte apertuurdefinities en RoundRect-macro zijn op die posities gelijk aan die van koper en masker. Dat is een vergelijking tussen de exportlagen; de geschiktheid voor een stencilproces, eventuele verkleining en het echte onderdeel zijn niet beoordeeld.
- Een gesloten vierdelige Edge.Cuts-hartlijn van **48,30 × 61,20 mm**.

De aanvullende bestandsanalyse `../analyse/gerber-doorsteek.json` herkent alle negen lagen en beide boorbestanden. Zij meldt twee heuristische `GR-004`-waarschuwingen omdat er veel minder pastaflitsen dan koperflitsen zijn. Dat is te verwachten bij de vele doorvoerpads en via’s; de afzonderlijke controle hierboven vond de 12 + 4 SMD-pastaposities en gelijke apertuurdefinities in koper en masker. Dit verklaart de waarschuwingen maar beoordeelt het stencilproces niet. De analyzer classificeert de zes NPTH-gaten overigens als componentgaten; de aparte boorcontrole en het KiCad-ontwerp identificeren ze als montagegaten.

`../gerber-opdruk-en-boringen.png` is een afzonderlijk controlebeeld uit de opdrukgerbers, koperpadflashes, maskeropeningen en boorbestanden. Het toont de achterzijde van achteren gezien; de kleuren en rasterranden zijn een illustratie. `../maak-gerber-opdrukbeeld.py` genereert het met NumPy, OpenCV en Pillow en ondersteunt uitsluitend de genoemde Gerbercommando’s en aperturevormen van deze export. Spoor- en vlakgeometrie worden niet getekend; bedekte via’s blijven onzichtbaar. Vergelijking met de KiCad-impressie toont dezelfde witte kaders, naam, logo en onderdeelcodes, binnen de beperkingen van dit rasterbeeld.

Dit is geen volledige vergelijking van spoortopologie, kopervlakken, thermals, opdruk en alle apertuurvormen. Laad de gerbers en beide boorbestanden na definitieve onderdeelkeuze in een onafhankelijke Gerber-viewer en controleer laaguitlijning, opdruk en boorgaten visueel. Laat ook de fabrikant de bestanden en procesinstellingen beoordelen. De bestaande ERC- en DRC-rapporten voor deze variant staan in `../erc-doorsteek.json` en `../drc-doorsteek.json`; raadpleeg de daarin vermelde uitgeschakelde checks.

## Fabricagepunten die nog openstaan

- De Edge.Cuts-hartlijn is 48,30 × 61,20 mm; de automatisch gegenereerde `-job.gbrjob` noemt **48,35 × 61,25 mm**. Het verschil is gelijk aan de getekende lijnbreedte van 0,05 mm en lijkt afkomstig van het omhullende maatkader. Bevestig de gewenste eindmaat en de interpretatie van de contour bij de fabrikant.
- De nominale PTH-gatmaat is 1,17 mm voor de gekozen Mill-Max-doorsteeksockets; de 1,70 mm socketpads geven nominaal 0,265 mm radiale ring. De via's hebben een nominale boor van 0,30 mm en een koperdiameter van 0,70 mm, dus nominaal 0,20 mm radiale ring. Bevestig afgewerkte gatdiameter, plating en toleranties met de fabrikant en controleer de werkelijke socket en soldeermethode.
- De Gerber-job vermeldt zwart masker en witte opdruk op beide zijden; de productiekleur moet later bij de fabrikant worden gekozen. De job vermeldt `Finish: None`; kies en bevestig ook de afwerking. Voor het gevulde logo is een beperkte rasterproef beschreven in `../logo-gerber.md`; de kleinste detailbreedte is niet volledig gecontroleerd.
- Controleer de exacte pinindeling, rijafstand en pinlengte van de gekozen devboard, USB-C-poort en kabel, OLED, knop, module-enveloppen en montagedelen. De gewijzigde behuizing is nog niet gerenderd; maak en controleer daarna een fysieke proef met gesloten behuizing.

Er zijn geen onderdelen of printen besteld.
