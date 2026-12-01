# Gerberproef — niet voor bestelling

Dit zijn **conceptbestanden voor technische controle**, geëxporteerd uit `carrier_prototype.kicad_pcb`. De huidige socketstapeling heeft in een aanvullende voorbeeldproef een mogelijk hoogteconflict met het deksel; zie `../devboard-hoogte-en-keuzes.md`. Ze zijn niet vrijgegeven voor productie. Exacte onderdelen, USB-C-positie, complete passing in de behuizing en de fabricageopties zijn nog niet bevestigd. Laat de gerbers later in een onafhankelijke Gerber-viewer en door de gekozen fabrikant beoordelen. Sinds deze export zijn alleen de twee 3D-modelverwijzingen gewijzigd; koper, gaten en opdruk zijn gelijk gebleven. Maak na een elektrische of fabricagegeometrie-wijziging een nieuwe export.

## Wat is uitgevoerd

KiCad 10.0.6 exporteerde negen gerbers: beide koper-, masker-, opdruk- en pastalagen en Edge.Cuts. De PTH- en NPTH-boorbestanden zijn aparte metrische Excellon-bestanden met absolute oorsprong; de pdf-boorkaarten en het boorrapport zijn voor beoordeling. De automatische analyse in `../analyse/gerber.json` vond de verwachte lagen en beide boorbestanden. Die analyse geeft geen volledige geometrische vrijgave.

`../controle-gerber.py`, uit te voeren met KiCads meegeleverde Python, vergelijkt de posities en nominale diameters van **63 PTH-gaten** (38 socketgaten van 1,04 mm, 13 andere componentgaten van 1,00 mm en 12 via's van 0,30 mm) en **6 NPTH-gaten** met de PCB, afgerond op de 0,001 mm exportprecisie. Het vergelijkt ook de 12 posities op F.Paste en 4 posities op B.Paste met de SMD-pads en controleert de gesloten Edge.Cuts-contour. De vorm van pastaopeningen en de uitlijning van alle grafische laagdetails zijn daarin niet volledig vergeleken.

De analyzer meldt twee `GR-004`-waarschuwingen omdat het aantal pasta-openingen veel kleiner is dan het aantal koperen flashes. Dat is te verwachten bij de vele doorvoerpads en via's: de 12 + 4 pasteposities komen overeen met de SMD-pads. Beoordeel de uiteindelijke pastavormen en of je überhaupt een stencil nodig hebt apart.

## Maten en fabricagepunten

- De vier lijnen in de Edge.Cuts-gerber vormen op hun **hartlijn** 48,30 × 61,20 mm. Het automatisch gegenereerde `-job.gbrjob` noemt **48,35 × 61,25 mm**. Het verschil is precies de 0,05 mm getekende lijnbreedte en lijkt door een omhullend maatkader te ontstaan; bevestig de interpretatie en gewenste eindmaat met de fabrikant. De bestanden zijn niet handmatig gecorrigeerd.
- De 12 via's hebben een nominale boor van 0,30 mm en een koperdiameter van 0,70 mm: een nominale radiale ring van 0,20 mm. De 1,04 mm Samtec-socketgaten hebben bij 1,70 mm pads nominaal 0,33 mm ring; andere 1,00 mm headergaten hebben 0,35 mm en SW2 heeft 0,50 mm. Dit is geen tolerantie- of platingmeting. Eén 3V3-via is ten opzichte van de vorige proef 0,05 mm naar links en 0,05 mm naar boven verplaatst; de netten en controlelijst zijn bijgewerkt.
- De fabrikant noemt in zijn [rigid-PCB-capaciteiten](https://jlcpcb.com/capabilities/pcb-capabilities/) onder meer 0,15 mm voor de minimale opdruklijn en pad-tot-opdrukafstand en 1,0 mm teksthoogte. De gewone KiCad-tekst en getekende lijnen op deze print zijn daarop aangepast. De **gevulde** logovormen zijn niet op hun kleinste detailbreedte gecontroleerd; controleer die visueel en met de fabrikant. Kies bij een eventuele bestelling daadwerkelijk zwart masker en witte opdruk.
- De tekst- en lijndiktes van sommige generieke R- en J3/J4/J5-footprints zijn in de PCB aangepast. Een toekomstige **Update Footprints from Library** kan deze weer op de generieke bibliotheekwaarden zetten. Voer daarna `../controle-opdruk.py`, DRC en een nieuwe Gerberexport uit. De lokale LED- en SW2-footprints hebben de aangepaste lijnbreedte ook in hun bibliotheekbestand.

De controller, OLED, connectors, schakelaars, montage, lichtgeleiding, USB-C-stekker en fysieke passing met gesloten behuizing zijn niet door deze export getest. Er zijn geen onderdelen of printen besteld.
