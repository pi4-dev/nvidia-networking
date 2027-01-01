# NVIDIA networking hardware inventory: change report 2027-01-01

**0 products added, 0 removed, 117 product records completed or corrected (all backfill).** Nothing new was found on the NVIDIA site: no part number or lifecycle differs from the inventory. The changes come from comparing required fields with the manuals.

What matters most:

- **97 PCIe adapters now show the form factor `PCIe HHHL`** instead of the generic `PCIe card`. 91 of them are retired.
- **SN3420 throughput is 4.8 Tb/s**, not 2.4 Tb/s. The model is in mass production.
- **19 switches and SuperNICs now list every port speed the manuals publish.** Most listed only the highest one.

The inventory still has 439 products, 248 of them retired. Schema stays v11.

Run: 9 index pages, 140 manual links (133 hardware manuals and 7 UFM software manuals) and their subpages. No product part number from an ordering table is missing.

## Added

None.

## Removed

None.

## Changed

### Single corrections (backfill)

| Model | Status | OPN | Field | Change (`old -> new`) | Source |
|---|---|---|---|---|---|
| SN3420 | MP | `920-9N213-*` | throughput | `2.4 Tb/s; 3.57 Bpps -> 4.8 Tb/s; 3.58 Bpps` | [introduction](https://networking-docs.nvidia.com/sn3000hw/introduction) |
| SN3420 | MP | `920-9N213-*` | 50GbE ports | `not stated -> 24` | [data interfaces](https://networking-docs.nvidia.com/sn3000hw/data-interfaces-and-high-power-transceivers-support) |
| MMS4X50-NM | active | `980-9I30L-00N000` | legacy OPN | `not stated -> MMS4X50-NM` | [ordering information](https://networking-docs.nvidia.com/mms4x50nm800g2kmpub/ordering-information) |
| MCX654105A-HCAT, MCX654106A-HCAT | end_of_life | `900-9X6B4-0018-DT2`, `900-9X6B4-0058-DT0` | host interface | `PCIe Gen3.0/4.0 (Socket Direct capable) -> PCIe Gen3.0/4.0 x16 (Socket Direct capable)` | [introduction](https://networking-docs.nvidia.com/connectx6vpihw/introduction) |
| MCX653105A-EFAT, MCX653106A-EFAT | end_of_life | `900-9X603-0016-DT0`, `900-9X603-0056-DT0` | host interface | `PCIe Gen3 (Socket Direct capable) -> PCIe Gen3.0/4.0 x16 (Socket Direct 2x8 in a row)` | [introduction](https://networking-docs.nvidia.com/connectx6vpihw/introduction) |

### Supported port speeds (backfill)

Lower speeds include those reached with splitter cables or adapters.

| Model | Old | New | Source |
|---|---|---|---|
| SN6810-LD | not stated | 800GbE, 400GbE, 200GbE, 100GbE | [source](https://networking-docs.nvidia.com/sn6000hw/introduction) |
| SN6800-LD | not stated | 200GbE, 100GbE | [source](https://networking-docs.nvidia.com/sn6000hw/introduction) |
| SN6600-LD | 800GbE | 800GbE, 400GbE, 200GbE, 100GbE | [source](https://networking-docs.nvidia.com/sn6000hw/introduction) |
| SN6600 | 800GbE | 800GbE, 400GbE, 200GbE, 100GbE, 25GbE, 10GbE, 1GbE | [source](https://networking-docs.nvidia.com/sn6000hw/introduction) |
| SN5610 | 800GbE | 800GbE, 400GbE, 200GbE, 100GbE, 50GbE, 25GbE, 10GbE, 1GbE | [source](https://networking-docs.nvidia.com/sn5000hw/specifications) |
| SN5600 | 800GbE | 800GbE, 400GbE, 200GbE, 100GbE, 50GbE, 25GbE, 10GbE, 1GbE | [source](https://networking-docs.nvidia.com/sn5000hw/specifications) |
| SN5600D | 800GbE | 800GbE, 400GbE, 200GbE, 100GbE, 50GbE, 25GbE, 10GbE, 1GbE | [source](https://networking-docs.nvidia.com/sn5000hw/specifications) |
| SN5400 | 400GbE | 400GbE, 200GbE, 100GbE, 50GbE, 25GbE, 10GbE, 1GbE | [source](https://networking-docs.nvidia.com/sn5000hw/specifications) |
| SN3420 | 100GbE | 100GbE, 50GbE, 40GbE, 25GbE, 10GbE, 1GbE | [source](https://networking-docs.nvidia.com/sn3000hw/data-interfaces-and-high-power-transceivers-support) |
| SN2201 | 100GbE (QSFP28), 10/100/1000BASE-T (RJ45) | 100GbE, 56GbE, 50GbE, 40GbE, 25GbE, 10GbE, 1GbE, 10/100/1000BASE-T (RJ45) | [source](https://networking-docs.nvidia.com/sn2201hw/specifications) |
| Q3200-RA | 800Gb/s XDR | 800Gb/s XDR, 400Gb/s, 200Gb/s, 100Gb/s, 56Gb/s, 40Gb/s | [source](https://networking-docs.nvidia.com/xdrswitcheshw/1.6/specifications) |
| Q3400-RA | 800Gb/s XDR | 800Gb/s XDR, 400Gb/s | [source](https://networking-docs.nvidia.com/xdrswitcheshw/1.6/specifications) |
| Q3401-RD | 800Gb/s XDR | 800Gb/s XDR, 400Gb/s | [source](https://networking-docs.nvidia.com/xdrswitcheshw/1.6/specifications) |
| Q3450-LD | not stated | 800Gb/s XDR, 400Gb/s | [source](https://networking-docs.nvidia.com/xdrswitcheshw/1.6/specifications) |
| QM9700 | 400Gb/s NDR | 400Gb/s NDR, 200Gb/s, 100Gb/s, 56Gb/s, 40Gb/s | [source](https://networking-docs.nvidia.com/qm97x0hw/specifications) |
| QM9701 | 400Gb/s NDR | 400Gb/s NDR, 200Gb/s, 100Gb/s, 56Gb/s, 40Gb/s | [source](https://networking-docs.nvidia.com/qm97x0hw/specifications) |
| QM9790 | 400Gb/s NDR | 400Gb/s NDR, 200Gb/s, 100Gb/s, 56Gb/s, 40Gb/s | [source](https://networking-docs.nvidia.com/qm97x0hw/specifications) |
| ConnectX-9 SuperNIC | not stated | OSFP: 800/400/200/100GbE, XDR/NDR/NDR200/HDR/HDR100; QSFP112: 400/200/100GbE, NDR/HDR/HDR100/EDR/SDR (C9240); 400/200/100GbE (C9220); 200/100GbE (C9210) | [source](https://networking-docs.nvidia.com/connectx9hw/specifications) |
| ConnectX-8 SuperNIC | not stated | OSFP: 400/200/100GbE, XDR/NDR/HDR/HDR100/EDR/SDR; QSFP112: 400/200/100GbE, NDR/HDR/HDR100/EDR/SDR | [source](https://networking-docs.nvidia.com/connectx8hw/specifications) |

### Form factor of 97 adapters (backfill)

`PCIe card -> PCIe HHHL`. Socket Direct cards change from `PCIe card + Socket Direct` to `PCIe HHHL + Socket Direct`. "Stated" means that the manual uses the term. "Derived" means that we concluded it from the published low-profile board size, because those manuals do not use the term.

| Family | Cards | Status | Basis | Models (NVIDIA OPN) | Source |
|---|---|---|---|---|---|
| ConnectX-5 InfiniBand/Ethernet | 4 | 4 legacy | stated: half height, half length | `MCX555A-ECAT` (900-9X5AD-0016-ST0), `MCX556A-ECAT` (900-9X5AD-0056-ST8), `MCX556A-ECUT` (900-9X5AD-0056-ST9), `MCX556A-EDAT` (900-9X5AD-0056-STB) | [manual](https://networking-docs.nvidia.com/connectx5vpihw/introduction) |
| ConnectX-5 Ethernet | 13 | 13 legacy | derived: low profile, 142.24 x 68.90 mm | `MCX512A-ADAT` (900-9X5AZ-0053-ST5), `MCX516A-CDAT` (900-9X5AD-0056-ST7), `MCX516A-BDAT` (900-9X5AD-0054-ST0), `MCX512A-ACAT` (900-9X5AZ-0053-0T3), `MCX512A-ACUT` (900-9X5AZ-0053-ST4), `MCX512F-ACAT` (900-9X5AZ-0053-ST6), `MCX512F-ACHT` (900-9X5AZ-0053-ST0), `MCX515A-GCAT` (900-9X5AD-0015-ST0), `MCX516A-GCAT` (900-9X5AD-0055-ST0), `MCX515A-CCAT` (900-9X5AD-0016-ST1), `MCX515A-CCUT` (900-9X5AD-0016-ST2), `MCX516A-CCHT` (900-9X5AD-0056-ST6), `MCX516A-CCAT` (900-9X5AD-0056-ST1) | [manual](https://networking-docs.nvidia.com/connectx5enhw/introduction) |
| ConnectX-5 Socket Direct | 2 | 2 legacy | derived: low profile, 167.65 x 68.90 mm | `MCX556M-ECAT-S25` (900-9X5AD-0056-DT1), `MCX556M-ECAT-S35A` (900-9X5AD-0056-DT2) | [manual](https://networking-docs.nvidia.com/connectx5vpisdhw/introduction) |
| ConnectX-4 InfiniBand/Ethernet | 6 | 6 legacy | derived: low profile, 142.24 x 68.90 mm | `MCX453A-FCAT` (900-9X426-0014-ST0), `MCX454A-FCAT` (900-9X426-0054-ST0), `MCX455A-FCAT` (900-9X4AC-0014-ST0), `MCX456A-FCAT` (900-9X4AC-0054-ST0), `MCX455A-ECAT` (900-9X4AC-0016-ST0), `MCX456A-ECAT` (900-9X4AC-0056-ST3) | [manual](https://networking-docs.nvidia.com/connectx4vpihw/introduction) |
| ConnectX-4 Ethernet | 10 | 10 legacy | derived: low profile, 142.24 x 68.90 mm | `MCX413A-BCAT` (900-9X426-0014-ST1), `MCX414A-BCAT` (900-9X426-0054-SQ0), `MCX415A-BCAT` (900-9X4AC-0014-ST1), `MCX416A-BCAT` (900-9X4AC-0054-ST1), `MCX413A-GCAT` (900-9X426-0015-ST0), `MCX414A-GCAT` (900-9X426-0055-ST0), `MCX415A-GCAT` (900-9X4AC-0015-ST0), `MCX416A-GCAT` (900-9X4AC-0055-ST0), `MCX415A-CCAT` (900-9X4AC-0016-ST1), `MCX416A-CCAT` (900-9X4AC-0056-ST1) | [manual](https://networking-docs.nvidia.com/connectx4enhw/introduction) |
| ConnectX-4 Lx | 11 | 11 legacy | derived: low profile, 142.24 x 68.90 mm | `MCX4111A-XCAT` (900-9X4B0-0012-0T1), `MCX4121A-XCAT` (900-9X4B0-0052-0T1), `MCX4121A-XCHT` (900-9X4B0-0052-ST0), `MCX4111A-ACAT` (900-9X4B0-0013-0Q0), `MCX4121A-ACAT` (900-9X4B0-0053-0T1), `MCX4111A-ACUT` (900-9X4B0-0013-ST0), `MCX4121A-ACUT` (900-9X4B0-0053-ST0), `MCX4121A-ACHT` (900-9X4B0-0053-ST2), `MCX4121A-ACST` (900-9X4B0-0053-ST3), `MCX4131A-BCAT` (900-9X429-0014-0T0), `MCX4131A-GCAT` (900-9X429-0015-0T0) | [manual](https://networking-docs.nvidia.com/connectx4lxhw/introduction) |
| ConnectX-6 InfiniBand/Ethernet | 13 | 13 end_of_life | stated: half height, half length | `MCX653105A-EFAT` (900-9X603-0016-DT0), `MCX653106A-EFAT` (900-9X603-0056-DT0), `MCX651105A-EDAT` (900-9X628-0016-ST0), `MCX653105A-ECAT` (900-9X6AF-0016-ST1), `MCX653106A-ECAT` (900-9X6AF-0056-MT1), `MCX654106A-HCAT` (900-9X6B4-0058-DT0), `MCX653105A-HDAL` (900-9X6AF-0018-SS0), `MCX653106A-HDAL` (900-9X6AF-0058-SS0), `MCX683105AN-HDAT` (900-9X0BC-001H-ST1), `MCX654106A-ECAT` (900-9X6B4-0056-DT0), `MCX654105A-HCAT` (900-9X6B4-0018-DT2), `MCX653105A-HDAT` (900-9X6AF-0018-MT2), `MCX653106A-HDAT` (900-9X6AF-0058-ST1) | [manual](https://networking-docs.nvidia.com/connectx6vpihw/introduction) |
| ConnectX-6 Ethernet | 1 | 1 end_of_life | stated: half height, half length | `MCX613106A-VDAT` (900-9X6AF-0058-MT1) | [manual](https://networking-docs.nvidia.com/connectx6enhw/introduction) |
| ConnectX-6 Lx | 7 | 3 documented, 4 end_of_life | stated: HHHL | `MCX631102AN-ADAT` (900-9X662-0053-ST1), `MCX631102AC-ADAT` (900-9X662-0083-ST0), `MCX631102AS-ADAT` (900-9X662-0073-ST0), `MCX631102AE-ADAT` (900-9X662-0063-ST0), `MCX631105AE-GDAT` (900-9X601-0025-ST0), `MCX631105AN-GDAT` (900-9X601-0015-SQ0), `MCX631105AC-GDAT` (900-9X601-0045-ST0) | [manual](https://networking-docs.nvidia.com/connectx6lxhw/introduction) |
| ConnectX-6 Dx | 30 | 3 documented, 27 end_of_life | stated: HHHL slots | `MCX623106AC-CDAT` (900-9X6AG-0086-ST0), `MCX623106AN-CDAT` (900-9X6AG-0056-ST1), `MCX623106AS-CDAT` (900-9X6AG-0076-ST0), `MCX621202AS-ADAT`, `MCX621202AC-ADAT`, `MCX623105AN-VDAT`, `MCX623102AS-ADAT`, `MCX621102AN-ADAT`, `MCX621102AC-ADAT`, `MCX623102AC-ADAT`, `MCX623102AN-ADAT`, `MCX621102AE-ADAT`, `MCX623102AC-GDAT`, `MCX623102AN-GDAT`, `MCX623102AE-GDAT`, `MCX623102AS-GDAT`, `MCX623105AN-CDAT`, `MCX623106PC-CDAT`, `MCX623105AC-CDAT`, `MCX623105AE-CDAT`, `MCX623106AE-CDAT`, `MCX623109AC-CDAT`, `MCX623109AN-CDAT`, `MCX623106GN-CDAT`, `MCX623106PE-CDAT`, `MCX623106PN-CDAT`, `MCX623106TN-CDAT`, `MCX623105AE-VDAT`, `MCX623105AS-VDAT`, `MCX623105AC-VDAT` | [manual](https://networking-docs.nvidia.com/connectx6dxhw) |

## Coverage gaps

- **MCX614105A-VCAT, MCX614106A-VCAT, MCX614106A-CCAT** (`end_of_life`): the form factor stays `PCIe card + Socket Direct`. The [manual](https://networking-docs.nvidia.com/connectx6enhw/introduction) says full height, 3/4 length, but gives the board size of a low-profile card.
- **Switch throughput is not comparable between manuals.** Some pages count both directions and others only one. The SN4000 manual gives two values for SN4600 (25.6 and 12.8 Tb/s), SN4600C (12.8 and 6.4) and SN4700/SN4700D (25.6 and 12.8), and the QM97xx manual gives 51.2 and 25.6 Tb/s. These records are unchanged.
- **BlueField cards** still list only the highest port speed in the compatibility data.
- **SN2740** (`end_of_support`): no port counts or throughput, the manual lists it only in ordering information.
- **MMS4X00-NS-T reach is contradictory** (unchanged): we keep 100 m, the [introduction page](https://networking-docs.nvidia.com/800gmms4x00nst) says up to 500 m.
- **MCA7J60-Nxxx** (unchanged): the LinkX index links it to the MMA4Z00-NS-T manual, so the record has no OPNs.
- **Speed not published** (unchanged): the QSFP ports of UFM appliance MUA970D.
- **Part numbers outside ordering tables, not recorded** (unchanged): see the [2026-12-29 report](https://github.com/pi4-dev/nvidia-networking/blob/main/2026/12/nvidia_interconnects_2026-12-29.md).

Switch and appliance FRUs and the UFM software manuals are left out by the owner's decision of 2026-12-22.

---
Generated for `data/nvidia-interconnects.json` (schema v11, snapshot 2027-01-01) in https://github.com/pi4-dev/nvidia-networking. Report page: https://pi4-dev.github.io/nvidia-networking/
