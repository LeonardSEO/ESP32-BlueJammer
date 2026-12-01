// VOORLOPIG / NIET GEVALIDEERD VOOR PRINTEN
// Gebaseerd op de reguliere DIY-STL, niet op de Ebyte- of perfboardvariant.
// De bron-STL blijft ongewijzigd. Controleer het gerenderde model in de slicer.
// Maten en posities staan in millimeters en in het coördinatenstelsel van die STL.
use <branding/vepando-logo.scad>;

// De werkelijke USB-C-stekker, connectorhoogte en devboard zijn nog onbekend.
// Dit is een voorlopige zijopening van 14 mm breed en 10 mm hoog.
// Onderbouwd met een voorbeeldkabel en een aangenomen devboardhoogte;
// de werkelijk gekozen USB-C-poort en kabel kunnen andere maten hebben.
usb_zijopening = true;
usb_min = [130.5, 102.8, 1.5];
usb_maat = [6.0, 14.0, 10.0];

// Twee voorlopige coax-doorvoeren aan de bestaande kant van de behuizing.
// De exacte connector, hoogte, moer en module blijven te kiezen; geen RF-circuit.
// De top- en bodemuitsparing moeten bij een 24 mm samengestelde diepte uitlijnen.
antenne_openingen = true;
antenne_diameter = 7.5;
antenne_x_afstand = 15.3;
antenne_voordiepte = 18.0;
samenstelling_bodem_diepte = 24.0;
top_midden_x = 160.4669323;

module antenne_uitsnijdingen() {
    for (zijde = [-1, 1]) {
        // Bovenste schaal: z is diepte vanaf de buitenzijde van het front.
        translate([top_midden_x + zijde * antenne_x_afstand, 168.5, antenne_voordiepte])
            rotate([90, 0, 0]) cylinder(h = 5, d = antenne_diameter, $fn = 64);
        // Onderste schaal ligt gespiegeld en apart in de bron-STL.
        translate([bodem_midden[0] - zijde * antenne_x_afstand, 168.5, samenstelling_bodem_diepte - antenne_voordiepte])
            rotate([90, 0, 0]) cylinder(h = 5, d = antenne_diameter, $fn = 64);
    }
}

// Gravure vanaf de vlakke buitenzijde van het onderste behuizingsdeel.
// In zwarte kunststof blijft de gravure zwart; maak hem eventueel wit met verf.
graveer_branding = true;
graveer_diepte = 0.4;

// Vier voorlopige steunen op de bodem, inclusief centreerpennen voor de 2,2 mm gaten.
// De aangenomen diepte van de gemonteerde behuizing is 24,0 mm en het
// printoppervlak ligt op 16,2 mm. De 1,6 mm dikke PCB rust dus op z = 6,2 mm
// in de afdrukoriëntatie van het onderste STL-deel. Controleer de echte zitting.
steunen_inschakelen = true;
steun_diameter = 4.8;
pen_diameter = 1.8;
steun_begin_z = 1.0;
steun_boven_z = 6.2;
pen_hoogte = 1.75;
bodem_midden = [99.5330677, 130.0];
// De achterste twee steunen gebruiken H5/H6 in het midden om twee indicatieve
// module-enveloppen vrij te houden; H3/H4 op de print zijn een alternatief.
printgaten_behuizing = [[-21, -2.5], [21, -2.5], [-4.5, 24], [4.5, 24]];

module pcb_steunen() {
    for (gat = printgaten_behuizing) {
        // Onderste deel wordt in de gesloten behuizing om de Y-as gekeerd.
        translate([bodem_midden[0] - gat[0], bodem_midden[1] + gat[1], steun_begin_z])
            cylinder(h = steun_boven_z - steun_begin_z, d = steun_diameter, $fn = 48);
        // Een kleine overlap tussen pen en steun helpt een gesloten 3D-unie.
        translate([bodem_midden[0] - gat[0], bodem_midden[1] + gat[1], steun_boven_z - 0.1])
            cylinder(h = pen_hoogte + 0.1, d = pen_diameter, $fn = 48);
    }
}

// VOORLOPIGE lokalisatie voor Adafruit 326 STEMMA QT, gebaseerd op de
// fabrikant-printtekening en centrering in het oorspronkelijke venster.
// Printvoorvlak op z=4,0 mm en 1,6 mm PCB-dikte zijn aannames; de pinnen
// houden het scherm nog niet vast. Meet het echte scherm en ontwerp borging.
oled_steunen_inschakelen = true;
oled_steun_diameter = 3.2;
oled_pen_diameter = 2.0;
oled_print_voorkant = 4.0;
oled_pen_hoogte = 1.8;
oled_gaten = [[-12.315, 3.389], [-12.315, 30.059], [11.815, 3.389], [11.815, 30.059]];

module oled_steunen() {
    for (gat = oled_gaten) {
        translate([top_midden_x + gat[0], 130.0 + gat[1], 1.0])
            cylinder(h = oled_print_voorkant - 1.0, d = oled_steun_diameter, $fn = 48);
        // De 0,1 mm overlap verbindt pen en steun in de beoogde boolean.
        translate([top_midden_x + gat[0], 130.0 + gat[1], oled_print_voorkant - 0.1])
            cylinder(h = oled_pen_hoogte + 0.1, d = oled_pen_diameter, $fn = 48);
    }
}

module branding_uitsnijding() {
    // De logo-omtrek is gespiegeld omdat deze van onderaf wordt bekeken.
    translate([99.5330677, 122.0, -0.02])
        linear_extrude(height = graveer_diepte + 0.02, convexity = 10)
            vepando_logo_2d();
    translate([99.5330677, 132.0, -0.02])
        linear_extrude(height = graveer_diepte + 0.02, convexity = 10)
            mirror([1, 0, 0])
                text("Leonard van Hemert", size = 2.2, font = "Arial:style=Bold", halign = "center", valign = "center");
}

difference() {
    union() {
        import("referentie/ESP32-RF_DIY-PCB_enclosure.stl", convexity = 10);
        if (steunen_inschakelen) pcb_steunen();
        if (oled_steunen_inschakelen) oled_steunen();
    }
    if (usb_zijopening) translate(usb_min) cube(usb_maat);
    if (antenne_openingen) antenne_uitsnijdingen();
    if (graveer_branding) branding_uitsnijding();
}
