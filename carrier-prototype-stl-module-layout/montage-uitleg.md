# Plaatsing en witte opdruk

De afbeelding `opdruk-en-montage.png` toont de witte KiCad-opdruk op de voor- en achterzijde. De padkleur en het zwarte soldeermasker zijn een impressie; bij een eventuele bestelling moeten zwart masker en witte opdruk worden gekozen. De achterzijde is in de afbeelding bekeken vanaf de achterkant en daarom gespiegeld ten opzichte van de voorkant.

| Markering | Plaatsing en functie |
|---|---|
| **ESP32-32U / 38 PIN** en het grote kader | Op de **voorkant** komen voorlopig twee Samtec SSW-119-01-G-S 19-pins sockets J1/J2; elk gebruikt 1,04 mm nominale gaten. Het devboard steekt daarin met zijn USB-C-zijde naar de pijl. Het kader staat tussen de rijen en is een plaatsingshulp, niet de exacte buitenmaat van het nog te kiezen devboard. De vierkante pads en `J1-1`/`J2-1` geven pin 1 aan. Controleer vóór montage het exacte bord en de pinout. |
| **J3 OLED** | Vierpins header op de voorkant. Het scherm zelf komt los bij het venster van de behuizing. De achterzijde vermeldt 1 = 3V3, 2 = GND, 3 = SCL en 4 = SDA. Controleer met `controle/oled-keuze-en-passing.md` de benodigde verloopkabel en de volgorde op de gekozen OLED. |
| **J4 MODE** | Tweepins header voor de externe gebruikersschakelaar tussen GND en IO26. Dit is geen voedingsschakelaar. |
| **J5 BOOT/EN** | Driepins header voor optionele externe momentknoppen: 1 = GND, 2 = EN/reset, 3 = IO0/boot. De knoppen en bevestiging zijn nog niet gekozen. |
| **SW2 USER** | Vier aansluitingen voor de voorlopige Alps Alpine SKHHDHA010 van 17 mm in de doorsteekvariant; de andere varianten gebruiken SKHHDTA010 van 13 mm. Bevestig de gekozen knop, de 1,0 mm afgewerkte gaten en de beweging door het front. |
| **D1 / R1 POWER** | Voorlopige groene Kingbright APT2012CGCK-led D1 en 0805-serieweerstand R1 van 1 kΩ op de voorkant. Pad 1 van D1 is GND/kathode, bij de witte markering aan de linkerzijde in de afbeelding; vergelijk dit met de markering in de datasheet van de gekozen LED. |
| **D2 / R2 STATUS** | Voorlopige rode Kingbright APT2012SURCK-led D2 en 0805-serieweerstand R2 van 1 kΩ op de voorkant. Ook hier is pad 1 GND/kathode bij de witte markering aan de linkerzijde. De lichtgeleiding en de uiteindelijke LED-keuze zijn nog niet bevestigd. |
| **R3 / R4** | Twee 0805-weerstanden van 4,7 kΩ op de voorkant, voor de I²C-pull-ups. |
| **R7 / R8** | Twee 0805-weerstanden van 10 kΩ op de **achterkant**, voor de twee gebruikersingangen. |
| **nRF24 1 / 2 — MECH / LOS** | Open kaders op de achterkant tonen alleen de gedeelten van twee voorlopige 15 × 30 mm mechanische proefvolumes die over de carrier vallen. De volumes steken voorbij de onderrand van de print. Er zijn geen elektrische aansluitingen, footprintpennen of bevestigingen voor deze modules ontworpen; de werkelijke modules en hun connectoren moeten apart worden gemeten. |

De zes grote gaten zijn voorlopige PCB-montagegaten. Het behuizingsconcept gebruikt vier gaten als lokalisatiepunten; de bevestiging is nog niet fysiek bewezen. Het ontwerp heeft geen interne batterij, lader of aparte USB-ingang: de powerbank wordt rechtstreeks op de USB-C-poort van het gekozen devboard aangesloten.

De nRF-kaders zijn niet geschikt als universele maat: een groter fabrikantvoorbeeld kruist op deze proefplaats de middelste steunen. De aannames staan in `controle/module-voorbeeld.md`.

De teksten en getekende lijnen zijn groter en dikker gemaakt voor betere leesbaarheid: teksthoogte minimaal 1,0 mm en lijn-/tekstdikte minimaal 0,15 mm. Fijne details in het gevulde logo en de werkelijke drukkwaliteit zijn nog niet fysiek gecontroleerd. De opdruk helpt bij de beoordeling en montage, maar maakt het concept niet productierijp. Volg `onderdelen-en-meetlijst.md` voor de nog ontbrekende onderdeelgegevens en controleer de complete assemblage in de gesloten, aangepaste behuizing.
