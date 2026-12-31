# NVIDIA networking hardware inventory: change report 2026-12-31

**0 products added, 0 removed, 6 Ethernet switch records changed (all backfill, all `end_of_life`).** Nothing is new on the NVIDIA site: the latest update date found on any manual page is 2026-12-23, before the previous snapshot. The changes fill port counts and throughput that the previous reports listed as not collected, although the manuals publish them.

Effect: still 439 products, 248 of them retired. No part number or status changed. Schema stays v11.

Run: 9 index pages, 140 manual links (133 hardware manuals and 7 UFM software manuals, the same number as on 2026-12-30), and the subpages of those manuals. No product part number from an ordering table is missing from the inventory.

## Added

None.

## Removed

None.

## Changed

Every change is a backfill. Port counts are the maximum number of ports at each speed, including splitter breakouts.

| Model | NVIDIA OPN family | Port counts (`not stated -> value`) | Throughput (`not stated -> value`) | Supported speeds (`not stated -> value`) | Source |
|---|---|---|---|---|---|
| SN2010 | `920-9N110-*` | 100G: 4, 50G: 8, 40G: 4, 25G: 34 | 1.7 Tb/s | 10/25/40/50/56/100GbE | [introduction](https://networking-docs.nvidia.com/sn2000hw/latest/introduction), [specifications](https://networking-docs.nvidia.com/sn2000hw/latest/specifications) |
| SN2100 | `920-9N100-*` | 100G: 16, 50G: 32, 40G: 16, 25G: 64 | 3.2 Tb/s | 10/25/40/50/56/100GbE | same |
| SN2410 | `920-9N112-*` | 100G: 8, 40G: 8, 25G: 64 | 4 Tb/s | 10/25/40/50/56/100GbE (SFP28 ports: 10/25GbE) | same |
| SN2700 | `920-9N101-*` | 100G: 32, 40G: 32, 25G: 64 | 6.4 Tb/s | 10/25/40/50/56/100GbE | same |
| SN3700C | `920-9N201-00F7-*`, `-00R7-*` | 100G: 32, 50G: 64, 40G: 32, 25G: 128 | 3.2 Tb/s | 1/10/25/40/50/100GbE | [introduction](https://networking-docs.nvidia.com/sn3000hw/introduction), [specifications](https://networking-docs.nvidia.com/sn3000hw/specifications) |
| SN3700 | `920-9N201-00FA-*`, `-00RA-*` | 200G: 32, 100G: 64, 50G: 128, 40G: 32, 25G: 128 | 6.4 Tb/s; 8.33 Bpps | 1/10/25/40/50/100/200GbE | same |

- **SN2410** also gets its height: `not stated -> 1U`.
- The supported speeds are new entries in the port compatibility data, with the cage types each switch accepts (QSFP28, QSFP56 or SFP28).

## Coverage gaps

- **SN2740** (`end_of_support`): port counts and throughput stay empty, because the SN2000 manual lists the model only in ordering information.
- **SN2700 and SN2410 at 50GbE**: the specifications list 50GbE as a supported speed, but the manual gives no 50GbE port count for them.
- **PDF downloads are broken on NVIDIA's side** (HTTP 404) for six manuals: MMS4A00, MMS4A50, MMS4C1X, MCA7K20, MAM1Q00A-QSA and the Q3xxx XDR switch manual. Their web pages were read, so no inventory data is missing.
- **MMS4X00-NS-T reach is contradictory** (unchanged): we keep 100 m, the [introduction page](https://networking-docs.nvidia.com/800gmms4x00nst) says up to 500 m. Confirm with NVIDIA before planning longer links.
- **MCA7J60-Nxxx** (unchanged): the LinkX index links it to the MMA4Z00-NS-T manual, so the record has no OPNs.
- **Speed not published** (unchanged): the QSFP ports of UFM appliance MUA970D.
- **Optional details not collected**: height or cooling of some switches and appliances.
- **Part numbers mentioned only outside ordering tables, not recorded** (unchanged): see the [2026-12-29 report](https://github.com/pi4-dev/nvidia-networking/blob/main/2026/12/nvidia_interconnects_2026-12-29.md).
- **No published lifecycle** (unchanged): 55 hardware records stay `documented`.

Switch and appliance FRUs and the UFM software manuals are left out by the owner's decision of 2026-12-22.

---
Generated for `data/nvidia-interconnects.json` (schema v11, snapshot 2026-12-31) in https://github.com/pi4-dev/nvidia-networking. Report page: https://pi4-dev.github.io/nvidia-networking/
