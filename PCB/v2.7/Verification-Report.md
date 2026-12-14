# Vepando v2.7 · tweekanaals ontvangstprint

**Status op 14 december 2026**  De digitale productiecontroles zijn geslaagd. De plaatsingspreview bij JLCPCB, een fysieke proefmontage en metingen met twee ontvangermodules staan open. De v2.7-productiebestanden horen bij elkaar. De schakelaar- en ledfootprints verschillen van v2.6.

![KiCad-weergave van de ontvangerprint](Carrier-v2.7.png)

## Bestellen voor tien printen

Gebruik de [Gerber-ZIP](JLCPCB/Vepando-v2.7-Gerbers.zip) voor de kale print en de [BOM](JLCPCB/Vepando-v2.7-BOM.csv) en [CPL](JLCPCB/Vepando-v2.7-CPL.csv) voor assemblage aan de bovenzijde. Selecteer 10 printen van 55 × 69 mm, 2 lagen, 1,6 mm. BOM en CPL beschrijven **één** print. De [aantallen voor tien](JLCPCB/Ten-Board-Quantities.csv) zijn uitsluitend een controlelijst. Geen dubbele vermenigvuldiging. De buitenste project-ZIP bevat ook documentatie en is ongeschikt als Gerber-upload.

De 26 plaatsingen per print vormen 13 bestelregels. De DevKit, twee insteekmodules, eventuele antennes, OLED met kabel, bevestigingsmateriaal, USB-C-voeding en eventuele powerbank koop en monteer je apart. De print heeft geen extra IC’s. De optionele accu blijft een externe gereguleerde USB-C-powerbank via de DevKit.

## Inkoopkeuzes

De [vergelijking van alle 13 regels](BOM-vergelijking.csv) bevat artikelnummers, alternatieven, voorraad, prijzen per stuk en per tien printen en links naar de gecontroleerde cataloguspagina’s. De schatting gebruikt de openbare JLCPCB-staffel voor exact de benodigde aantallen. De oude SW2 had nul voorraad en de v2.6-kolom dient daarom als rekenbasis. Voor de gekozen regels stond bij de controle genoeg voorraad vermeld. Er is niets gereserveerd.

| Voor tien printen, in USD | v2.6 | v2.7 | Besparing |
|---|---:|---:|---:|
| SW1 | 10,555 | 0,517 | 10,038 |
| SW2 | 5,229 | 0,754 | 4,475 |
| D1 en D2 | 3,413 | 0,290 | 3,123 |
| Alle weerstanden | 0,369 | 0,321 | 0,048 |
| Condensatoren | 0,765 | 0,765 | 0 |
| Connectoren en sockets | 16,157 | 16,157 | 0 |
| **Onderdelen** | **36,488** | **18,804** | **17,684** |

Dit is 48,5% minder aan gemonteerde onderdelen. Het aantal Extended-artikelen daalt van 11 naar 7. Bij $3 per belaste feeder en zonder kortingen scheelt dit nog $12. De [JLCPCB-tarieven](https://jlcpcb.com/help/article/pcb-assembly-faqs) en [vrijstellingen voor Economic PCBA](https://jlcpcb.com/parts/basic_parts) hangen af van de uiteindelijke offerte. Minimale aantallen, verlies bij assemblage, fabricage, montage, instelling, stencil, belasting en verzending zijn buiten de tabel gehouden.

- **SW2 USER** wordt [ALPS Alpine SKRPABE010, C115360](https://jlcpcb.com/partdetail/AlpsAlpine-SKRPABE010/C115360). De [fabrikanttekening, blz. 94–95](https://tech.alpsalpine.com/assets/catalog/product-catalog-all.en.pdf#page=94) geeft 4,2 × 3,2 × 2,5 mm, 1,57 N, 0,2 mm slag en 100.000 bedieningen. De vier vlakken van 1,05 × 0,65 mm liggen op ±2,075 en ±1,075 mm. De twee bovenste pootjes vormen één contact en de twee onderste het andere. De iets goedkopere SKRPACE010 bespaart slechts $0,092 per tien en vraagt 2,55 N bij 50.000 bedieningen.
- **SW1 MODE** wordt [SHOU HAN MSK12C02, C431540](https://jlcpcb.com/partdetail/MSK12C02/C431540). De schakelaar blijft op dezelfde as. De aangepaste footprint heeft twee gaten van 0,85 mm, drie signaalpads van 0,60 × 1,30 mm en vier ankers van 1,05 × 0,70 mm. Slag 1,6 mm, 10.000 bedieningen. De bovengrens is +70 °C tegenover +85 °C voor de PCM12. De keuze gaat uit van gebruik als meetapparaat binnenshuis.
- **D1 en D2** worden [KT-0805G](https://jlcpcb.com/partdetail/KT0805G/C2297) en [KT-0805B](https://jlcpcb.com/partdetail/KT0805B/C2293). De nieuwe pads zijn 1,00 × 1,40 mm met 0,90 mm tussenruimte. De groene kleur en kijkhoek veranderen. R2 is nu 1 kΩ zoals R1. De zichtbaarheid door het deksel bij 3,3 V moet nog worden gemeten. Bij deze lage stroom is de datasheethelderheid geen voorspelling van het eindresultaat.
- **Weerstanden** zijn UNI-ROYAL Basic 0805, 1%, 125 mW. R3 en R4 blijven 4,7 kΩ. R7 t/m R13 blijven 10 kΩ. De resetbias en de pulldown van GPIO12 zijn behouden. De Samsung- en Yageo-condensatoren blijven Basic.
- **J3 en J5** blijven originele JST-SH-connectoren. De goedkopere alternatieven vragen 2,50 mm lange ankerpads tegenover de huidige 1,80 mm. Ook de kabelpassing is onbevestigd. **J6 en J7** blijven [HCTL PM254-2-04-S-8.5](https://jlcpcb.com/partdetail/PM254204S85/C3975149), verticale vrouwelijke 2×4-bussen op 2,54 mm steek. De bus wordt vastgesoldeerd, de module steekt met pencontacten in de bus en wordt vastgehouden door contactveren. Er is geen klikvergrendeling. **J8 en J9** blijven [Hong Cheng 2×19](https://jlcpcb.com/partdetail/HCPM25485H2x19PS/C22436165). Ondersteun de bussen tijdens wisselen. Laat de behuizing de krachten op de SMA-aansluitingen opvangen.

## Elektrische controle

| Aansluiting | J6 · HSPI | J7 · VSPI |
|---|---|---|
| 1 en 2 | GND en 3,3 V | GND en 3,3 V |
| 3 · CE | GPIO16 · J9.24 | GPIO22 · J9.6 |
| 4 · CSN | GPIO15 · J9.32 | GPIO21 · J9.12 |
| 5 · SCK | GPIO14 · J8.23 | GPIO18 · J9.18 |
| 6 · MOSI | GPIO13 · J8.29 | GPIO23 · J9.4 |
| 7 · MISO | GPIO12 · J8.25 | GPIO19 · J9.16 |
| 8 · IRQ | open | open |

Alle 140 bestaande pinaansluitingen komen overeen met de geëxporteerde v2.6-netlijst. De tien GPIO-paden zijn ook tegen de tabel gecontroleerd. OLED op SDA GPIO4 en SCL GPIO5, D2 op GPIO27, SW1 op GPIO26, SW2 op GPIO25. TP1 en TP2 zijn nieuwe 1,5 mm meetpads voor 3,3 V en GND tussen de modules, zonder soldeerpasta of plaatsing. De markeringen bij de radiobussen wijzen pin 1 als GND aan.

- KiCad 10.0.6 geeft [nul ERC-fouten en waarschuwingen](JLCPCB/Electrical-Rule-Check.txt) en [nul DRC-overtredingen, open verbindingen en pariteitsverschillen](JLCPCB/Design-Rule-Check.txt) na het hervullen van de koperzones. De ontwerpregels van v2.6 bleven behouden.
- Na deze controles zijn negen Gerberlagen en twee Excellon-bestanden geëxporteerd. De omtrek loopt van 0 tot 55 en 0 tot 69 mm. Alle 150 pasta-openingen komen per onderdeel overeen met de padcentra. De boorcentra van de 79 gemetalliseerde via’s met een boring van 0,30 mm komen binnen 0,0005 mm per as overeen met de afgeronde boorcoördinaten. De zes ongeplateerde gaten zijn twee schakelaarpennen en vier OLED-gaten. De Gerber-analyse gaf nul bevindingen.

## Pinout en productiecontrole

De [pinoutcontrole](Pinout-controle.csv) volgt de [38-pins ESP32-DevKitC V4 met WROOM](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html#header-block). Gebruik de buitenste rijen van J8 en J9. Pin 1 t/m 19 van de linker DevKit-header komen overeen met de oneven pads 1 t/m 37 van J8. Voor de rechter header zijn dit de even pads 2 t/m 38 van J9. GPIO16 moet beschikbaar zijn voor CE van J6. De WROVER-variant reserveert die pin.

Alle 142 pinaansluitingen in het schema, inclusief TP1 en TP2, zijn vergeleken met de PCB en de netnamen in de bovenste koper-Gerber. De padposities en netten van de vorige v2.7 zijn behouden. De controle omvat ook de IPC-D-356-export, de fysieke samenhang van de kopersporen in het ontwerp en de GPIO-instellingen in het ontvangsttestprogramma. Beide IRQ-pinnen blijven open. Alle 213 spoorsegmenten op F.Cu en 25 op B.Cu komen met de bijbehorende Gerbers overeen. Dit zijn digitale controles. Controleer het werkelijke DevKit-model en de continuïteit van de eerste geassembleerde print vóór ingebruikname.

## EMC-herziening van v2.7

De [EMC-analyse](EMC-controle.csv) geeft 0 fouten, 4 waarschuwingen en 12 informatieve meldingen. De score steeg van 80,5 naar 91,0 op 100. Alle vier waarschuwingen blijven zichtbaar. De ontwerpregels, meetinstellingen en grenswaarden zijn ongewijzigd.

- **VSPI_CE** loopt tussen de aansluitingen van J9. De route heeft nu twee laagwissels in plaats van drie. Het langste deel ligt op de bovenlaag. De onderbreking in het referentievlak geeft geen GP-001-waarschuwing meer.
- **Retourstromen** voor de acht gemelde netten zijn verbeterd. Twee korte stukken van 3,3 V liggen nu volledig op F.Cu, waarmee vier voedingsvia’s vervallen. Er zijn 19 GND-via’s toegevoegd, waaronder één om het massavlak bij MODE te verbinden. Alle 22 resterende signaal- en voedingsvia’s hebben een GND-via binnen 1 mm. De grootste [gemeten hartafstand](GND-vias.csv) is 0,9919 mm. De bijbehorende GND-via’s raken het gevulde massavlak op beide lagen.
- **VSPI_SCK en BOOT** blijven vrij van de eerder verholpen GP-001-fouten. VSPI_SCK loopt volledig op F.Cu. Bij beide BOOT-overgangen staan GND-via’s.

| Signaal | Goedgekeurde meetpunten | Waarvan binnen via-vrijruimte |
|---|---:|---:|
| VSPI_CE | 25 van 25 | 6 |
| VSPI_MOSI | 15 van 15 | 4 |
| VSPI_SCK | 17 van 17 | 0 |
| BOOT_IO0 | 33 van 33 | 4 |

De [steekproef](EMC-meetpunten.csv) gebruikt de standaardzoekstraal van 0,5 mm. De tool accepteert de noodzakelijke vrijruimte rond een via. De uitslag garandeert geen ononderbroken koper onder elke millimeter spoor.

### Vier geaccepteerde connectormeldingen

CK-003 meldt de nabijheid van HSPI_SCK bij J6 en J8 en van VSPI_SCK bij J7 en J9. Deze vier sockets zijn de daadwerkelijke aansluitingen van de twee kloklijnen. De meldingen zijn voor dit ontwerp geaccepteerd. Controleer de signaalflanken en emissies met de werkelijke modules op de proefprint. De analyse is geen fysieke EMC-test of certificering.

Gebruik de Gerbers met **79 gemetalliseerde boringen en 6 ongeplateerde gaten**. De opnieuw gegenereerde BOM, CPL en aantallenlijst zijn byte voor byte gelijk aan de vorige v2.7. Printomtrek, montagegaten, schema, firmware, behuizing, STL en 3MF zijn behouden.

## Voor vrijgave bij JLCPCB

Controleer in bovenaanzicht met USB-C links en de SMA-richting naar beneden. Alle 26 CPL-posities en hoeken volgen de KiCad-export, met hoeken modulo 360°. JLCPCB kan een andere nulhoek gebruiken. De v2.7-bestanden zijn niet extern geüpload.

1. De kathode van D1 en D2 moet op het onderste GND-vlakje liggen, respectievelijk x 52,20 en y 9,95 of 17,95 mm vanaf linksboven. Gebruik de kathodemarkering. De groene KENTO-tekening noemt de kathode aansluiting 2, terwijl het KiCad-symbool hiervoor pad 1 gebruikt.
2. SW1 wijst naar de rechterrand. Controleer de twee paspennen en of de fabrikant een paneelrand vereist. SW2 ligt op x 27,50 en y 66,00 mm, met lange zijde horizontaal. Controleer de twee contactparen vóór inschakelen.
3. J3 en J5 openen naar rechts. Laat de plaatsing van de vier hoge SMD-bussen en de aanzuigmogelijkheid bevestigen. De lokale KiCad-modellen zijn vereenvoudigde maatmodellen. Een generiek model in de assemblagepreview kan afwijken.

## Behuizing en proefmontage

Het [Bambu-project](Enclosure/Vepando-v2.7-behuizing.3mf) bevat de [behuizing](Enclosure/Vepando-v2.7-behuizing.stl) en het [achterdeksel](Enclosure/Vepando-v2.7-achterdeksel.stl). De behuizing meet 66,80 × 84,20 × 31,80 mm en heeft extra ruimte voor MODE. De buitenplaat van het deksel blijft 66,44 × 83,84 × 2,20 mm. De geleider steekt 12 mm naar binnen. Het USER-kanaal van 3,4 mm ligt op x 31,12 en y 71,52 mm in de printstand van het deksel. Gebruik een stomp kunststof pennetje van circa 2 mm. Er zit geen losse knop in de geleider.

Beide STL’s vormen elk één gesloten volume. De driehoeken van het Bambu-project komen na verplaatsing overeen met de STL’s. Bambu Studio 02.09.01.70 heeft beide delen samen gesliced met het bestaande A1-profiel, 0,2 mm nozzle, 0,10 mm laaghoogte, PLA en zonder supports. Schatting 318 lagen, 39,88 g en 6 uur 6 minuten. De slicer meldt beperkingen voor traditionele timelapse. Proefprint en montage zijn nog niet uitgevoerd.

Monteer eerst het OLED met het scherm naar het venster. Controleer de afstandsbussen en de schroefkoppen bij H1/H2 onder de DevKit. Monteer de carrier en daarna de 38-pins WROOM-32U DevKit in de buitenste rijen met USB-C links. Controleer de werkelijke modulehoogte, kabelruimte, antennesteunen en vrije beweging van beide schakelaars vóór het sluiten. De penlengtes en de uiteindelijke stapelhoogte hangen af van de ingekochte modules.

## Ontvangsttest

Het [optionele PlatformIO-testproject](Receiver/src/main.cpp) is gebouwd voor esp32dev met espressif32 6.11.0. Flashgebruik 291.645 bytes en RAM-gebruik 22.024 bytes. Het is niet op hardware geladen. De code gebruikt de twee SPI-bussen op 4 MHz en controleert de registerwaarden vóór het activeren van de ontvangers. Auto-acknowledgement staat uit. Zie de [Nordic-specificatie](https://docs-be.nordicsemi.com/bundle/nRF24L01P_PS_v1.0/raw/resource/enus/nRF24L01P_PS_v1.0.pdf).

1. Meet eerst zonder radio’s de polariteit en de 3,3 V op TP1 ten opzichte van TP2 en aan beide bussen. Schakel uit, plaats beide modules zonder zijdelingse belasting en test opnieuw met OLED aan. Meet voedingsdip en rimpel en herhaal koude start en reset met J6 geplaatst vanwege GPIO12.
2. Test met eigen bekende VEP22-meetpakketten. MODE laag kiest kanaal 76 op beide radio’s. MODE hoog kiest 76 op A en 40 op B. De vaste payload bestaat uit vier little-endian 32-bits woorden met herkenningswaarde 0x56455032, runnummer, volgnummer en volgnummer XOR 0xA5A5A5A5. De ontvangers gebruiken 1 Mbit/s en CRC van twee bytes.
3. Vergelijk bij lage bekende pakketsnelheid de tellers op het optionele SSD1306-scherm en via serieel op 115200 baud. Wissel bij uitgeschakelde voeding de twee modules om. Controleer gelijke ontvangst bij dezelfde bron, kanaalscheiding en het resetten van beide tellers via USER. D2 toont activiteit en knippert bij mislukte registercontrole.
4. De tellers tellen geldige frames, inclusief eventuele herhalingen. Ze meten geen absolute signaalsterkte in dBm. Polling en schermupdates kunnen bij hoge pakketsnelheden frames missen. Voor een verliesmeting zijn een bekend aantal unieke testframes en aparte vergelijking van volgnummers nodig.
