# NVIDIA networking hardware inventory — change report 2026-12-07

This run re-read the nine index pages (139 links: 132 hardware manuals and 7 UFM software manuals) and 676 manual pages: ordering, introduction, specification, kit and replacement-part pages. The completeness check found ordering-table part numbers that were not in the inventory. **14 records added, 0 removed, 10 records changed.** All of them are *backfill*: they were already published but missing from the JSON. The newest source is the Q3xxx XDR switch manual page updated 2026-11-24, which earlier runs did not read. No product lifecycle status changed: every SKU lifecycle found in the ordering tables matches the inventory. Schema stays v11.

## Added (backfill)

| Section | Model | Status | NVIDIA OPN | Legacy OPN | Key data | Source |
|---|---|---|---|---|---|---|
| LinkX transceiver | 980-9IAH3-00XM00 | active | 980-9IAH3-00XM00 | — | 1600G twin-port OSFP **finned (IHS)**, 2xDR4, 2x MPO-12/APC, SMF, 500 m, CPO interoperable, IB (Q3450-LD CPO topology) | [xdrswitcheshw](https://networking-docs.nvidia.com/xdrswitcheshw) |
| LinkX transceiver | 980-9IAT3-00XM00 | active | 980-9IAT3-00XM00 | — | 800G single-port OSFP **flat-top (RHS)**, DR4, MPO-12/APC, SMF, 500 m, CPO interoperable, IB | [xdrswitcheshw](https://networking-docs.nvidia.com/xdrswitcheshw) |
| LinkX accessory | 980-9I58G-00N030 | active | 980-9I58G-00N030 | — | Passive SMF fiber, MPO12 APC to MPO12 APC, 30 m | [xdrswitcheshw](https://networking-docs.nvidia.com/xdrswitcheshw) |
| InfiniBand switch module | MQM8510-H | end_of_life | — | MQM8510-H | CS8500 HDR leaf blade, 40x QSFP56 (HDR 200Gb/s) | [cs8500sysum](https://networking-docs.nvidia.com/cs8500sysum) |
| InfiniBand switch module | MQM8520-H | end_of_life | — | MQM8520-H | CS8500 HDR spine blade, 40 ports | [cs8500sysum](https://networking-docs.nvidia.com/cs8500sysum) |
| InfiniBand switch module | MMB8500 | end_of_life | — | MMB8500 | CS8500 x86 dual-core chassis management module | [cs8500sysum](https://networking-docs.nvidia.com/cs8500sysum) |
| DPU accessory | 930-9DAX5-0015-000 | documented | 930-9DAX5-0015-000 | — | BlueField-3 auxiliary kit, self-hosted PCIe Gen5/4 x16, 2x 150 mm Cabline SA-II Plus | [bf3dpu](https://networking-docs.nvidia.com/bf3dpu) (also bf3controllerhw) |
| DPU accessory | 930-9DAX4-0035-000 | documented | 930-9DAX4-0035-000 | — | BlueField-3 auxiliary kit, PCIe Gen4 x16, 2x 350 mm harnesses | [bf3dpu](https://networking-docs.nvidia.com/bf3dpu) (also bf3controllerhw) |
| DPU accessory | 930-9DHAR-0001-000 | documented | 930-9DHAR-0001-000 | — | BlueField-3 150 mm Gen5 FRU harness, Cabline SA-II Plus 60-pin | [bf3dpu](https://networking-docs.nvidia.com/bf3dpu) (also bf3controllerhw) |
| Adapter accessory | MTMK9100-T15 | documented | — | MTMK9100-T15 | ConnectX-7 Socket Direct PCIe auxiliary kit, Gen4/5 x16 card, 2x 150 mm harnesses | [connectx7hw](https://networking-docs.nvidia.com/connectx7hw) (also bf3dpu) |
| Adapter accessory | MTMK9100-T25 | documented | — | MTMK9100-T25 | Same, PCIe Gen4 x16, 2x 250 mm harnesses | [connectx7hw](https://networking-docs.nvidia.com/connectx7hw) |
| Adapter accessory | MTMK9100-T35 | documented | — | MTMK9100-T35 | Same, PCIe Gen4 x16, 2x 350 mm harnesses | [connectx7hw](https://networking-docs.nvidia.com/connectx7hw) |

The two transceivers have a summary record and a detail record each (14 records in total). No LinkX model number is published for the three Q3450 CPO parts, so their OPN is used as the model name.

## Removed

None.

## Changed

| Record | Field | Old -> New | Source |
|---|---|---|---|
| CS8500 (InfiniBand modular, end_of_life) | legacy_opn / part_numbers | — -> `MCS8500-A` (AHX config) / `MCS8500-C` (CDU config) / `MCS8500` / `MCS8500-WL` (chassis) | [cs8500sysum](https://networking-docs.nvidia.com/cs8500sysum) |
| CS8500 | replacement_parts | none -> 14 FRUs (CDU `900-00796`, heat exchanger `AHX-22KW-350MM`, `MTDF-*` blanks, kits, PSU, coolant) | same |
| CS8500 | description | "Manual has no ordering table (family-level record)" -> lists the configurations and chassis OPNs | same |
| MMS4B10-XM (transceiver, active) | legacy_opn | — -> `MMS4B10-XM-RHS` (flat-top, 980-9IAJ0-00XM00) / `MMS4B10-XM` (finned, 980-9IAJ0-00XM01) | [mms4b10xmtro1600g](https://networking-docs.nvidia.com/mms4b10xmtro1600g) |
| MMS4A20 (transceiver, active) | legacy_opn | — -> `MMS4A20-XM800` | [9iat0mosfp800sprhs](https://networking-docs.nvidia.com/9iat0mosfp800sprhs) |
| MFA1A00-xxxx (AOC, no_longer_for_sale) | legacy_opn | — -> `MFA1A00-E001…E100` (12 EDR lengths), `MFA1A00-C003…C100` (8 100GbE lengths) | [mfa1a00xxxxspec](https://networking-docs.nvidia.com/mfa1a00xxxxspec) |
| MCA7J65-Nxxx (ACC splitter, no_longer_for_sale) | legacy_opn / part_numbers | — -> `MCA7J65-N004`/`-N005`, `980-9I81B-00N004`, `980-9I81C-00N005` | [mca7j65nxxx800pub](https://networking-docs.nvidia.com/mca7j65nxxx800pub) |
| MCA7J75-Nxxx (ACC splitter, no_longer_for_sale) | legacy_opn / part_numbers | — -> `MCA7J75-N004`/`-N005`, `980-9I76G-00N004`, `980-9I76H-00N005` | [mca7j75nxxx800pub](https://networking-docs.nvidia.com/mca7j75nxxx800pub) |
| MCA7J60-Nxxx (ACC splitter, no_longer_for_sale) | legacy_opn / part_numbers | `MMA4Z00-NS-T` / `980-9I510-F4NS00` -> none (correction: these OPNs belong to the MMA4Z00-NS-T transceiver; the index links MCA7J60 to that manual) | [800gmma4z00nst](https://networking-docs.nvidia.com/800gmma4z00nst) |

The MMS4B10-XM and MMS4A20 detail records (per OSFP variant) receive the same legacy OPNs.

## Coverage gaps

- **MCA7J60-Nxxx**: the LinkX index links it to the MMA4Z00-NS-T manual, and `/mca7j60nxxx800pub` returns "Page not found". No MCA7J60 ordering table is reachable, so the record has no OPNs.
- **Part numbers mentioned outside ordering tables, not recorded**: `MCX542A-ACAN` (stacking-height note in the ConnectX-5 OCP 2.0 manuals, not in their ordering tables), `MBF2H516A-EECOT` (BlueField-2 VPI NC-SI pin table only), `MCX623439MN-CDAB` (ConnectX-6 Dx OCP 3.0 specification heading; the ordering table lists `MCX623439MC-CDAB`), `MCX453A-FACT` (likely a typo for `MCX453A-FCAT`), `MEB000386` (thermal pad kit in a ConnectX-6 package), `930-9DPWR-B400-000` (B4240 power harness, shipped in the box), and the family names `MCP7Y40`/`MCP7Y50` (DAC splitters mentioned in the MCP7Y00/MCP7Y10 overviews, with no linked manual).
- **Switch field-replaceable units not recorded**: 69 part numbers (rail kits, fans, PSUs, ELS cleaning kit, extraction tool) on the "Accessory and Replacement Parts" pages of qm87xx, qm97x0hw, sb77x0edr, sn2000hw, sn2201hw, sn3000hw, sn4000hw, sn5000hw, sn6000hw, tq8x00 and xdrswitcheshw. These are not system ordering tables. See the questions below.
- **Not refreshed**: LinkX detail attributes (reach, medium, fabric) were not re-compared field by field. Lifecycle was checked only where the manuals publish a lifecycle column.

## Questions for you

- Should switch FRUs (69 OPNs, see above) go into `replacement_parts`, as they already do for CS7500/CS8500?
- UFM software manuals (ufmxdrenterpriseappsw, ufmxdrdcenterpriseappsw, ufmcyberai, ufmxdrcyberaiappsw, ufmenterpriseappliancesw, ufmsdnappswum, ufmsdnappcli) are still not inventoried. Track them?

---
Generated from `data/nvidia-interconnects.json` (schema v11, snapshot 2026-12-07) in https://github.com/pi4-dev/nvidia-networking — report page: https://pi4-dev.github.io/nvidia-networking/
