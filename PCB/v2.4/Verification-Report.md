# Vepando v2.4 review — on-board MODE slide switch

The 55 × 69 mm carrier uses SW1, a C&K PCM12SMTR maintained side-actuated slide switch, in the space previously used by J4. It sits between J3 (OLED) and J5 (BOOT/RESET) on the right edge. The actuator projects approximately 0.75 mm past the board. The nominal right edge of the adjacent radio module PCB is at X = 48.39 mm, leaving approximately 3.21 mm to the switch housing. The housing and lever are below the radio PCB seating plane.

## Electrical and mechanical checks

| Lever direction | Switch terminals | GPIO26 |
|---|---|---|
| Toward J5 | 1–2 closed | Low, connected to ground |
| Toward J3 | 2–3 closed | High through R8, 10 kΩ to DevKit 3.3 V. Terminal 3 is unused. |

The switch controls the MODE input. The supplied packet-counter firmware does not read GPIO26. The front footprint follows the KiCad PCM12 land pattern, with three signal pads, four mechanical solder tabs and two 0.90 mm non-plated locating holes. The local footprint omits the silkscreen outline of the protruding lever. Its fabrication geometry, land pattern and native STEP model are retained. The manufacturer's terminal table and drawing were checked against this orientation. [C&K manufacturer drawing](https://www.littelfuse.com/assetdocs/littelfuse-ck-slide-pcm-series-datasheet?assetguid=d2f6a96c-7a9a-4c4e-a5aa-4fe3075dffe5) · [Local drawing, page 1](Mode-Switch-Drawing.pdf)

## Assembly and fabrication

- JLCPCB lists SW1 as C221841, Extended, SMT assembly, Economic and Standard. On 2 December 2026 its public catalog showed 6,896 pieces. Ten boards use ten switches, approximately USD 10.59 in switch parts before attrition or service fees. All 15 BOM lines covered the nominal ten-board quantities at lookup. [JLCPCB part](https://jlcpcb.com/partdetail/CK-PCM12SMTR/C221841) · [LCSC part](https://www.lcsc.com/product-detail/C221841.html) · [Stock check](Ten-Board-Stock-Check.csv)
- KiCad ERC found zero errors or warnings. DRC after zone refill found zero violations, zero unconnected pads and zero schematic parity issues. The local copper changes clear the new footprint and its locating holes. [ERC](JLCPCB-Review/Electrical-Rule-Check.txt) · [DRC](JLCPCB-Review/Design-Rule-Check.txt)
- The BOM and CPL were generated from the same v2.4 sources and matched all 27 front SMD designators in 15 BOM groups. SW1 occurs once in each file at X 52.60 mm, Y −51.80 mm, top, 90° in the CPL. All seven supplier pad centers project inside their intended lands. The Gerber audit matched all 191 front paste flashes and zero back paste flashes, four outline edges, 55 plated via drills, four 2.70 mm OLED holes and both 0.90 mm switch holes. [Placement overlay](JLCPCB-Review/Top-Placement-Proof.svg)
- The local viewer shows SW1 and both lever positions under **MODE switch**. The browser check exercised the switch toggle, the assembled view and the two radio contact grids. [Assembly viewer](Assembly-Views/Assembly-Viewer.html) · [Switch detail](Assembly-Views/Mode-Switch-Review.png)

## First article and supplier acceptance

Use the inner Gerber ZIP at the PCB upload step. Supply the v2.4 BOM and CPL separately for top assembly. Select black mask and white silkscreen. Check SW1's lever faces the right edge in the JLCPCB placement preview. Actual job allocation, physical access with the chosen modules and cables, and operation of the assembled board remain open. No order was submitted.
