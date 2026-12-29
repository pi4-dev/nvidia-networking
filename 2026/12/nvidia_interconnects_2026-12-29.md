# NVIDIA networking hardware inventory: change report 2026-12-29

**0 products added, 0 removed, 20 records changed.** Nothing is new on the NVIDIA site: the latest update date on any hardware manual page is 2026-12-23, before the previous snapshot. The changes fill required fields that were empty in our data although the manuals publish the values (backfill), and correct the speed of Skyway-3.

Effect: still 439 products, 248 of them retired. No part number or status changed. Schema stays v11.

Run: 9 index pages, 140 manual links (133 hardware manuals and 7 UFM software manuals, the same number as on 2026-12-28), and all their subpages.

## Added

None.

## Removed

None.

## Changed

### Skyway-3 (`MGA400-XS2`, `920-9B02D-00RG-CF0`, active): correction

Our data called it an XDR gateway. NVIDIA describes it as NDR/400GbE.

| Field | Change |
|---|---|
| Speed | `XDR/Ethernet gateway -> NDR 400Gb/s / 400GbE` |
| 8x QSFP112 InfiniBand | `no speed -> up to NDR 400Gb/s` |
| 8x QSFP112 Ethernet | `no speed -> up to 400GbE` |
| Height | `not stated -> 2U` |

Sources: [ordering table](https://networking-docs.nvidia.com/skyway3hw), [technical specifications](https://networking-docs.nvidia.com/skyway3hw/technical-specifications). The manual contradicts itself: the highlights table on its [introduction page](https://networking-docs.nvidia.com/skyway3hw/introduction) lists only up to HDR and 200GbE. **Confirm the speeds with NVIDIA before designing around them.**

### Cage data of other systems (backfill)

| Product | Part numbers | Change | Source |
|---|---|---|---|
| MetroX-3 XC (end_of_life) | `920-9B020-00FA-0DZ`, `920-9B020-00FA-6DZ` | OSFP cages: `no count or speed -> 2x, up to 200Gb/s (NDR200)`; height: `not stated -> 1U` | [ports](https://networking-docs.nvidia.com/metrox3xc/system-monitoring), [specifications](https://networking-docs.nvidia.com/metrox3xc/technical-specifications) |
| SN2201 (MP) | `920-9N110-00F1-0C0`, `920-9N110-00R1-0C0`, `920-9N110-00R1-NC0` | 48x RJ45: `no speed -> 10/100/1000BASE-T` | [specifications](https://networking-docs.nvidia.com/sn2201hw/specifications) |

### Form factor `not stated -> value` (backfill, 15 records)

| Model | Part number | Status | New value | Source |
|---|---|---|---|---|
| BlueField-3 DPU B3210 | `900-9D3B6-00CC-AA0`, `900-9D3B6-00SC-AA0` | end_of_life | PCIe FHHL | [bf3dpu](https://networking-docs.nvidia.com/bf3dpu/specifications) |
| MBF2H516A-CEEOT | `900-9D219-0006-ST0` | end_of_life | PCIe FHHL | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw/specifications) |
| MBF2H516A-CENOT | `900-9D219-0056-ST2` | end_of_life | PCIe FHHL | same |
| MBF2M516A-CECOT | `900-9D219-0086-ST1` | end_of_life | PCIe FHHL | same |
| MBF2M516A-CEEOT | `900-9D219-0066-ST2` | end_of_life | PCIe FHHL | same |
| MBF2M516A-CENOT | `900-9D219-0056-SN1` | end_of_life | PCIe FHHL | same |
| MBF2M355A-VECOT | `900-9D250-0048-ST0` | end_of_life | PCIe HHHL | same |
| MBF2M355A-VESOT | `900-9D250-0038-ST3` | end_of_life | PCIe HHHL | same |
| MBF1M606A-CSNAT, MBF1M606A-ESNAT, MBF1M616A-CSNAT, MBF1M626A-CSNAT, MBF1M636A-CSNAT, MBF1M646A-CSNAT, MBF1M656A-CSNAT | same as the model | documented | PCIe FH3/4L | [bluefield1600hw](https://networking-docs.nvidia.com/bluefield1600hw/introduction) |

### Protocols `not stated -> ETH` (backfill, 5 records)

MBF1M606A-CSNAT, MBF1M616A-CSNAT, MBF1M626A-CSNAT, MBF1M636A-CSNAT, MBF1M656A-CSNAT. Source: [BF1600 specifications](https://networking-docs.nvidia.com/bluefield1600hw/specifications), which list Ethernet only.

### Label cleanup (2 records)

MBF2H516B-CEEOT `FHHL * -> PCIe FHHL` and MBF2H516B-CENOT `FHHL -> PCIe FHHL`, to match the other cards.

## Coverage gaps

- **MCA7J60-Nxxx**: unchanged. The LinkX index still links it to the MMA4Z00-NS-T manual, so the record has no OPNs.
- **Speed not published**: the QSFP ports of UFM appliance MUA970D.
- **Optional details not collected**: port counts and throughput of seven older Ethernet switches (SN2010, SN2100, SN2410, SN2700, SN2740, SN3700, SN3700C), and height or cooling of some switches and appliances.
- **Part numbers mentioned only outside ordering tables, not recorded**: two ConnectX-8 numbers noticed in this run, in firmware tool sample output (`900-9X81E-00NX-ST0`, `900-9X85E-00EX-MC0`). Unchanged: `900-9D3L6-00CN-SA0`, `MCX542A-ACAN`, `MCX623439MN-CDAB`, `MCX753436AS-HEAB`, `MBF2H516A-EECOT`, `MEB000386`, `930-9DPWR-B400-000`, and BlueField-2 OPNs that appear only in revision histories (`MBF2H515B-VEEOT`, `MBF2H515B-VENOT`, `MBF2H522C-AECOT`, `MBF2H522C-AESOT`, `MBS2M512C-AECOT`, `MBS2M512C-AESOT`, `MBF2M516H-EECOT`).
- **No published lifecycle** (unchanged): 55 hardware records stay `documented`.
- **Not refreshed**: LinkX detail attributes (reach, medium, fabric) were not re-compared field by field.

Switch and appliance FRUs and the UFM software manuals are left out by the owner's decision of 2026-12-22.

---
Generated for `data/nvidia-interconnects.json` (schema v11, snapshot 2026-12-29) in https://github.com/pi4-dev/nvidia-networking. Report page: https://pi4-dev.github.io/nvidia-networking/
