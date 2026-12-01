# Sluiting van de oorspronkelijke DIY-behuizing

De geselecteerde STL en 3MF bevatten de twee schalen naast elkaar op een printplaat; zij geven geen gemonteerde positie op. De eerdere passtudies gebruikten een aangenomen gesloten buitendiepte van 24,0 mm en onderzochten ook 23,75 en 24,25 mm om gevoeligheid voor een verschuiving te zien. Die uiterste waarden zijn **geen bewezen sluittolerantie**.

`controle-sluiting.py` draait en centreert de twee oorspronkelijke schalen volgens dezelfde aannames als `controle-passing.py`. Het bemonstert de schalen onderling met 0,1 mm stappen in XY en 0,05 mm in diepte, bij vier aangenomen afstanden tussen hun buitenvlakken. De meshes hebben volgens de randtelling geen open of meer dan tweemaal gedeelde randen; dit is geen volledige controle op zelfdoorsnijdingen.

| Aangenomen buitendiepte | Bemonsterde overlap tussen de schalen | Indicatie |
|---|---:|---|
| 23,75 mm | ongeveer 74,0 mm³ | De bemonsterde schalen overlappen. |
| 24,00 mm | geen | Bij deze uitlijning is geen overlap op de steekpunten gevonden. |
| 24,15 mm | geen | Bij deze uitlijning is geen overlap op de steekpunten gevonden. |
| 24,25 mm | ongeveer 3,2 mm³ | De bemonsterde schalen overlappen lokaal. |

De volumes zijn slechts rasterbenaderingen. Een nulresultaat bewijst niet dat de schalen elkaar correct raken, dat een klik- of schroefverbinding sluit, of dat tussen de steekpunten geen overlap zit. De exacte XY-uitlijning, hoek, printertolerantie en werkelijke sluiting zijn niet bekend. Ook het **aangepaste** OpenSCAD-concept en de gemonteerde onderdelen zijn in deze test niet meegenomen.

`sluiting-passtudie.png` toont twee afzonderlijke doorsneden waarop die overlap zichtbaar is. De afbeelding is te regenereren met `python3 controle/maak-sluiting-passtudie.py` als Pillow, NumPy en SciPy beschikbaar zijn; zij toont niet het volledige driedimensionale sluitgedrag.

De andere rasterproeven tegen afzonderlijke schalen blijven bruikbaar als gevoeligheidsanalyse, maar hun uiterste dieptes beschrijven dus geen bevestigde gesloten behuizingsposities. Render en inspecteer het aangepaste concept wanneer dat kan; meet na een proefprint de afstand tussen de buitenvlakken en voer een montageproef uit met de werkelijk gekozen onderdelen en beide helften gesloten.

Een latere studie van tegenoverliggende vlakke rand en bodem geeft bij dezelfde uitlijning een **nominaal contactvlak bij 23,96 mm** buitendiepte. Ze laat ook zien dat een afzonderlijke overlap van 0,01 mm door de dieptestap van deze rasterproef kan worden gemist. Dit is geen bewezen fysieke sluitstand; zie `contactvlakken-sluiting.md` en `controle-contactvlakken.py`.
