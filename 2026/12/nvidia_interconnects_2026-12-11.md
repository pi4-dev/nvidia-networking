# NVIDIA networking hardware inventory — change report 2026-12-11

This run re-read the nine index pages. They had 139 links, the same set as on 2026-12-10: 132 hardware manuals and 7 UFM software manuals. It read 1,862 manual pages (software manuals and versioned trees included). Every part number in their tables was checked against the inventory, and so was every row of the 331 ordering-table rows that have a lifecycle column. **0 records added, 0 removed, 4 records changed (correction).** One hardware manual changed after the previous run: the Spectrum-6 SN6000 manual (`sn6000hw`; introduction, ordering information, installation and liquid-cooling pages updated 2026-12-10). The `sn4000hw` installation page was also updated, but it has no part numbers. Schema stays v11.

## Added

None. The four SN6000 ordering tables still list the same NVIDIA SKUs (`920-9N62F-00LI-GC1`, `920-9N63F-00RI-3C0`, `920-9N64K-00LI-GC0`, `920-9N67K-00LA-GC0`).

## Removed

None.

## Changed

| Record | Field | Old -> New | Source |
|---|---|---|---|
| Ethernet switch SN6600-LD (`920-9N62F-00LI-GC1`) | connectors | `64x OSFP 2x800 Gb/s` -> `64x OSFP (flat-top, RHS) 2x800 Gb/s + 1x QSFP112` | [sn6000hw introduction](https://networking-docs.nvidia.com/sn6000hw/introduction) |
| same | module_interfaces | `64x OSFP` -> `64x OSFP-flattop (data)` + `1x QSFP112 (100GbE)` | same |
| same | accepted pluggables | `OSFP` -> `OSFP-flattop`, `QSFP112` | same |
| Ethernet switch SN6600 (`920-9N63F-00RI-3C0`) | connectors | `64x OSFP 2x800 Gb/s` -> `64x OSFP (finned, IHS) 2x800 Gb/s + 1x QSFP112 + 2x SFP28` | same |
| same | module_interfaces | `64x OSFP` -> `64x OSFP-finned (data)` + `1x QSFP112 (100GbE)` + `2x SFP28 (25/10/1GbE)` | same |
| same | port_counts | `25G` none -> `2` | same |
| same | accepted pluggables | `OSFP` -> `OSFP-finned`, `QSFP112`, `SFP28` | same |
| Ethernet switch SN6810-LD (`920-9N64K-00LI-GC0`, CPO) | connectors | `128x MMC-16 (co-packaged optics)` -> `... + 1x QSFP112` | same |
| same | accepted pluggables | none -> `QSFP112` | same |
| Ethernet switch SN6800-LD (`920-9N67K-00LA-GC0`, 4x Spectrum-6 CPO) | connectors | `512x MMC-16 (co-packaged optics)` -> `... + 4x QSFP112` | same |
| same | accepted pluggables | none -> `QSFP112` | same |

The descriptions of all four records now name the extra ports. These are **corrections (backfill)**. The manual's interface table lists the QSFP112 and SFP28 ports, and its introduction says which OSFP cage type each model has: RHS for flat-top modules on SN6600-LD, IHS for finned modules on SN6600. The pages were updated on 2026-12-10, after the previous run. No older copy was available, so this run cannot tell whether the ports are new on the pages. Status stays `documented`, because the ordering tables have no lifecycle column.

## Coverage gaps

- **MCA7J60-Nxxx**: unchanged. The LinkX index still links it to the MMA4Z00-NS-T manual, so the record has no OPNs.
- **Part numbers outside ordering tables, not recorded** (unchanged): `MCX542A-ACAN`, `MBF2H516A-EECOT`, `MCX623439MN-CDAB`, `MCX453A-FACT`, `MEB000386`, `930-9DPWR-B400-000`, `MCP7Y40`/`MCP7Y50`, `MBF3CBL`, `900-9D3L6-00CN-SA0`, `MCX753436AS-HEAB`, `900-9X81E-00NX-ST0`/`900-9X85E-00EX-MC0`. Also not recorded: BlueField-2 OPNs that appear only in revision histories (`MBF2H515B-VEEOT`, `MBF2H515B-VENOT`, `MBF2H522C-AECOT`, `MBF2H522C-AESOT`, `MBS2M512C-AECOT`, `MBS2M512C-AESOT`, `MBF2M516H-EECOT`).
- **Field-replaceable units not recorded** (unchanged): 68 switch fan, PSU, rail-kit, power-cord and ELS part numbers (`930-9B*`, `930-9N*`, `930-9S*`). Examples are the SN6000 parts `930-9SFAN-00RM-00I`, `930-9SPSU-00RM-00I`, `930-9SPWC-00A-00I`, `930-9SKIT-00L0-00F`/`-00G`, `930-9SRKT-00F0-00C`, `930-9IAW0-00K00` and `930-9SECK-00NA-00A`, and the Q3450-LD ELS kit `930-9SECK-00MX-00A`. Also not recorded: UFM, gateway and MetroX FRUs (`MUA96-*`, `MUA97-SD`, `MUA97D-SD`, `MUA97D-SKIT`, `MUA9602H-SD`, `MGA100-PS`, `MGA100-RKIT`, `MGA400-PS`, `MGA400-RKIT`, `MTQ84-PS`, `MTQ84-RKIT`).
- **Not refreshed**: LinkX detail attributes (reach, medium, fabric) were not re-compared field by field. All 331 rows of the ordering tables that have a lifecycle column match the inventory. The only exception is the known truncated BlueField-2 OPN `900-9D219-0056-ST` on the `bluefield2vpihw` page.

## Questions for you

- Should switch and appliance FRUs (see above) go into `replacement_parts`, as they already do for CS7500/CS8500?
- The UFM software manuals (ufmxdrenterpriseappsw, ufmxdrdcenterpriseappsw, ufmcyberai, ufmxdrcyberaiappsw, ufmenterpriseappliancesw, ufmsdnappswum, ufmsdnappcli) are still not inventoried. Should they be tracked?

---
Generated from `data/nvidia-interconnects.json` (schema v11, snapshot 2026-12-11) in https://github.com/pi4-dev/nvidia-networking. Report page: https://pi4-dev.github.io/nvidia-networking/
