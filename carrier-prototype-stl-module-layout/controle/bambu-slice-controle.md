# Herhaalbare Bambu-sliceproef

Deze controle is uitgevoerd met de al geïnstalleerde Bambu Studio 2.9.01.70 op macOS en lokale tijdelijke bestanden. Zij stuurt geen printer aan. **De testkopieën en test-G-code zijn niet geschikt om te printen:** de aangepaste printer- en filament-G-code is leeg en het oorspronkelijke Creality-profiel was in de Bambu-installatie niet beschikbaar.

`maak-bambu-behuizing-concept.py` leest de bron-STL en de instellingen uit de bijbehorende bron-3MF. Het standaardresultaat is de niet-printbare concept-3MF. De aparte `--test-output`-optie mag alleen naar `/tmp` schrijven en maakt een ingeschakelde kopie met dezelfde geometrie voor een geïsoleerde slicerproef. De standaardkopie en de testkopie zijn bij deze run byte-voor-byte vergeleken: alleen de twee `printable`-vlaggen verschillen.

`maak-bambu-vergelijkingen.py` maakt uit de testkopie drie tijdelijke controles: zonder de zeven negatieve onderdelen, zonder de acht PCB-steun- en penonderdelen en zonder de acht OLED-steun- en penonderdelen. `controle-bambu-gcode.py` vergelijkt de eerste drie geslicede test-3MF's. In de uitgevoerde proef waren de aantallen met uitsparing versus zonder uitsparing: USB **0/42** en **0/3** op de twee onderzochte hoogtes; bovenste coaxgebieden **0/6** en **0/9**; onderste coaxgebieden **0/2** en **0/2**. De PCB-steunen leverden op iedere geselecteerde plaats en hoogte positieve aantallen lijnen, tegen nul in de controle zonder die steunen. Bij Z = 0,2 mm waren de aantallen in de uitgeholde logo- en naammaskers **0/50** en **0/31**. `controle-bambu-oled-gcode.py` vond eveneens lijnen voor alle vier de OLED-steunen op Z = 3,0, 4,8 en 5,6 mm, tegen nul in de controle zonder OLED-steunen.

De test beoordeelt hartlijnen op 0,05 mm steek en enkele gekozen gebieden. De nozzlebreedte, de volledige vorm tussen samples, de sterkte van de steunen, de gespiegelde tekst bij daadwerkelijk afdrukken, materiaal- en printerinstellingen en de gesloten passing blijven buiten de toets. De grijze voorvertoning is een aparte Bambu-export van dezelfde geometrie met alleen een andere voorbeeldkleur.

## Reproduceren op een Mac met Bambu Studio

Gebruik een nieuwe lege tijdelijke map en reeds geïnstalleerde NumPy, SciPy, OpenCV en Pillow. Voor dit voorbeeld staat de projectmap als huidige werkmap. Onderstaande uitvoer blijft in `/tmp`; **gebruik de uitvoer niet voor een echte printer**.

```sh
mkdir -p /tmp/esp32-case-review/controls /tmp/esp32-case-review/out
python3 controle/maak-bambu-behuizing-concept.py --test-output /tmp/esp32-case-review/case.3mf
python3 controle/maak-bambu-vergelijkingen.py /tmp/esp32-case-review/case.3mf /tmp/esp32-case-review/controls
/Applications/BambuStudio.app/Contents/MacOS/BambuStudio --datadir /tmp/esp32-case-review/config --debug 2 --outputdir /tmp/esp32-case-review/out --arrange 0 --slice 0 --export-3mf case-sliced.3mf /tmp/esp32-case-review/case.3mf
/Applications/BambuStudio.app/Contents/MacOS/BambuStudio --datadir /tmp/esp32-case-review/config --debug 2 --outputdir /tmp/esp32-case-review/out --arrange 0 --slice 0 --export-3mf no-cut-sliced.3mf /tmp/esp32-case-review/controls/case-no-cut-control.3mf
/Applications/BambuStudio.app/Contents/MacOS/BambuStudio --datadir /tmp/esp32-case-review/config --debug 2 --outputdir /tmp/esp32-case-review/out --arrange 0 --slice 0 --export-3mf no-support-sliced.3mf /tmp/esp32-case-review/controls/case-no-support-control.3mf
/Applications/BambuStudio.app/Contents/MacOS/BambuStudio --datadir /tmp/esp32-case-review/config --debug 2 --outputdir /tmp/esp32-case-review/out --arrange 0 --slice 0 --export-3mf no-oled-sliced.3mf /tmp/esp32-case-review/controls/case-no-oled-control.3mf
python3 controle/controle-bambu-gcode.py /tmp/esp32-case-review/out/case-sliced.3mf /tmp/esp32-case-review/out/no-cut-sliced.3mf /tmp/esp32-case-review/out/no-support-sliced.3mf
python3 controle/controle-bambu-oled-gcode.py /tmp/esp32-case-review/out/case-sliced.3mf /tmp/esp32-case-review/out/no-oled-sliced.3mf
```

Bambu Studio meldt bij deze broninstellingen dat de Creality-machine- en procespresets lokaal ontbreken; de geometrievergelijking is desondanks op de tijdelijke slices uitgevoerd. Een andere versie of ander lettertype kan andere aantallen geven of de controle doen stoppen. Bij de afzonderlijke kubusproef behield de 3MF-ronde de negatieve uitsparing tijdens het slicen; de opdrachtregel-`--export-stl` van dezelfde input exporteerde daarentegen de volle 10 × 10 × 10 mm kubus. Trek daarom geen conclusie over een geëxporteerde STL zonder een aparte meshboolean en verificatie van dat STL-bestand.
