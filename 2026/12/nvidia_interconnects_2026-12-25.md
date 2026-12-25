# NVIDIA networking hardware inventory: change report 2026-12-25

**3 added, 0 removed, 0 changed.** All three additions are backfill: eight LinkX part numbers that were already in NVIDIA's ordering tables but missing from our inventory. They are not new on the NVIDIA site; their ordering pages date from August 2022. Earlier checks missed them because `SFP25G-…` is not a usual NVIDIA prefix, and because the `_E` part numbers differ from recorded models only by that suffix.

Effect: 436 -> 439 products, of which 248 are retired (was 247). Schema stays v11.

Run: 9 index pages, 140 manual links (133 hardware manuals and 7 UFM software manuals, the same number as on 2026-12-24), and all their subpages.

## Added

| Category | Model | Status | Part numbers in the manual | Details | Source |
|---|---|---|---|---|---|
| LinkX accessory (backfill) | MAM1Q00A-QSA_E | active | `MAM1Q00A-QSA_E` | Extended-temperature version of MAM1Q00A-QSA. QSFP to SFP+ adapter, 40Gb/s port to 10GbE | [ordering table](https://networking-docs.nvidia.com/mam1q00aqsadnmx/ordering-information) |
| LinkX accessory (backfill) | MAM1Q00A-QSA28_E | active | `MAM1Q00A-QSA28_E` | Extended-temperature version of MAM1Q00A-QSA28. QSFP28 to SFP28 adapter, 100Gb/s port to 25GbE | [ordering table](https://networking-docs.nvidia.com/mam1q00aqsa28dnmx/ordering-information) |
| LinkX AOC (backfill) | SFP25G-AOCxxM-TG | no_longer_for_sale | `SFP25G-AOC03M-TG`, `SFP25G-AOC05M-TG`, `SFP25G-AOC07M-TG`, `SFP25G-AOC10M-TG`, `SFP25G-AOC20M-TG`, `SFP25G-AOC30M-TG` | Customized 25GbE SFP28 active optical cable, aqua, 3 to 30 m. Documented in the MFA2P10 manual | [ordering table](https://networking-docs.nvidia.com/mfa2p10axxx25/ordering-information) |

The manuals give no NVIDIA SKU (`980-…`) for these parts, so they are recorded as legacy OPNs. The tables have no lifecycle column. Status follows the section of the Interconnect index that links the manual.

## Removed

None.

## Changed

None. No NVIDIA hardware page has an update date later than 2026-12-23, and the pages updated that day were covered by the previous report.

## Coverage gaps

- **MCA7J60-Nxxx**: unchanged. The LinkX index still links it to the MMA4Z00-NS-T manual, so the record has no OPNs.
- **Part numbers mentioned only outside ordering tables, not recorded** (unchanged): `900-9D3L6-00CN-SA0`, `MCX542A-ACAN`, `MCX623439MN-CDAB`, `MCX753436AS-HEAB`, `MBF2H516A-EECOT`, `MEB000386`, `930-9DPWR-B400-000`, and BlueField-2 OPNs that appear only in revision histories (`MBF2H515B-VEEOT`, `MBF2H515B-VENOT`, `MBF2H522C-AECOT`, `MBF2H522C-AESOT`, `MBS2M512C-AECOT`, `MBS2M512C-AESOT`, `MBF2M516H-EECOT`).
- **No published lifecycle**: 55 hardware records stay `documented`. Their manuals give neither a lifecycle nor an EoL title for them.
- **Not refreshed**: LinkX detail attributes (reach, medium, fabric) were not re-compared field by field.

Switch and appliance FRUs and the UFM software manuals are left out by the owner's decision of 2026-12-22.

---
Generated for `data/nvidia-interconnects.json` (schema v11, snapshot 2026-12-25) in https://github.com/pi4-dev/nvidia-networking. Report page: https://pi4-dev.github.io/nvidia-networking/
