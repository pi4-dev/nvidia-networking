# NVIDIA networking hardware inventory: change report 2027-01-02

**0 products added, 0 removed, 77 product records corrected or completed (all backfill).** Nothing is new in the NVIDIA hardware manuals. Since the last run only the UFM-SDN software manual was updated (2026-12-31), and software manuals are not inventoried.

What matters most:

- **44 part numbers of retired LinkX cables were filed under the wrong product.** They are now in the retired products that order them. 27 of them were listed under two products that are still sold, MFS1S00-HxxxV and MCP1600-E0xxEyy.
- **59 BlueField cards now list every port speed the manuals publish.** Most listed only the highest one.

The inventory still has 439 products, 248 of them retired. No status changed. Schema stays v11.

Run: 9 index pages, 140 manual links (133 hardware manuals and 7 UFM software manuals) and their subpages. No product part number from an ordering table is missing. New in this run: each LinkX record was also compared with the ordering table of its own manual, which is how the misfiled numbers were found.

## Added

None.

## Removed

None.

## Changed

### Legacy OPNs moved to the right product (backfill)

All products in the first column are `no_longer_for_sale`. Their `legacy_opn` was empty before (`not stated -> ` the numbers below), and the same numbers were removed from the product in the last column.

| Product | Legacy OPN | Source | Removed from |
|---|---|---|---|
| MFS1S00-HxxxE | `MFS1S00-H003E`, `MFS1S00-H005E`, `MFS1S00-H010E`, `MFS1S00-H015E`, `MFS1S00-H020E`, `MFS1S00-H030E`, `MFS1S00-H050E`, `MFS1S00-H100E`, `MFS1S00-H130E`, `MFS1S00-H150E` | [mfs1s00hxxxe](https://networking-docs.nvidia.com/mfs1s00hxxxe/ordering-information) | MFS1S00-HxxxV (active) |
| MFS1S00-VxxxE | `MFS1S00-V003E`, `MFS1S00-V005E`, `MFS1S00-V010E`, `MFS1S00-V015E`, `MFS1S00-V020E`, `MFS1S00-V030E`, `MFS1S00-V050E`, `MFS1S00-V100E` | [mfs1s00vxxxe](https://networking-docs.nvidia.com/mfs1s00vxxxe/ordering-information) | MFS1S00-HxxxV (active) |
| MCP1600-C0xxEyyz | `MCP1600-C02AE30L`, `MCP1600-C003E30L`, `MCP1600-C005E26L`, `MCP1600-C00AE30N`, `MCP1600-C001E30N`, `MCP1600-C01AE30N`, `MCP1600-C002E30N`, `MCP1600-C02AE26N`, `MCP1600-C003E26N` | [mcp1600c0xxeyyzspec](https://networking-docs.nvidia.com/mcp1600c0xxeyyzspec/ordering-information) | MCP1600-E0xxEyy (active) |
| MFS1S50-H0xxE | `MFS1S50-H003E`, `MFS1S50-H005E`, `MFS1S50-H010E`, `MFS1S50-H015E`, `MFS1S50-H020E`, `MFS1S50-H030E` | [mfs1s50h0xxe](https://networking-docs.nvidia.com/mfs1s50h0xxe/ordering-information) | MFS1S50-H0xxV (retired) |
| MCP1650-V0xxEyy | `MCP1650-V00AE30`, `MCP1650-V001E30`, `MCP1650-V01AE30`, `MCP1650-V002E26`, `MCP1650-V02AE26`, `MCP1650-V003E26` | [mcp1650v0xxeyy](https://networking-docs.nvidia.com/mcp1650v0xxeyy/ordering-information) | MCP1650-H0xxEyy (retired) |
| MCP7H50-V0xxRyy | `MCP7H50-V001R30`, `MCP7H50-V01AR30`, `MCP7H50-V002R26`, `MCP7H50-V02AR26`, `MCP7H50-V003R26` | [mcp7h50v0xxryy200](https://networking-docs.nvidia.com/mcp7h50v0xxryy200/ordering-information) | MCP7H50-H0xxRyy (retired) |

### Other legacy OPN changes (backfill)

| Product | Status | Change (`old -> new`) | Source |
|---|---|---|---|
| MMA1T00-HS | no_longer_for_sale | `not stated -> MMA1T00-HS` | [mma1t00hsspec](https://networking-docs.nvidia.com/mma1t00hsspec/ordering-information) |
| MMA1T00-VS | no_longer_for_sale | `not stated -> MMA1T00-VS` | [mma1t00vsspec](https://networking-docs.nvidia.com/mma1t00vsspec/ordering-information) |
| MMA1L10-CR | no_longer_for_sale | `not stated -> MMA1L10-CR` | [mma1l10crspec](https://networking-docs.nvidia.com/mma1l10crspec/ordering-information) |
| MMA1L30-CM | no_longer_for_sale | `not stated -> MMA1L30-CM` | [mma1l30cm100](https://networking-docs.nvidia.com/mma1l30cm100/ordering-information) |
| MAM1Q00A-QSA | active | `not stated -> MAM1Q00A-QSA` | [mam1q00aqsadnmx](https://networking-docs.nvidia.com/mam1q00aqsadnmx/ordering-information) |
| MAM1Q00A-QSA28 | active | `not stated -> MAM1Q00A-QSA28` | [mam1q00aqsa28dnmx](https://networking-docs.nvidia.com/mam1q00aqsa28dnmx/ordering-information) |
| MCP7Y70-Hxxx | no_longer_for_sale | `MCP7Y70-H004 / MCP7Y70-H005 / MCP7Y70-H001 / MCP7Y70-H002 / MCP7Y70-H01A -> MCP7Y70-H001 / MCP7Y70-H002 / MCP7Y70-H01A` | [mcp7y70hw](https://networking-docs.nvidia.com/mcp7y70hw/ordering-information) |

`MCP7Y70-H004` and `MCP7Y70-H005` were removed because the MCP7Y70 manual does not list them. They appear only in a cable table of the [MCA7J70 manual](https://networking-docs.nvidia.com/mca7j70nxxx800pub/specifications), with the 4 m and 5 m lengths of `MCA7J70-N004` and `MCA7J70-N005`, so we read them as a typing error by NVIDIA.

### BlueField port speeds (backfill)

Supported speeds per port, 31 current and 28 retired cards. "Not stated" means the card had no entry in the port compatibility data.

| Cards | Status | Old | New | Source |
|---|---|---|---|---|
| B3240, B3140H | MP | 400G, NDR | 400/200/100/50/25/10GbE, NDR/NDR200/HDR/HDR100/EDR/FDR/SDR | [bf3dpu](https://networking-docs.nvidia.com/bf3dpu/specifications) |
| B3240 (dual-slot), B3240 (liquid-cooled), B3140L | end_of_life | 400G, NDR | 400/200/100/50/25/10GbE, NDR/NDR200/HDR/HDR100/EDR/FDR/SDR | [bf3dpu](https://networking-docs.nvidia.com/bf3dpu/specifications) |
| B3220, B3220L | MP | 200G, NDR200 | 200/100/50/25/10GbE, NDR200/HDR/HDR100/EDR/FDR/SDR | [bf3dpu](https://networking-docs.nvidia.com/bf3dpu/specifications) |
| B3210, B3210E, B3210L | end_of_life | 100G, HDR100 | 100/50/25/10GbE, HDR100/EDR/FDR/SDR | [bf3dpu](https://networking-docs.nvidia.com/bf3dpu/specifications) |
| BlueField-4 DPU | MP | 400GbE, 400Gb/s NDR | 400/200/100GbE, NDR/NDR200/HDR/HDR100/EDR | [bf4dpu](https://networking-docs.nvidia.com/bf4dpu/specifications) |
| BlueField-3 DPU Controller (B3220SH E-Series) | MP | not stated | 200/100/50/25/10GbE, NDR200/HDR/HDR100/EDR/FDR/SDR | [bf3controllerhw](https://networking-docs.nvidia.com/bf3controllerhw/specifications) |
| MBF2H332A-AECOT, MBF2H332A-AEEOT, MBF2H332A-AENOT, MBF2H512C-AECOT, MBF2H512C-AESOT, MBF2H512C-AEUOT, MBF2H532C-AECOT, MBF2H532C-AESOT | MP | not stated | 25/10/1GbE | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw/specifications) |
| MBF2H516C-CECOT, MBF2H516C-CESOT, MBF2H516C-CEUOT, MBF2M516C-CECOT, MBF2M516C-CESOT, MBF2H536C-CECOT, MBF2H536C-CESOT, MBF2H536C-CEUOT | MP | not stated | 100/50/40/25/10/1GbE | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw/specifications) |
| MBF2M355A-VECOT, MBF2M355A-VESOT | end_of_life | not stated | 200/100/50/25/10/1GbE | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw/specifications) |
| MBF2H516A-CEEOT, MBF2H516A-CENOT, MBF2M516A-CECOT, MBF2M516A-CEEOT, MBF2M516A-CENOT | end_of_life | not stated | 100/50/40/25/10/1GbE | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw/specifications) |
| MBF2M345A-HECOT, MBF2M345A-HESOT | MP | not stated | 200/100/50/25/10/1GbE, HDR/HDR100/EDR/FDR/QDR/DDR/SDR | [bluefield2vpihw](https://networking-docs.nvidia.com/bluefield2vpihw/specifications) |
| MBF2H516A-EEEOT, MBF2H516A-EENOT, MBF2M516A-EECOT, MBF2M516A-EEEOT, MBF2M516A-EENOT | end_of_life | not stated | 100/50/25/10/1GbE, HDR100/EDR/FDR/QDR/DDR/SDR | [bluefield2vpihw](https://networking-docs.nvidia.com/bluefield2vpihw/specifications) |
| MBF2H516C-EECOT, MBF2H516C-EESOT, MBF2M516C-EECOT, MBF2M516C-EESOT | end_of_life | not stated | 100/50/40/25/10/1GbE, HDR100/EDR/FDR/QDR/DDR/SDR | [bluefield2vpihw](https://networking-docs.nvidia.com/bluefield2vpihw/specifications) |
| MBF2H516B-EENOT, MBF2H516B-EEEOT | end_of_life | not stated | 100/50/40/25/10/1GbE, HDR100/EDR/FDR/QDR/DDR/SDR | [bluefield2vpicontrollerhw](https://networking-docs.nvidia.com/bluefield2vpicontrollerhw/specifications) |
| MBF2H515B-HENOT, MBF2H515B-HEEOT | end_of_life | not stated | 200/100/50/40/25/10/1GbE, HDR/HDR100/EDR/FDR/QDR/DDR/SDR | [bluefield2vpicontrollerhw](https://networking-docs.nvidia.com/bluefield2vpicontrollerhw/specifications) |
| MBF2H516B-CEEOT, MBF2H516B-CENOT | end_of_life | not stated | 100/50/40/25/10/1GbE | [bf2endpucontroller](https://networking-docs.nvidia.com/bf2endpucontroller/specifications) |
| MBF1M606A-CSNAT, MBF1M606A-ESNAT, MBF1M616A-CSNAT, MBF1M626A-CSNAT, MBF1M636A-CSNAT, MBF1M646A-CSNAT, MBF1M656A-CSNAT | documented | not stated | 100/50/40/25/10/1GbE | [bluefield1600hw](https://networking-docs.nvidia.com/bluefield1600hw/specifications) |

**MBF2H516B-EENOT and MBF2H516B-EEEOT** are recorded up to HDR100. One row of their specifications also lists HDR, but the [introduction](https://networking-docs.nvidia.com/bluefield2vpicontrollerhw/introduction) and the ordering table stop at HDR100.

## Coverage gaps

- **Retired LinkX products have no technical fields**: reach, medium, connector, number of interfaces and fabric are missing for all 32 `no_longer_for_sale` records. Their manuals publish most of these values.
- **ConnectX adapters**: most of the 206 records list only the highest port speed.
- **MMA2L20-AR** (`no_longer_for_sale`): the [manual](https://networking-docs.nvidia.com/mma2l20arspec) is only a title page, so no part number is recorded.
- **MCA7J60-Nxxx** (unchanged): the LinkX index links it to the MMA4Z00-NS-T manual, so the record has no OPNs.
- **MCX614105A-VCAT, MCX614106A-VCAT, MCX614106A-CCAT** (unchanged): the manual contradicts itself on the form factor.
- **Switch throughput** (unchanged): some manuals count both directions, others only one.
- **SN2740** (unchanged): no port counts or throughput published.
- **MMS4X00-NS-T reach** (unchanged): we keep 100 m, the [introduction page](https://networking-docs.nvidia.com/800gmms4x00nst) says up to 500 m.
- **UFM appliance MUA970D** (unchanged): the speed of its QSFP ports is not published.
- **Part numbers outside ordering tables, not recorded** (unchanged): see the [2026-12-29 report](https://github.com/pi4-dev/nvidia-networking/blob/main/2026/12/nvidia_interconnects_2026-12-29.md).

Switch and appliance FRUs and the UFM software manuals are left out by the owner's decision of 2026-12-22.

---
Generated for `data/nvidia-interconnects.json` (schema v11, snapshot 2027-01-02) in https://github.com/pi4-dev/nvidia-networking. Report page: https://pi4-dev.github.io/nvidia-networking/
