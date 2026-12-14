# Bambu Studio: DIY-behuizing als controlemodel

**Concept voor beoordeling — niet printen.** `behuizing-vepando-BAMBU-concept-NIET-PRINTEN.3mf` is een afzonderlijk bewerkbaar Bambu Studio-model, gemaakt uit de geselecteerde reguliere `../3D files/ESP32-RF_DIY-PCB_enclosure/ESP32-RF_DIY-PCB_enclosure.stl`. De originele STL en 3MF zijn niet veranderd. Beide schalen liggen in de oorspronkelijke afdrukoriëntatie naast elkaar en zijn in het bestand bewust als **niet printbaar** aangemerkt. Er zitten geen geslicede printerinstructies in het bestand.

Het bestand gebruikt **Bambu-specifieke negatieve volumes** voor uitsparingen. Andere 3MF-viewers kunnen die als massieve onderdelen tonen of afdrukken. De Bambu-opdrachtregel `--export-stl` mag hier niet worden gebruikt als bewijs van een gemaakte uitsparing: in een afzonderlijke kubusproef exporteerde die de massieve kubus zonder het negatieve gat. Een eventuele STL moet later met een werkelijk uitgevoerde meshboolean worden gemaakt en afzonderlijk gecontroleerd.

De projectinstellingen zijn uitsluitend technische gegevens die uit de oorspronkelijke 3MF zijn overgenomen om import in de lokaal geïnstalleerde Bambu-opdrachtregel mogelijk te maken. Ze verwijzen onder meer naar een **Creality Hi**-profiel dat in deze Bambu-installatie niet beschikbaar is; de aangepaste printer- en filament-G-codevelden zijn leeggemaakt. Dit is **geen bruikbaar printerprofiel**. Selecteer na goedkeuring, maatcontrole en proefpassing zelf de exacte printer, nozzle en materiaalinstellingen en slice opnieuw.

## Wat zit erin?

- De twee afzonderlijke schalen volgen de gekozen STL; hun hoekpunten zijn voor dit model afgerond op 0,0001 mm. De losse originele knopkappen en alle elektronica ontbreken.
- Een voorlopig uitsnijvolume van **14 × 10 mm** voor USB-C in de bovenschaal en vier cilindrische negatieve volumes voor twee voorlopige coaxdoorvoeren van **7,5 mm** verdeeld over beide schalen. Hun uitlijning hangt af van de aangenomen sluitdiepte van 24 mm en de nog niet gekozen onderdelen.
- Een aanvullende STL-vlakstudie wijst onder dezelfde uitlijning op 23,96 mm nominale buitendiepte; dat geeft een berekend hoogteverschil van 0,04 mm tussen de coaxhelften. Deze studie bewijst de fysieke sluiting niet. Zie `controle/contactvlakken-sluiting.md`.
- Vier lokalisatiesteunen van **4,8 mm** met vier centreerpennen van **1,8 mm** voor de nominale 2,2 mm printgaten. Het zijn geen bewezen borging of constructieve bevestiging.
- Vier voorlopige OLED-steunen van **3,2 mm** met pennen van **2,0 mm**, bedoeld voor de nominale 2,5 mm gaten van kandidaat Adafruit 326. Ze lokaliseren het scherm maar borgen het niet; de hoogte en het fysieke scherm zijn niet bevestigd. Zie `controle/oled-steunen.md`.
- Een 0,4 mm diepe negatieve gravure voor het Vepando-logo en **Leonard van Hemert** aan de buitenkant van de bodem. De tekst en het logo zijn voor dit Bambu-model op een raster van 0,05 mm omgezet naar gesloten extrusievolumes; kleine details en het lettertype kunnen daardoor afwijken van de afzonderlijke OpenSCAD-bron. Hun uiteindelijke leesbaarheid en maakbaarheid zijn niet bewezen.
- Zwart als voorlopige kleur in de projectdata. `controle/behuizing-bambu-voorvertoning-grijs.png` toont een **grijze** Bambu-voorvertoning om de vorm zichtbaar te maken. De afbeelding toont de open schalen op een printplaat, geen gesloten assemblage; de gravure aan de onderzijde is vanuit dit gezichtspunt niet zichtbaar.

## Wat is gecontroleerd?

De lokaal aanwezige Bambu Studio **2.9.01.70** las beide schalen en schreef bij een tijdelijke import/export de **18 positieve en 7 negatieve onderdelen** en de twee niet-printbaarvlaggen terug. De acht nieuwe OLED-volumes behouden hun nominale grenzen bij de import/export. Per gegenereerd onderdeel zijn de telling en richting van mesh-randen gecontroleerd; dit sluit zelfdoorsnijdingen of problemen tussen onderdelen niet uit.

Voor een uitsluitend tijdelijk experiment is een afzonderlijke ingeschakelde kopie gesliced met uitgeschakelde aangepaste printer-G-code. Die test is **niet** een geschikte printopdracht. De extrusiehartlijnen zijn vergeleken met een tweede test zonder uitsparingen en een derde zonder steunen. Binnen de gekozen proefgebieden:

- verdween materiaal bij de USB-opening op Z = 4 en 8 mm en bij beide coaxgebieden in beide schalen op de onderzochte hoogtes;
- verschenen de vier steunen op Z = 4 mm en de vier centreerpennen op Z = 6,6 en 7,8 mm, waar de controle zonder steunen geen lijn had;
- verschenen de vier OLED-steunen en pennen op de drie onderzochte hoogtes, waar de controle zonder OLED-steunen geen lijn had;
- verdwenen lijncentra in de bemonsterde delen van logo en naam op Z = 0,2 mm ten opzichte van de controle zonder gravure.

Dit is een vergelijking van **bemonsterde extrusiehartlijnen**, geen meting van de werkelijke extrusiebreedte, een complete booleancontrole, bewijs voor leesbare opdruk, sterkte of mechanische passing. De print- en filamentinstellingen waren niet gevalideerd voor een echte printer. Geen printer is aangestuurd en geen testprint is gemaakt. De reproduceerbare scripts en hun beperkingen staan in `controle/bambu-slice-controle.md`.

## Nog nodig voor het afmaken

Kies het exacte 38-pins ESP32-32U USB-C-board en meet de volledige pinvolgorde, rijafstand, penlengte, bordhoogte en positie van de USB-C-bus. Meet ook de echte kabelstekker, OLED, knop, montage en de twee uitsluitend mechanische module- en coax-assemblies. Controleer de doorsteeksockets, lichtgeleiding, kabelbuiging, antennes en bevestiging. Render en beoordeel de uitgesneden geometrie met een geschikte boolean- of slicerviewer, selecteer eigen printerinstellingen en maak pas daarna een fysieke proef met beide schalen gesloten.
