# NVIDIA networking hardware inventory — change report 2026-12-09

This run re-read the nine index pages (139 links: 132 hardware manuals and 7 UFM software manuals, the same set as on 2026-12-08) and 734 manual pages. It also followed the versioned page trees (for example `xdrswitcheshw/1.6`, `sn2000hw/latest`) that the unversioned page-tree URL no longer serves. **0 records added, 0 removed, 3 records changed.** The changes come from the Q3xxx XDR switch manual, whose landing page was updated on 2026-12-08 after the previous run, and from the UFM XDR-DC appliance hardware-overview page (also updated on 2026-12-08). Schema stays v11.

## Added

None. Every ordering-table OPN on the crawled pages is in the inventory. The only exceptions are the field-replaceable units listed under Coverage gaps.

## Removed

None.

## Changed

| Record | Field | Old -> New | Source |
|---|---|---|---|
| Q3450-LD (InfiniBand switch, `920-9B36M-00MX-8ES`) | status | `pre_release` -> `engineering_sample` | [xdrswitcheshw](https://networking-docs.nvidia.com/xdrswitcheshw) |
| Q3450-LD (InfiniBand switch) | sku_lifecycle `920-9B36M-00MX-8ES` | `pre_release` (P-Rel) -> `engineering_sample` (Engineering Sample) | same |
| Q3450-LD (Silicon Photonics) | status, sku_lifecycle `920-9B36M-00MX-8ES` | `pre_release` -> `engineering_sample` | same |
| Q3300-LD (InfiniBand switch, `920-9B36F-00NX-GS0`) | description | "NVIDIA Quantum-3 based XDR InfiniBand Switch, Q3300-LD, 3U, 144 XDR Ports over 72 OSFP Cages, 48VDC, Standard Depth, Managed, 100% Liquid-cooled, Rail Kit" -> "NVIDIA Quantum-3 based XDR InfiniBand Managed Switch, 3U, 144 XDR Ports over 72 OSFP Cages, 48VDC Busbar Power, Standard Depth, 100% Liquid-cooled, MGX1.2 Compatible, Rail Kit" | same |
| MUA970D UFM XDR-DC appliance (`920-9B020-10RI-0D0`, legacy `MUA9702H-2SFS-DC`) | network_interface | "ConnectX-8 400Gb/s InfiniBand" -> "2x ConnectX-8 XDR single-port OSFP (400Gb/s, FNM connectivity) + 1x ConnectX-8 dual-port QSFP card (SN5600 in-band) + 2x 10GBASE-T" | [ufmenterprisexdrdchw/hardware-overview](https://networking-docs.nvidia.com/ufmenterprisexdrdchw/hardware-overview) |
| MUA970D | module_interfaces | 1 entry: OSFP, count `null` -> 3 entries: OSFP x2 (ConnectX-8 SuperNIC, FNM), QSFP x2 (one dual-port ConnectX-8 card, speed not stated), RJ45 10GBASE-T x2 | same |

The Q3450-LD keeps its port data (144x 800Gb/s XDR over MPO connectors, 115.2 Tb/s, 4U, liquid-cooled CPO). The other Q3xxx lifecycles are unchanged: Q3200-RA, Q3400-RA and Q3401-RD are P-Rel, and Q3300-LD is Engineering Sample. The manual's revision history is still at 1.6 (November 2026, "Added the Q3300-LD systems").

The MUA970D change is a **correction (backfill)**. The previous record had a single OSFP entry without a count. The page revision history (1.1, Dec. 2025) does not list a new hardware revision.

## Coverage gaps

- **MCA7J60-Nxxx**: unchanged. The LinkX index still links it to the MMA4Z00-NS-T manual, so the record has no OPNs.
- **Part numbers outside ordering tables, not recorded** (unchanged): `MCX542A-ACAN`, `MBF2H516A-EECOT`, `MCX623439MN-CDAB`, `MCX453A-FACT`, `MEB000386`, `930-9DPWR-B400-000`, `MCP7Y40`/`MCP7Y50`, and BlueField-2 OPNs that appear only in revision histories (`MBF2H515B-VEEOT`, `MBF2H515B-VENOT`, `MBF2H522C-AECOT`, `MBF2H522C-AESOT`, `MBS2M512C-AECOT`, `MBS2M512C-AESOT`, `MBF2M516H-EECOT`).
- **Field-replaceable units not recorded** (unchanged): switch fans, PSUs, rail kits, power cords and blanks (`930-9B*`, `930-9N*`, `930-9S*`), including the Q3450-LD ELS kit `930-9SECK-00MX-00A` and the SN6000 ELS parts `930-9IAW0-00K00` and `930-9SECK-00NA-00A`. Also not recorded: the UFM and gateway appliance FRUs on "Field Replaceable Units" pages: `MUA97D-SD`, `MUA97D-SKIT` (ufmenterprisexdrdchw), `MUA9602H-SD` (ufmenterprisehdrhwum, ufmenterprisendrhwum), `MGA100-PS`, `MGA100-RKIT` (skywayhw, ufm40cyberaiapphw), `MGA400-PS`, `MGA400-RKIT` (skyway3hw) and `TQ8400-SD` (metrox3xc).
- **Not refreshed**: LinkX detail attributes (reach, medium, fabric) were not re-compared field by field. Lifecycle was compared for the 145 OPNs in tables with a lifecycle column. Only the Q3450-LD OPN differed.

## Questions for you

- Should switch and appliance FRUs (see above) go into `replacement_parts`, as they already do for CS7500/CS8500?
- The UFM software manuals (ufmxdrenterpriseappsw, ufmxdrdcenterpriseappsw, ufmcyberai, ufmxdrcyberaiappsw, ufmenterpriseappliancesw, ufmsdnappswum, ufmsdnappcli) are still not inventoried. Should they be tracked?

---
Generated from `data/nvidia-interconnects.json` (schema v11, snapshot 2026-12-09) in https://github.com/pi4-dev/nvidia-networking. Report page: https://pi4-dev.github.io/nvidia-networking/
