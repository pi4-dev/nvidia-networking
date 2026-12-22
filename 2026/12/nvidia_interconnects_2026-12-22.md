# NVIDIA networking hardware inventory: change report 2026-12-22

**0 added, 0 removed, 91 changed.** All 91 changes are corrections to our own data (backfill), not news on the NVIDIA site. Eight NVIDIA manuals for ConnectX-6 family adapters, two for BlueField-2 controllers and the BlueField-3 manual list these products in a table headed "EOL'ed" or "Legacy (EOL)". Those tables have no lifecycle column, so earlier runs recorded the products as `documented`, which counts as current. They are now `end_of_life`.

Effect: retired hardware records go from 120 to 210, and current ones from 220 to 130. The newly retired products are now hidden by default on the report page. Part numbers did not change. Schema stays v11.

Run: 9 index pages, the same 140 links as on 2026-12-16 (133 hardware manuals and 7 UFM software manuals), 1,859 manual pages. The hardware pages updated since the last run (bf4dpu, SN6000 introduction, UFM XDR-DC and UFM Cyber-AI 4.5 hardware overviews, Skyway-3 configuration pages) bring no new part numbers. The first four were read against the inventory and match it.

## Added

None.

## Removed

None.

## Changed

Every row below is a backfill correction: `status` and the matching `sku_lifecycle` entries `documented -> end_of_life`.

### ConnectX-6: [connectx6vpiocp3hw](https://networking-docs.nvidia.com/connectx6vpiocp3hw) (5 records)

| Model / Legacy OPN | NVIDIA OPN | status |
|---|---|---|
| MCX653435M-HDAI | `900-9X657-0018-MI0` | `documented -> end_of_life` |
| MCX653436A-HDAI | `900-9X657-0058-SI2` | `documented -> end_of_life` |
| MCX653435A-HDAI | `900-9X657-0018-SI0` | `documented -> end_of_life` |
| MCX653435A-EDAI | `900-9X657-0016-SI0` | `documented -> end_of_life` |
| MCX653435A-HDAE | `900-9X657-0018-SE0` | `documented -> end_of_life` |

### ConnectX-6: [connectx6ocp3hw](https://networking-docs.nvidia.com/connectx6ocp3hw) (1 record)

| Model / Legacy OPN | NVIDIA OPN | status |
|---|---|---|
| MCX613436A-VDAI | `900-9X657-0008-SI0` | `documented -> end_of_life` |

### ConnectX-6 Lx: [connectx6lxocp3hw](https://networking-docs.nvidia.com/connectx6lxocp3hw) (6 records)

| Model / Legacy OPN | NVIDIA OPN | status |
|---|---|---|
| MCX631432AN-ADAB | `900-9X625-0053-SB0` | `documented -> end_of_life` |
| MCX631432AE-ADAB | `900-9X625-0063-SB0` | `documented -> end_of_life` |
| MCX631432AS-ADAI | `900-9X625-0073-SI0` | `documented -> end_of_life` |
| MCX631435AN-GDAB | `900-9X659-0015-SB1` | `documented -> end_of_life` |
| MCX631435AC-GDAB | `900-9X659-0045-SB0` | `documented -> end_of_life` |
| MCX631435AE-GDAB | `900-9X659-0025-SB0` | `documented -> end_of_life` |

### ConnectX-6 Dx: [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) (18 records)

| Model / Legacy OPN | NVIDIA OPN | status |
|---|---|---|
| MCX623432AS-ADAB | `900-9X624-0073-SB0` | `documented -> end_of_life` |
| MCX623432AE-ADAB | `900-9X624-0063-SB0` | `documented -> end_of_life` |
| MCX623432AC-GDAB | `900-9X624-0085-SB0` | `documented -> end_of_life` |
| MCX623432AS-GDAI | `900-9X624-0075-SI0` | `documented -> end_of_life` |
| MCX623435AN-CDAB | `900-9X658-0016-SB0` | `documented -> end_of_life` |
| MCX623435AC-CDAB | `900-9X658-0046-SB0` | `documented -> end_of_life` |
| MCX623436MN-CDAB | `900-9X658-0056-MB0` | `documented -> end_of_life` |
| MCX623435AE-CDAB | `900-9X658-0026-SB0` | `documented -> end_of_life` |
| MCX623435AS-VDAI | `900-9X658-0038-SI0` | `documented -> end_of_life` |
| MCX623436AE-CDAB | `900-9X658-0066-SB0` | `documented -> end_of_life` |
| MCX623436AS-CDAI | `900-9X658-0076-SI0` | `documented -> end_of_life` |
| MCX623439MC-CDAB | `900-9X675-0046-MB0` | `documented -> end_of_life` |
| MCX623432AC-ADAB | `900-9X624-0083-SB0` | `documented -> end_of_life` |
| MCX623432AN-ADAB | `900-9X624-0003-SB0` | `documented -> end_of_life` |
| MCX623432AN-GDAB | `900-9X624-0055-SB0` | `documented -> end_of_life` |
| MCX623435AC-VDAB | `900-9X658-0048-SB0` | `documented -> end_of_life` |
| MCX623435MN-CDAB | `900-9X658-0016-MB0` | `documented -> end_of_life` |
| MCX623435AN-VDAB | `900-9X658-0018-SB0` | `documented -> end_of_life` |

### ConnectX-6 / ConnectX-6 DE: [connectx6vpihw](https://networking-docs.nvidia.com/connectx6vpihw) (13 records)

| Model / Legacy OPN | NVIDIA OPN | status |
|---|---|---|
| MCX653105A-EFAT | `900-9X603-0016-DT0` | `documented -> end_of_life` |
| MCX653106A-EFAT | `900-9X603-0056-DT0` | `documented -> end_of_life` |
| MCX651105A-EDAT | `900-9X628-0016-ST0` | `documented -> end_of_life` |
| MCX653105A-ECAT | `900-9X6AF-0016-ST1` | `documented -> end_of_life` |
| MCX653106A-ECAT | `900-9X6AF-0056-MT1` | `documented -> end_of_life` |
| MCX654106A-HCAT | `900-9X6B4-0058-DT0` | `documented -> end_of_life` |
| MCX653105A-HDAL | `900-9X6AF-0018-SS0` | `documented -> end_of_life` |
| MCX653106A-HDAL | `900-9X6AF-0058-SS0` | `documented -> end_of_life` |
| MCX683105AN-HDAT | `900-9X0BC-001H-ST1` | `documented -> end_of_life` |
| MCX654106A-ECAT | `900-9X6B4-0056-DT0` | `documented -> end_of_life` |
| MCX654105A-HCAT | `900-9X6B4-0018-DT2` | `documented -> end_of_life` |
| MCX653105A-HDAT | `900-9X6AF-0018-MT2` | `documented -> end_of_life` |
| MCX653106A-HDAT | `900-9X6AF-0058-ST1` | `documented -> end_of_life` |

### ConnectX-6: [connectx6enhw](https://networking-docs.nvidia.com/connectx6enhw) (4 records)

| Model / Legacy OPN | NVIDIA OPN | status |
|---|---|---|
| MCX614106A-CCAT | `900-9X6B4-0056-DT1` | `documented -> end_of_life` |
| MCX614105A-VCAT | `900-9X6B4-0018-DT1` | `documented -> end_of_life` |
| MCX614106A-VCAT | `900-9X6B4-0058-DT1` | `documented -> end_of_life` |
| MCX613106A-VDAT | `900-9X6AF-0058-MT1` | `documented -> end_of_life` |

### ConnectX-6 Lx: [connectx6lxhw](https://networking-docs.nvidia.com/connectx6lxhw) (4 records)

| Model / Legacy OPN | NVIDIA OPN | status |
|---|---|---|
| MCX631102AE-ADAT | `900-9X662-0063-ST0` | `documented -> end_of_life` |
| MCX631105AE-GDAT | `900-9X601-0025-ST0` | `documented -> end_of_life` |
| MCX631105AN-GDAT | `900-9X601-0015-SQ0` | `documented -> end_of_life` |
| MCX631105AC-GDAT | `900-9X601-0045-ST0` | `documented -> end_of_life` |

### ConnectX-6 Dx: [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) (29 records)

| Model / Legacy OPN | NVIDIA OPN | status |
|---|---|---|
| MCX621202AS-ADAT | — | `documented -> end_of_life` |
| MCX621202AC-ADAT | — | `documented -> end_of_life` |
| MCX623105AN-VDAT | — | `documented -> end_of_life` |
| MCX623102AS-ADAT | — | `documented -> end_of_life` |
| MCX621102AN-ADAT | — | `documented -> end_of_life` |
| MCX621102AC-ADAT | — | `documented -> end_of_life` |
| MCX623102AC-ADAT | — | `documented -> end_of_life` |
| MCX623102AN-ADAT | — | `documented -> end_of_life` |
| MCX621102AE-ADAT | — | `documented -> end_of_life` |
| MCX623102AC-GDAT | — | `documented -> end_of_life` |
| MCX623102AN-GDAT | — | `documented -> end_of_life` |
| MCX623102AE-GDAT | — | `documented -> end_of_life` |
| MCX623102AS-GDAT | — | `documented -> end_of_life` |
| MCX623105AN-CDAT | — | `documented -> end_of_life` |
| MCX623106PC-CDAT | — | `documented -> end_of_life` |
| MCX623105AC-CDAT | — | `documented -> end_of_life` |
| MCX623105AE-CDAT | — | `documented -> end_of_life` |
| MCX623106AE-CDAT | — | `documented -> end_of_life` |
| MCX623109AC-CDAT | — | `documented -> end_of_life` |
| MCX623109AN-CDAT | — | `documented -> end_of_life` |
| MCX623106GC-CDAT | — | `documented -> end_of_life` |
| MCX623106TC-CDAT | — | `documented -> end_of_life` |
| MCX623106GN-CDAT | — | `documented -> end_of_life` |
| MCX623106PE-CDAT | — | `documented -> end_of_life` |
| MCX623106PN-CDAT | — | `documented -> end_of_life` |
| MCX623106TN-CDAT | — | `documented -> end_of_life` |
| MCX623105AE-VDAT | — | `documented -> end_of_life` |
| MCX623105AS-VDAT | — | `documented -> end_of_life` |
| MCX623105AC-VDAT | — | `documented -> end_of_life` |

### BlueField-3: [bf3dpu](https://networking-docs.nvidia.com/bf3dpu) (4 records)

| Model / Legacy OPN | NVIDIA OPN | status |
|---|---|---|
| BlueField-3 DPU B3210 | `900-9D3B6-00CC-AA0`, `900-9D3B6-00SC-AA0` | `documented -> end_of_life` |
| BlueField-3 DPU B3210E | `900-9D3B6-00CC-EA0`, `900-9D3B6-00SC-EA0` | `documented -> end_of_life` |
| BlueField-3 SuperNIC B3210L | `900-9D3B4-00CC-EA0`, `900-9D3B4-00SC-EA0` | `documented -> end_of_life` |
| BlueField-3 SuperNIC B3140L | `900-9D3B4-00EN-EA0`, `900-9D3B4-00PN-EA0` | `documented -> end_of_life` |

**BlueField-3 DPU B3240**: the record stays `MP`, because `900-9D3B6-00CN-PA0` is still in mass production. `sku_lifecycle` changes `documented -> end_of_life` for `900-9D3L6-00CN-AA0`, `900-9D3B6-00CN-AB0`, `900-9D3B6-00SN-AB0`. The description now says so too.

### BlueField-2 BF2500: [bluefield2vpicontrollerhw](https://networking-docs.nvidia.com/bluefield2vpicontrollerhw) (4 records)

| Model / Legacy OPN | NVIDIA OPN | status |
|---|---|---|
| MBF2H516B-EENOT | `900-9D205-0056-ST0` | `documented -> end_of_life` |
| MBF2H516B-EEEOT | `900-9D205-0066-ST0` | `documented -> end_of_life` |
| MBF2H515B-HENOT | `900-9D205-0058-ST0` | `documented -> end_of_life` |
| MBF2H515B-HEEOT | `900-9D205-0068-ST0` | `documented -> end_of_life` |

### BlueField-2 BF2500: [bf2endpucontroller](https://networking-docs.nvidia.com/bf2endpucontroller) (2 records)

| Model / Legacy OPN | NVIDIA OPN | status |
|---|---|---|
| MBF2H516B-CEEOT | — | `documented -> end_of_life` |
| MBF2H516B-CENOT | — | `documented -> end_of_life` |

## Coverage gaps

- **MCA7J60-Nxxx**: unchanged. The LinkX index still links it to the MMA4Z00-NS-T manual, so the record has no OPNs.
- **Part numbers outside ordering tables, not recorded** (unchanged): `900-9D3L6-00CN-SA0`, `MCX542A-ACAN`, `MCX623439MN-CDAB`, `MCX753436AS-HEAB`, `MBF2H516A-EECOT`, `MEB000386`, `930-9DPWR-B400-000`, and BlueField-2 OPNs that appear only in revision histories (`MBF2H515B-VEEOT`, `MBF2H515B-VENOT`, `MBF2H522C-AECOT`, `MBF2H522C-AESOT`, `MBS2M512C-AECOT`, `MBS2M512C-AESOT`, `MBF2M516H-EECOT`).
- **Field-replaceable units not recorded** (unchanged): switch fans, PSUs, rail kits, power cords and laser sources (`930-9B*`, `930-9N*`, `930-9S*`, `930-9IAW0-00K00`, `MTEF-*`), and UFM, gateway and MetroX FRUs (`MUA96*-SD`, `MUA97D-SD`, `MUA97D-SKIT`, `MGA100-*`, `MGA400-*`, `TQ8400-SD`).
- **Closed**: `mca7j65nxxx800pub`, `mca7j75nxxx800pub`, `mma2l20arspec` and `ufmsdn20apphw` were listed on 2026-12-16 as single-page manuals. They are landing pages for nested manuals. This run read those (29 pages), and all their part numbers are in the inventory.
- **No published lifecycle**: products still marked `documented` are in tables with neither a lifecycle column nor an EoL heading. They include BlueField-1 and some ConnectX-6 Dx/Lx cards.
- **Not refreshed**: LinkX detail attributes (reach, medium, fabric) were not re-compared field by field.

## Follow-up (same day, after the owner's answers)

- **B3240 split** by mechanical variant. Part numbers are unchanged, and retired hardware records go from 210 to 212 (130 current). Source: [bf3dpu](https://networking-docs.nvidia.com/bf3dpu).

| Model | NVIDIA OPN | status |
|---|---|---|
| BlueField-3 DPU B3240 (single-slot, cold-aisle servers only) | `900-9D3B6-00CN-PA0` | `MP` |
| BlueField-3 DPU B3240 (dual-slot) | `900-9D3B6-00CN-AB0`, `900-9D3B6-00SN-AB0` | `end_of_life` |
| BlueField-3 DPU B3240 (liquid-cooled) | `900-9D3L6-00CN-AA0` | `end_of_life` |

- **Switch and appliance FRUs**: will not be inventoried. The replacement parts already recorded for CS7500/CS8500 stay.
- **UFM software manuals**: will not be inventoried.

---
Generated for `data/nvidia-interconnects.json` (schema v11, snapshot 2026-12-22) in https://github.com/pi4-dev/nvidia-networking. Report page: https://pi4-dev.github.io/nvidia-networking/
