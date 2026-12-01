# Rasterproef van het Vepando-logo

De witte logo-opdruk op de achterzijde staat als elf gevulde polygonen in `gerber-doorsteek/carrier_doorsteek-B_Silkscreen.gbo`. De Gerber toont de achterzijde in de coördinaten van de bovenkant; van achteren bekeken leest het logo normaal. Deze proef betreft alleen die elf vormen, niet de overige opdruk of de behuizingsgravure.

`controle-logo-gerber.py` leest de betreffende Gerber-regio's, rastert ze met NumPy en OpenCV en past een morfologische opening met een ongeveer 0,15 mm grote schijf toe op zowel de witte vormen als de zwarte tussenruimtes. Het gebruikt geen geïnstalleerde Gerber-viewer en stopt bij een niet-ondersteund commando in deze regio's. Uitvoering: `python3 controle/controle-logo-gerber.py` met NumPy en OpenCV (`cv2`).

Bij een raster van **0,010 mm per pixel** bleven alle **11 witte componenten** en alle **6 zwarte achtergrondcomponenten** afzonderlijk verbonden na de bewerking. Bij **0,005 mm per pixel** gold hetzelfde. Van de witte rasterpunten verdween respectievelijk **0,098% en 0,103%** door het afronden en verwijderen van details.

Dit is een topologische steekproef, geen meting van elke minimale lijn- of spleetbreedte. Een dun uitsteeksel kan bijvoorbeeld verdwijnen zonder dat een hele vorm uiteenvalt; rasterafronding, fabrikantprocessen en mogelijke inktuitloop zijn niet gemodelleerd. De resultaten garanderen dus geen leesbaar of produceerbaar logo. Controleer de Gerbers visueel en laat de fabrikant de afbeelding beoordelen. JLCPCB noemt op zijn [capaciteitenpagina](https://jlcpcb.com/capabilities/pcb-capabilities/) onder meer 0,15 mm als minimale opdruklijn; bevestig de actuele specificaties en productieopties bij de gekozen fabrikant.
