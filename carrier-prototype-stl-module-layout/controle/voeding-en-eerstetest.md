# Voedingspad en controle na ontvangst

Dit is een controleplan voor de **doorsteekvariant**, geen uitgevoerde elektrische test. Het definitieve devboard, de USB-C-kabel, de powerbank en het OLED zijn nog niet gekozen en gemeten.

## Bedoeld pad

**5 V van powerbank → USB-C van het ESP32-devboard → regelaar op dat devboard → 3,3 V → carrier en OLED.** De carrier heeft geen eigen USB-ingang, batterij, lader of tweede voedingsbron. In de netlijst ligt carrier-J1 pin 1 aan `/V3V3`; J2 pin 1 en J1 pin 14 liggen aan `/GND`. J1 pin 19, de verwachte 5V-pin van de referentie, is op de carrier niet verbonden. Dit geldt alleen als de exacte devboard dezelfde pinbezetting heeft; zie `esp32-pincheck.md`.

Het laden van de powerbank is een functie van de powerbank zelf. Sluit de carrier niet tegelijk op een andere voeding aan. Espressif specificeert voor zijn [DevKitC V4](https://docs.espressif.com/projects/esp-idf/en/v5.2/esp32/hw-reference/esp32/get-started-devkitc.html) één van zijn voedingsopties tegelijk; de feitelijk gekozen USB-C-variant moet afzonderlijk worden gecontroleerd.

## Belastingsindicatie

De opgeslagen netlijst gebruikt 1 kΩ voor R1/R2, 4,7 kΩ voor R3/R4 en 10 kΩ voor R7/R8. Bij een **aangenomen constante 3,30 V**, 1%-weerstanden, alle betreffende signalen laag of actief en zonder spanningsval over de leds, geeft `3,30 × (2/990 + 2/4653 + 2/9900)` een conservatieve rekenwaarde van ongeveer **8,75 mA** voor deze passieve takken en twee leds. D2 wordt door GPIO27 aangestuurd en belast de interne 3,3 V-voorziening van het devboard via die uitgang. Deze optelling is een bovengrens onder de genoemde aannames, geen gemeten stroom en geen uitspraak over de maximale spanning van een andere devboardrevisie.

De voorlopige [Adafruit 326 OLED](https://www.adafruit.com/product/326) gebruikt volgens de fabrikant in de praktijk ongeveer **20 mA**, afhankelijk van het beeld; dat is geen maximum. Als grove illustratie geeft 20 mA plus bovengenoemde 8,75 mA circa **29 mA extra**, los van het ESP32-devboard zelf en zonder garantie voor een piek- of maximale belasting. De fabrikant noemt een meting in de eigen toepassing noodzakelijk. Het echte devboard en de gekozen OLED bepalen de totale stroom, de 3,3 V-regelaar, de opstartpiek en de warmte. Bevestig dat de regelaar voldoende marge heeft voor het volledige samenstel; uit deze berekening volgt dat niet.

## USB-C en powerbank

Een USB-C-voedingsbron herkent een aangesloten verbruiker via de configuratiekanalen. [Texas Instruments beschrijft](https://www.ti.com/lit/ds/slvsfp1/slvsfp1.pdf) voor een eenvoudige USB-C-sink onafhankelijke `Rd`-terminaties op CC1 en CC2, in het beschreven weerstandsmodel 5,1 kΩ. Een devboard kan ook een geschikte CC-controller gebruiken. De carrier heeft geen eigen USB-C-aansluiting of CC-circuit: controleer het schema of de productspecificatie van het **werkelijke devboard** en test met de geselecteerde powerbank en C-naar-C-kabel. De aanwezigheid van een USB-C-bus of een CP2102 alleen bewijst de correcte CC-werking niet.

## Praktische eerste controle

1. Vergelijk zonder voeding de 38 pinfuncties, penlengte, rijafstand en richting met `esp32-pincheck.md`. Controleer ook de polariteit en aansluitvolgorde van de OLED-verloopkabel.
2. Test het losse devboard met de gekozen 5 V USB-C-powerbank en kabel; draai de USB-C-stekker aan de devboardzijde om en controleer opnieuw. Test ook of de powerbank bij de beoogde lage belasting aan blijft. Dit is een praktijktest voor die combinatie, geen universele USB-C-certificering.
3. Meet met een geschikte multimeter de 3,3 V-uitgang ten opzichte van GND en vergelijk spanning en belastbaarheid met de documentatie van de gekozen revisie. Koppel de voeding los vóór het plaatsen of verwijderen van het devboard en de OLED-kabel.
4. Controleer de carrier eerst zonder voeding op zichtbare soldeerbruggen en op een directe sluiting tussen 3V3 en GND. Controleer daarna met alleen de powerbank aan het devboard de spanning op J3 pin 1 ten opzichte van pin 2; meet onder de beoogde belasting en beoordeel de regelaar en connector op afwijkende warmte.
5. Monteer de echte componenten en kabel, sluit beide behuizingshelften en controleer de vrije insteek van de USB-C-stekker, kabelbuiging, knopbediening en het wegblijven van beklemming. De huidige SCAD-uitsnijding is nog niet gerenderd en niet fysiek getest.

Geen van deze stappen is voor het werkelijke samenstel uitgevoerd. Gebruik geen niet-geselecteerde onderdelen als bewijs van passing, stroomcapaciteit of USB-C-compatibiliteit.
