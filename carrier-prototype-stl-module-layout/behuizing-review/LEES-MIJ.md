# Vepando DIY-behuizing – reviewmodel

Dit is een beoordelingsexemplaar van de **reguliere DIY-behuizing** uit `../../3D files/ESP32-RF_DIY-PCB_enclosure/ESP32-RF_DIY-PCB_enclosure.stl`, met de doorgestoken `carrier_doorsteek` als voorlopig printmodel. De bronbestanden zijn ongewijzigd. De in de oorspronkelijke README genoemde 70 × 55 mm hoort bij de perfboardprototype en is niet als maat van deze behuizing gebruikt.

## Bestanden

De meshbestanden zelf zijn niet in de repository opgenomen; genereer ze met `maak-reviewmodel.py`. Beschreven staan de eerder gemaakte uitvoer:

- `Vepando-DIY-Bambu-REVIEW.3mf`: twee zwarte schalen naast elkaar; geopend en visueel bekeken in Bambu Studio 2.9.01.70. De projectgegevens komen uit de lokaal bewaarde werkbasis met een Bambu Lab A1, 0,2 mm nozzle en PLA. Dat is een overgenomen werkbasis, geen bevestiging van de juiste instellingen voor een echte print.
- `Vepando-DIY-boven-REVIEW.stl` en `Vepando-DIY-onder-REVIEW.stl`: afzonderlijke, binaire STL's. De uitsparingen en steunen zijn onderdeel van de mesh zelf; ze hangen niet af van Bambu-specifieke negatieve volumes. STL bevat geen kleur; de zwarte kleur in 3MF/een echte print komt van de filamentkeuze.
- `preview-grijs-ter-contrast.png`: Bambu-voorvertoning van dezelfde meshes, tijdelijk grijs weergegeven zodat de vorm zichtbaar is. De review-3MF zelf is zwart.
- `maak-reviewmodel.py` en `meetresultaten-review.json`: reproduceerbare bewerking, controles en SHA-256-hashes. De generator gebruikt NumPy, Manifold3D en trimesh; de tijdens deze uitwerking gebruikte pakketten stonden in een aparte tijdelijke map.

## Wat zit erin?

De omtrek van beide schalen meet nominaal **56,9 × 74,5 mm**; de diepten van de losse schalen zijn 22,5 en 14,5 mm. De eerder onderzochte nominale gesloten buitendiepte van **23,96 mm** hangt af van de aangenomen onderlinge uitlijning, niet van een echte meting.

- Voorlopige USB-C-zijopening: **14 × 10 mm**, passend gemaakt voor een voorbeeldkabel en een aangenomen connectorpositie. Voeding loopt uitsluitend via de USB-C van de ESP32 en een externe powerbank; er is geen interne batterij of lader voorzien.
- Twee voorlopige coaxdoorvoeren: **Ø7,5 mm**, verdeeld over de schalen. Het zijn alleen mechanische voorzieningen; de modules en hun connectoren zijn niet gekozen.
- Vier steunen voor de carrier en vier voor de kandidaat Adafruit 326 OLED. De eerdere centreerpennen zijn vervangen door blinde **Ø1,6 mm schroefgaten**. De carriersteunen staan op H1, H2, H5 en H6; de OLED-gatsteek is 24,13 × 26,67 mm. Een M2-schroef van circa 4 mm met een kop van maximaal circa Ø4 × 1,6 mm is een **voorlopige mechanische envelop**, geen geselecteerd of getest bevestigingsmiddel. De werkelijk geprinte gatmaat, draadvorm, materiaal, kop, steunsterkte, PCB-dikte en vrije schroefruimte moeten worden gecontroleerd voordat dit wordt vastgelegd.
- Logo en `Leonard van Hemert` zijn ongeveer **0,4 mm verdiept** in de buitenkant van de bodem. Het zijn kleine rastercontouren; de uiteindelijke afdruk en leesbaarheid zijn niet getest.

## Wat is digitaal gecontroleerd?

De gemaakte STL's zijn opnieuw ingelezen: beide zijn gesloten meshes met consistente facetoriëntatie en elk bestaat uit één verbonden schaal. Bambu Studio accepteerde de 3MF en meldde beide onderdelen als manifold; de 3MF-ronde behield twee positieve onderdelen met het A1-profiel en zwarte filamentkleur. Er is geen definitieve slice of print gemaakt.

Bij de gekozen digitale montagepositie raakt een **kale PCB** de schalen niet. Een vereenvoudigde USB-kabelmantel van maximaal 12,4 × 6,6 mm met 0,5 mm extra ruimte in beide dwarsrichtingen, en twee ideale Ø6,35 mm coaxcilinders, doorsnijden de aangepaste schalen niet. Alle acht schroefgaten zijn in het meshmodel open. Een generieke schroefkop-envelop is alleen getoetst aan de kale PCB en de tegenoverliggende schaal; echte onderdelen en gereedschap zijn niet meegenomen.

De meshboolean van de gesloten schalen toont een zeer kleine overlap van ongeveer **0,0018 mm³**, even groot in de oorspronkelijke twee schalen en in de aangepaste schalen. Het is geen bewijs dat de sluiting fysiek probleemloos past; toleranties en een proefmontage blijven nodig.

## Nog te verifiëren

Selecteer en meet het echte 38-pins ESP32-32U USB-C-board (pinvolgorde, rijafstand, hoogte en poortpositie), de USB-kabel en powerbank, het OLED en zijn kabel, de 17 mm drukknop, twee mechanische modules/coax-assemblies en de bevestigingsschroeven. Het grotere mechanische Ebyte-voorbeeld past bij de eerder getoetste plaatsing niet langs de huidige steunen; zie `../controle/module-voorbeeld.md`.

Daarna zijn een proefpassing met beide schalen **gesloten**, controle van schroefkoppen en kabelbuiging, controle van de kliksluiting en een beoordeling van de werkelijke printtoleranties nodig. Het PCB-project is gerouteerd en eerder met KiCad ERC/DRC gecontroleerd, maar de exacte devboardpinout en de complete assemblage zijn nog niet bevestigd; bestel het daarom niet als definitief ontwerp op basis van deze review alleen.
