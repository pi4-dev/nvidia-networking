# NVIDIA networking hardware inventory — change report 2026-12-10

This run re-read the nine index pages. They had 139 links: 132 hardware manuals and 7 UFM software manuals, the same set as on 2026-12-09. It read 1,823 manual pages (software manuals included) and parsed 1,099 tables on the 374 pages that carry part numbers. **2 records added (backfill), 0 removed, 2 records changed (correction).** No hardware manual page was updated after the previous run, except safety-warning pages in `xdrswitcheshw` and `sn5000hw` (no part numbers). Both findings come from pages that changed before 2026-12-09 and were missed by earlier runs. Schema stays v11.

## Added

| Record (backfill) | NVIDIA OPN | Details | Source |
|---|---|---|---|
| LinkX copper `980-9IAO6-00X00x` | `980-9IAO6-00X001` (1m), `980-9IAO6-00X002` (2m) | Linear Active Copper (LACC) splitter, 1600Gb/s to 2x800Gb/s, OSFP to 2xOSFP, RHS to RHS (flat-top). Status `active`, Ethernet. | [sn6000hw interconnect table](https://networking-docs.nvidia.com/sn6000hw/nvidia-interconnect-for-spectrum-6-based-ethernet-switches) |
| LinkX copper `980-9IAQ6-00X00x` | `980-9IAQ6-00X001` (1m), `980-9IAQ6-00X002` (2m) | LACC splitter, 1600Gb/s to 4x400Gb/s, OSFP to 4xOSFP, RHS to RHS (flat-top). Status `active`, Ethernet. | same |

Each record has a summary entry (`linkx.active`) and a detail entry (`linkx.copper`). The table is in the Spectrum-6 switch manual (page updated 2026-11-04). It gives no LinkX model number or lifecycle, so the OPN family is the model and the status is `active`. Fabric is set to ETH because only the Ethernet switch manual lists the cables. These are backfills, not new NVIDIA listings.

## Removed

None.

## Changed

| Record | Field | Old -> New | Source |
|---|---|---|---|
| ConnectX-7 OCP 3.0 `MCX75343AMC-NEAC` (1x OSFP NDR/400GbE, TSFF, crypto) | NVIDIA OPN | `MCX75343AMC-NEAC` -> `900-9X7AX-004NMC0` | [connectx7ocp3hw](https://networking-docs.nvidia.com/connectx7ocp3hw) |
| same | sku_lifecycle | `null` -> `900-9X7AX-004NMC0: MP` (Mass Production) | same |
| ConnectX-7 OCP 3.0 `MCX75343AMS-NEAC` (1x OSFP NDR/400GbE, TSFF) | NVIDIA OPN | `MCX75343AMS-NEAC` -> `900-9X7AX-003NMC0` | same |
| same | sku_lifecycle | `null` -> `900-9X7AX-003NMC0: MP` | same |

These are **corrections (backfill)**. The ordering table (page updated 2026-11-20) now gives a separate NVIDIA SKU for both cards. Before, the inventory repeated the legacy OPN as the NVIDIA OPN. The status stays `MP`.

## Coverage gaps

- **MCA7J60-Nxxx**: unchanged. The LinkX index still links it to the MMA4Z00-NS-T manual, so the record has no OPNs.
- **Part numbers outside ordering tables, not recorded** (unchanged unless marked new): `MCX542A-ACAN`, `MBF2H516A-EECOT`, `MCX623439MN-CDAB`, `MCX453A-FACT`, `MEB000386`, `930-9DPWR-B400-000`, `MCP7Y40`/`MCP7Y50`, and BlueField-2 OPNs that appear only in revision histories (`MBF2H515B-VEEOT`, `MBF2H515B-VENOT`, `MBF2H522C-AECOT`, `MBF2H522C-AESOT`, `MBS2M512C-AECOT`, `MBS2M512C-AESOT`, `MBF2M516H-EECOT`). Listed for the first time (they were already on the pages): `MBF3CBL` (bf3dpu power cords), `900-9D3L6-00CN-SA0` (bf3dpu GUID/MAC example), `MCX753436AS-HEAB` (connectx7ocp3hw monitoring example), and `900-9X81E-00NX-ST0`/`900-9X85E-00EX-MC0` (ConnectX-8 firmware-upgrade examples). None of them is in an ordering table.
- **Field-replaceable units not recorded** (unchanged): switch fans, PSUs, rail kits, power cords and blanks (`930-9B*`, `930-9N*`, `930-9S*`), including the Q3450-LD ELS kit `930-9SECK-00MX-00A` and the SN6000 ELS parts `930-9IAW0-00K00` and `930-9SECK-00NA-00A`. Also not recorded: UFM, gateway and MetroX FRUs (`MUA96-*`, `MUA97-SD`, `MUA97D-SD`, `MUA97D-SKIT`, `MUA9602H-SD`, `MGA100-PS`, `MGA100-RKIT`, `MGA400-PS`, `MGA400-RKIT`, `MTQ84-PS`, `MTQ84-RKIT`).
- **Not refreshed**: LinkX detail attributes (reach, medium, fabric) were not re-compared field by field. Lifecycle was compared for every row of the ordering tables that have a lifecycle column. All rows match the inventory.

## Questions for you

- Should switch and appliance FRUs (see above) go into `replacement_parts`, as they already do for CS7500/CS8500?
- The UFM software manuals (ufmxdrenterpriseappsw, ufmxdrdcenterpriseappsw, ufmcyberai, ufmxdrcyberaiappsw, ufmenterpriseappliancesw, ufmsdnappswum, ufmsdnappcli) are still not inventoried. Should they be tracked?

---
Generated from `data/nvidia-interconnects.json` (schema v11, snapshot 2026-12-10) in https://github.com/pi4-dev/nvidia-networking. Report page: https://pi4-dev.github.io/nvidia-networking/
