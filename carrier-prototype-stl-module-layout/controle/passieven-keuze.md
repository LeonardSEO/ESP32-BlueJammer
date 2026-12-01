# Voorlopige LED- en weerstandskeuze

Dit is een ontwerpkeuze voor het concept, geen geverifieerde bestellijst. Beschikbaarheid, verpakking, de uiteindelijke montage en passend licht naar buiten zijn niet gecontroleerd. De fabrikantnummers, datasheetlinks en `BOM_Choice = PROVISIONAL` staan ook in het schema en de PCB. De CSV bevat alleen schemaonderdelen en mist de afzonderlijk te kiezen ESP32, OLED en modules.

| Referenties | Voorlopig onderdeel | Specificatie uit fabrikantbron |
|---|---|---|
| D1 POWER | [Kingbright APT2012CGCK](https://www.kingbrightusa.com/images/catalog/SPEC/APT2012CGCK.pdf) | Groene 0805-led; 2,0 × 1,25 × 0,75 mm; pin 1 kathode. |
| D2 STATUS | [Kingbright APT2012SURCK](https://www.kingbrightusa.com/images/catalog/SPEC/APT2012SURCK.pdf) | Rode 0805-led; 2,0 × 1,25 × 0,75 mm; pin 1 kathode. |
| R1/R2 | [YAGEO RC0805FR-071KL](https://www.yageogroup.com/component-documentation/download/specsheet/RC0805FR-071KL) | 1 kΩ, 1%, 0805, 0,125 W bij 70 °C. |
| R3/R4 | [YAGEO RC0805FR-074K7L](https://www.yageogroup.com/component-documentation/download/specsheet/RC0805FR-074K7L) | 4,7 kΩ, 1%, 0805, 0,125 W bij 70 °C. |
| R7/R8 | [YAGEO RC0805FR-0710KL](https://www.yageogroup.com/component-documentation/download/specsheet/RC0805FR-0710KL) | 10 kΩ, 1%, 0805, 0,125 W bij 70 °C. |

## Footprint en opdruk

De beide LED-datasheets tekenen hetzelfde aanbevolen soldeerpatroon: rechthoekige pads van nominaal **1,25 × 1,10 mm**, met **1,10 mm** tussenruimte en dus **2,35 mm** hart-op-hart. De lokale footprint `CarrierLocal:LED_APT2012_0805` gebruikt deze nominale koperafmetingen op F.Cu en neemt dezelfde padmaat als startwaarde voor masker en pasta. De witte lijn links markeert pin 1/kathode. Controleer vóór productie de aangepaste maskers, pasta, fabricage- en assembleerregels bij de gekozen fabrikant; een andere LED kan een ander patroon of andere polariteit hebben. De generieke 3D-ledweergave is een indicatie.

R1–R4 en R7–R8 behouden de generieke KiCad `R_0805_2012Metric`-footprint. De fabrikant geeft voor deze YAGEO-weerstanden een body van 2,0 ± 0,1 × 1,25 ± 0,1 × 0,5 ± 0,1 mm op. Daarmee is de nominale behuizingsgrootte vergeleken, maar een fabrikant-specifiek landpatroon en de uiteindelijke soldering zijn nog niet afzonderlijk vrijgegeven. De maximale opgegeven bodyhoogte van 0,6 mm is zonder soldeer; vooral de ruimte bij R8 en de achterste module moet in de werkelijke assemblage worden gecontroleerd.

D2 en R2 zijn elk 0,20 mm naar rechts verschoven om ruimte tussen de LED-courtyard en montagegat H3 te houden. Hun verdere positie, lichtgeleiding en zichtbaarheid in de behuizing zijn niet fysiek beoordeeld.

## Elektrisch

Bij een aangenomen 3,30 V en een 1 kΩ-weerstand met 1% tolerantie begrenst zelfs de vereenvoudigde bovenberekening zonder LED-spanningsval de stroom op ongeveer 3,33 mA; de weerstandsdissipatie is dan maximaal circa 11 mW. De LED-datasheets geven een maximale continue stroom van 30 mA bij 25 °C; houd rekening met eventuele temperatuurderating. Dit is alleen een grensberekening onder die aannames, geen meting van de werkelijke stroom of de 3,3 V-uitgang/GPIO van het nog te kiezen devboard. De genoemde lichtsterktes zijn bij 20 mA gespecificeerd en voorspellen de zichtbaarheid bij de lagere carrierstroom niet. Controleer helderheid en eventuele lichtgeleiders na montage.

`controle-passieven.py` controleert de opgeslagen onderdeelvelden, de geometrie in lokale footprint en PCB en de kathodeverbinding. De KiCad ERC/DRC met schema/print-pariteit is eveneens uitgevoerd. Deze controles bewijzen geen fysieke montage, leverbaarheid, lichtsterkte of geschiktheid van een ander onderdeel.
