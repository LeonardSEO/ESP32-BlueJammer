# Cleanup record

Each directory listed in the first table includes its contents. `PCB/v1.0-rc1/` is the initial release; revisions v2.0 through v2.7 followed the same route and are not repeats of this cleanup. The 20 firmware binaries live in `Firmware/` with their original relative names and checksums. The 15 paths in the first table were approved and removed on 1 December 2026. All retained paths were checked before and after cleanup.

## Removed after approval

| Path | Reason |
| --- | --- |
| `Upstream-PCB-Pending-Review/` | Original third-party Gerbers, drills, and ordering note. This was the lowercase `pcb/` folder. macOS treats it as the same name as `PCB/`, so it was moved intact. |
| `pcb.rar` | Original upstream board archive. |
| `Gallery/` | Upstream board and prototype images. The release includes images of the Vepando board and enclosure. |
| `3D files/ESP32-RF_Ebyte_DIY-PCB_enclosure/` | Alternate upstream enclosure. |
| `3D files/PerfboardBuild/` | Upstream perfboard enclosure variants. |
| `Upstream-README-Pending-Review.md` | Previous upstream README, preserved byte-for-byte under this name. Attribution and the source link are retained in the new release. |
| `carrier-JLCPCB-kandidaat/` | Prior-language copy of the current design and its candidate exports. |
| `carrier-OT8921-review/` | Superseded intermediate PCB and exports. The component references and fabrication requirements are in the release. This also removes the old local datasheet cache. |
| `carrier-prototype/` | Superseded carrier prototype. |
| `carrier-prototype-v2/` | Superseded carrier prototype. |
| `carrier-prototype-stl-fit/` | Superseded PCB fit prototype and intermediate exports. |
| `Vepando-ESP32-carrier-ontwerp.zip` | Earlier design snapshot. |
| `analysis/` | Generated analysis state. |
| `result.json` | Prior generated result. |
| `.DS_Store` | macOS Finder metadata. |

## Retain for source or configuration

| Path | Reason |
| --- | --- |
| `3D files/ESP32-RF_DIY-PCB_enclosure/` | Original unmodified regular enclosure STL and 3MF. Retain the source reference for enclosure provenance and future geometry work. |
| `carrier-prototype-stl-module-layout/` | Contains the editable enclosure work and its generation inputs. In particular, retain `behuizing-vepando-BAMBU-concept-NIET-PRINTEN.3mf`, `behuizing-vepando-Bambu-werkbasis.3mf`, `behuizing-review/maak-reviewmodel.py`, and their referenced inputs. The release contains finished meshes. |
| `.kilo/` | Local tool configuration. |
| `LICENSE` | Original license text. |
| `Firmware/` | Preserved original firmware archive, including the locked binaries. |
| `PCB/v1.0-rc1/` and `README.md` | Initial release, and the project index. |

## Revisions after this record

v2.0 to v2.7 were designed after this cleanup and live in their own `PCB/` folders. Each carries a verification report; the current design is [v2.7](PCB/v2.7/README.md). Nothing in this record was undone by them.
