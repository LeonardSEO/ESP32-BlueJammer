# Top-side placement review

Use the Gerber ZIP, BOM and CPL from the same review package. The two CSVs replace the previous upload. Import the CPL as supplied, starting with a fresh placement preview. The angles below already include the library corrections. The viewing direction is from above with USB-C on the left. [Placement proof](Top-Placement-Proof.svg)

| Item | KiCad → JLCPCB angle | What to see in the job drawing |
| --- | --- | --- |
| J1, J2 · Samtec C6234825 | 180° → 0° | Six contacts per socket on the right half of each DevKit row. Supplier contact 1 is at the upper right of each staggered pattern. The F option has 3 µin contact gold. |
| J8, J9 · Samtec C5274946 | 180° → 180° | Twelve contacts on the left half of each row. CPL centres in mm are (17.11, −4.00) and (17.11, −29.40). The six- and twelve-contact sections are collinear. Each row has a bare clearance hole between them. |
| J6, J7 · Hanxia C46635843 | 180° → 0° | Four solder tails face the SMA edge (bottom), three face the DevKit. The two unkeyed sockets sit horizontally. The carrier numbers the mating radio from the right. The public socket drawing numbers the same seven independent contacts from the left in this placement. Align each radio's pin 1 to the board's printed 1 on the right. |
| U1 · AP2112K, C51118 | 0° → 270° | Three leads face left, two face right. Pin 1 is upper left on USB 5 V, pin 2 is left centre on ground and pin 5 is upper right on radio 3.3 V. |
| J3–J5 · JST SH | 90° → 90° | Cable entries face the right edge. Signal contacts face left, with contact 1 lowest. Both hold-down tabs land on the large pads. |
| D1, D2 · Kingbright | 90° → 90° | Cathode at the lower end on ground, anode at the upper end on its resistor. The supplier symbol calls the cathode 2. KiCad calls it 1. The check used A/K electrical function. |
| SW2 · PTS810 | 0° → 0° | Four terminals. Manufacturer terminals 1/2 share the upper row and 3/4 share the lower row. The switch closes between those rows. |
| C1–C4 and all eight resistors | Capacitors 90°, resistors 0° | Both contacts of each nonpolar part land on the corresponding pair of pads. |

## Verification

Read the 102 board pads for the 25 populated references using KiCad MCP. Exported the parts and native positions from the project with KiCad CLI 10.0.6. Compared every final CPL centre with the native placement export. For 13 of the 14 BOM lines, transformed the public LCSC footprint lands about their published origins using the submitted counterclockwise angles. Matched each projected centre to a distinct board pad, accounting for electrical terminal names, the unkeyed radio socket numbering and the JST hold-downs. All 78 centres fell inside the corresponding copper lands. The largest centre difference was 0.163 mm at U1, between two land-pattern recommendations.

For the other 24 lands (J8 and J9), reconstructed the twelve-way footprint from Samtec revision D, figure 3. The 2.54 mm pitch, 5.11 mm outer span, 1.30 mm inner gap and 1.02 mm pad width match the board. The part is the vertical, unkeyed strip without locking clips. Both placements are present in the BOM and CPL. The LCSC product page exposed no public footprint graphic for this code. JLCPCB's submitted screenshot showed the pads without a socket body. The manufacturer check establishes the geometry. JLCPCB still needs to confirm both long strips in the job's assembly drawing and its machine setup.

The diagram uses gold for actual board lands and green for the independently transformed land centres. The holes come from the exported NPTH file. All nine Gerber layers, both drill files and the Gerber job matched the previous fabrication export after normalizing creation timestamps. KiCad ERC, DRC and schematic parity returned zero findings. No corrected job upload, factory review, physical insertion test or assembled-board test was performed.

## Re-export

Update the BOM from the schematic MPN and LCSC fields. Export native KiCad positions in millimetres, top side, SMD only, excluding DNP. Keep native centres and apply the following offsets once to the raw top-side KiCad angles, modulo 360°. Add 180° for C6234825 and C46635843. Subtract 90° for C51118. Retain the native angles for the other listed codes. A future substitute requires its own library comparison.

Sources include the [JLCPCB CPL specification](https://jlcpcb.com/help/article/pick-place-file-for-pcb-assembly), [Samtec land drawing, figure 3](https://suddendocs.samtec.com/prints/ssm-1xx-xxx-xx-xx-xx-x-xx-footprint.pdf#page=2), [long Samtec socket](https://jlcpcb.com/partdetail/Samtec-SSM_112_LSV/C5274946), [short Samtec socket library](https://www.lcsc.com/product-detail/C6234825.html), [Hanxia type B drawing](https://datasheet.lcsc.com/datasheet/pdf/cb4e3a2eb496df65973f4aa9b30793a7.pdf), [Hanxia socket library](https://www.lcsc.com/product-detail/C46635843.html), [regulator library](https://www.lcsc.com/product-detail/C51118.html), [green LED library](https://www.lcsc.com/product-detail/C5875740.html), [blue LED library](https://www.lcsc.com/product-detail/C5554162.html) and [C&K terminal drawing](https://datasheet.lcsc.com/datasheet/pdf/9ac992ed606e32e1a05ee92be38006dd.pdf#page=2).
