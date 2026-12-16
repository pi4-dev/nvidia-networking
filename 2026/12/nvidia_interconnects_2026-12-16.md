# NVIDIA networking hardware inventory — change report 2026-12-16

This run re-read the nine index pages. They now have 140 links: 133 hardware manuals and 7 UFM software manuals. The new link is the LinkX manual **MCA7K20** on the Interconnect index. The run read 1,674 manual pages (one tree per manual) and checked 1,039 part numbers from their tables against the inventory. **1 record added, 0 removed, 0 changed.** Apart from the new manual, the only hardware manual pages updated after the previous run are the ConnectX-9 SuperNIC "Supported Interfaces" page, which lists only part numbers already in the inventory, and the sn4000hw pages from 2026-12-14 that the previous run already covered. Some UFM software-manual pages were updated, but those manuals are not inventoried. Schema stays v11.

## Added

| Category | Model | Variant | Status | Legacy OPN | NVIDIA OPN | Details | Source |
|---|---|---|---|---|---|---|---|
| LinkX Copper (ACC splitter) | MCA7K20 | IHS-to-4xRHS | active | MCA7K20 | `980-9IAQ5-00X001` (1 m), `980-9IAQ5-00X01A` (1.5 m), `980-9IAQ5-00X002` (2 m) | 1600Gb/s OSFP to 4x 400Gb/s OSFP active copper splitter, 8x 200G-PAM4, 26AWG. Switch end is OSFP finned (IHS), for Quantum-3 cages. The four ends are OSFP flat-top (RHS), for ConnectX-8/9 OSFP adapters. Reach up to 2 m. Fabric: IB | [mca7k20osfpihsrhs](https://networking-docs.nvidia.com/mca7k20osfpihsrhs) ([ordering](https://networking-docs.nvidia.com/mca7k20osfpihsrhs/ordering-information)) |

This is a new manual: revision 1.0 is dated Dec. 2026 and the page was published on 2026-12-15. The ordering table has no lifecycle column, so the status is `active`, as for the other current LinkX cables.

## Removed

None.

## Changed

None. The ConnectX-9 "Supported Interfaces" page ([connectx9hw](https://networking-docs.nvidia.com/connectx9hw/supported-interfaces), updated 2026-12-15) lists C9180 `900-9X91E-00EB-ST0`, `900-9X91E-00EB-DT0`, `900-9X91E-00QB-ST0`, C9240 `900-9X91Q-00CN-ST0`, `900-9X91Q-00RN-ST0`, C9220 `900-9X91Q-00RV-ST0` and C9210 `900-9X91Q-00RC-ST0`. All of these are already in the inventory. No older copy of the page was available to compare its text.

## Coverage gaps

- **MCA7J60-Nxxx**: unchanged. The LinkX index still links it to the MMA4Z00-NS-T manual, so the record has no OPNs.
- **Part numbers outside ordering tables, not recorded**: the list from the previous report is unchanged. This run's table parse also found `MCX623439MN-CDAB` (connectx6dxocp3hw specifications table, next to the recorded `MCX623439MC-CDAB`) and `MCX753436AS-HEAB` (connectx7ocp3hw monitoring table). Neither appears in its manual's ordering table, and neither page has changed since 2025 or earlier. Chip and flash part numbers (`MT27…`, `MT28…`, `M25PX16-VMN6P`, `MX25L25645GXDI-08G`) and pattern placeholders (`MCA7J70-NXXX`, `MCP1650-XXXXXXX`, `MCP7F00-A0XXXXXX`, `MCP7H00-G0XXXXXXX`, `MCP7Y70-HXXX` and similar) are not products.
- **Field-replaceable units not recorded** (unchanged): switch fan, PSU, rail-kit, power-cord and ELS part numbers (`930-9B*`, `930-9N*`, `930-9S*`, `MTEF-*`), plus UFM, gateway and MetroX FRUs (`MUA96-*`, `MUA97-SD`, `MTQ84-PS`, `MTQ84-RKIT` and others).
- **Single-page manuals without a page tree**: `mca7j65nxxx800pub`, `mca7j75nxxx800pub`, `mma2l20arspec`, `ufmsdn20apphw` and `qm87xx` (working-version view) were read as single pages. Their inventory records are unchanged.
- **Not refreshed**: LinkX detail attributes (reach, medium, fabric) of existing records were not re-compared field by field.

## Questions for you

- Should switch and appliance FRUs (see above) go into `replacement_parts`, as they already do for CS7500/CS8500?
- The UFM software manuals (ufmxdrenterpriseappsw, ufmxdrdcenterpriseappsw, ufmcyberai, ufmxdrcyberaiappsw, ufmenterpriseappliancesw, ufmsdnappswum, ufmsdnappcli) are still not inventoried. Should they be tracked?

---
Generated from `data/nvidia-interconnects.json` (schema v11, snapshot 2026-12-16) in https://github.com/pi4-dev/nvidia-networking. Report page: https://pi4-dev.github.io/nvidia-networking/
