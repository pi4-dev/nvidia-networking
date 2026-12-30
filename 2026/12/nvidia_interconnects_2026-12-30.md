# NVIDIA networking hardware inventory: change report 2026-12-30

**0 products added, 0 removed, 6 LinkX transceiver records changed.** Nothing is new on the NVIDIA site: the latest update date on any hardware manual page is 2026-12-23, before the previous snapshot. The changes correct errors in our own data, found by comparing the reach and fabric of the current LinkX products with their manuals.

Effect: still 439 products, 248 of them retired. No part number or status changed. Schema stays v11.

Run: 9 index pages, 140 manual links (133 hardware manuals and 7 UFM software manuals, the same number as on 2026-12-29), and the subpages of the hardware manuals.

## Added

None.

## Removed

None.

## Changed

| Model | NVIDIA OPN | Field | Change | Type | Source |
|---|---|---|---|---|---|
| MMS4C11 (RHS, flat-top) | `980-9IAU1-00XM00` | Fabric | `ETH -> IB/ETH` | correction | [ordering table](https://networking-docs.nvidia.com/9iau000xmosfptcvr1600/ordering-information) |
| MMS4C11 (IHS, finned) | `980-9IAU1-00XM01` | Fabric | `ETH -> IB/ETH` | correction | same |
| MMS4X00-NS400 | `980-9I31N-00NM00` | Reach | `100 m -> 500 m` | correction | [specifications](https://networking-docs.nvidia.com/mms4x00ns400/specifications) |
| MMS4X00-NM-HGX | `980-9I302-00NM00` | Fabric | `IB/ETH/NVL -> IB/ETH` | correction | [manual](https://networking-docs.nvidia.com/mms4x00nmhgx500) |
| MMA4Z00-NS400-T | `980-9I51S-F4NS00` | Reach | `max 50 m -> OM3 30 m, OM4 50 m` | backfill | [specifications](https://networking-docs.nvidia.com/mma4z00ns400t/specifications) |
| MMA1Z00-NS400-T | `980-9I693-F4NS00` | Reach | `max 50 m -> OM3 30 m, OM4 50 m` | backfill | [specifications](https://networking-docs.nvidia.com/mma1z00ns400t/specifications) |

- **MMS4C11** works in both XDR InfiniBand and Ethernet. The variant label changes with it: `FRO Gen2 (Ethernet) -> FRO Gen2 (XDR + Ethernet)`. MMS4C10 remains XDR only.
- **MMS4X00-NS400**: NVIDIA's own fiber cables reach 100 m. For 100 to 500 m, the manual requires a crossover fiber segment in the link.
- **MMS4X00-NM-HGX** is made for Rubin NVL8 systems, but its manual does not mention NVLink. It lists InfiniBand and Ethernet.

## Coverage gaps

- **MMS4X00-NS-T reach is contradictory** (`980-9I30H-F4NM00`): the title and the ordering table say 100 m, but the [introduction page](https://networking-docs.nvidia.com/800gmms4x00nst) says up to 500 m. We keep 100 m. Confirm with NVIDIA before planning longer links.
- **LinkX comparison is partial**: reach and fabric were compared for 51 of the 55 detailed records. Not compared: `980-9IAH3-00XM00`, `980-9IAT3-00XM00`, `980-9IAO6-00X00x` and `980-9IAQ6-00X00x`, which are documented only in switch manuals. Retired LinkX products have no reach or fabric fields.
- **MCA7J60-Nxxx**: unchanged. The LinkX index still links it to the MMA4Z00-NS-T manual, so the record has no OPNs.
- **Speed not published**: the QSFP ports of UFM appliance MUA970D.
- **Optional details not collected**: port counts and throughput of seven older Ethernet switches (SN2010, SN2100, SN2410, SN2700, SN2740, SN3700, SN3700C), and height or cooling of some switches and appliances.
- **Part numbers mentioned only outside ordering tables, not recorded** (unchanged): see the [2026-12-29 report](https://github.com/pi4-dev/nvidia-networking/blob/main/2026/12/nvidia_interconnects_2026-12-29.md).
- **No published lifecycle** (unchanged): 55 hardware records stay `documented`.

Switch and appliance FRUs and the UFM software manuals are left out by the owner's decision of 2026-12-22.

---
Generated for `data/nvidia-interconnects.json` (schema v11, snapshot 2026-12-30) in https://github.com/pi4-dev/nvidia-networking. Report page: https://pi4-dev.github.io/nvidia-networking/
