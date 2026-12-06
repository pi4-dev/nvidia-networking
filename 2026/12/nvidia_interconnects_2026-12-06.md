# NVIDIA networking hardware inventory — change report 2026-12-06
Full-coverage run (schema v10 → v11). The completeness check against every hardware manual linked from the nine NVIDIA index pages found 36 manuals without any record and 1017 ordering-table part-number tokens (NVIDIA SKUs, legacy OPNs, per-length cable OPNs) missing from the inventory (mostly EoL/legacy/OCP products that earlier runs had treated as out of scope). All of them are now backfilled: **281 records added, 7 family-level records replaced by per-SKU/per-model records, 153 field changes**. Nothing below is a new announcement on the NVIDIA site unless stated; additions are marked *backfill*. After this run every linked hardware manual has ≥1 record and every OPN from its ordering table is in the JSON.
Added by section: Ethernet switches 7, InfiniBand switches, routers, gateways, long-haul, modular 21, BlueField DPUs / controllers / accessories 52, SuperNICs 4, ConnectX adapters 196, UFM appliances 1. Status of added records: documented 125, legacy 69, end_of_life 41, MP 39, prototype 6, end_of_support 1.
Sources: index tabs listed in the task, each manual's Ordering Information / introduction tables. Statuses come from the manuals' lifecycle columns (P-Rel → `pre_release`, EoL → `end_of_life`, EOS → `end_of_support`); manuals on the "Legacy Adapters" tab without a lifecycle column → `legacy`; no lifecycle published → `documented`.

## Added (backfill)

### Ethernet switches — 7
| Model | Status | NVIDIA OPN | Legacy OPN | Key data | Source |
|---|---|---|---|---|---|
| SN2100 | end_of_life | 920-9N100-00F4-0C0, 920-9N100-00F4-0X0, 920-9N100-00F7-0N0, 920-9N100-00F7-0X0, 920-9N100-00F7-0C0, 920-9N100-00R7-0C0, 920-9N100-00R4-0N0, 920-9N100-00R4-0X0, 920-9N100-00R7-0N0, 920-9N100-00R7-0X0 | MSN2100-BB2FC / MSN2100-BB2F / MSN2100-CB2FO / MSN2100-CB2F / MSN2100-CB2FC / MSN2100-CB2RC / MSN2100-BB2RO / MSN2100-BB2R / MSN2100-CB2RO / MSN2100-CB2R | 16x QSFP28 (40GbE / 100GbE) | [sn2000hw](https://networking-docs.nvidia.com/sn2000hw) |
| SN2700 | end_of_life | 920-9N101-00F4-0C0, 920-9N101-00F4-0X0, 920-9N101-00F7-0C1, 920-9N101-00F7-0N1, 920-9N101-00F7-0X0, 920-9N101-00F7-0X4, 920-9N101-00F7-1C1, 920-9N101-00F7-1N0, 920-9N101-00R4-0X0, 920-9N101-00R7-0C0, 920-9N101-00R7-0N0, 920-9N101-00R7-0X0, 920-9N101-00R7-0X2 | MSN2700-BS2FC / MSN2700-BS2F / MSN2700-CS2FC / MSN2700-CS2FO / MSN2700-CB2F / MSN2700-CS2F / MSN2700-CSBFC / MSN2700-CBBFO / MSN2700-BS2R / MSN2700-CS2RC / MSN2700-CS2RO / MSN2700-CB2R / MSN2700-CS2R | 32x QSFP28 (40GbE / 100GbE) | [sn2000hw](https://networking-docs.nvidia.com/sn2000hw) |
| SN2740 | end_of_support | 920-9N110-00R7-0X1, 920-9N110-09R7-0S0, 920-9N110-00F7-0N1, 920-9N110-00F7-0X1, 920-9N110-09F7-0S0 | MSN2740-CB2R1 / MSN2740-CB2R1OS / MSN2740-CB2F1O / MSN2740-CB2F1 / MSN2740-CB2F1OS | 32x QSFP28 (100GbE) | [sn2000hw](https://networking-docs.nvidia.com/sn2000hw) |
| SN2010 | end_of_life | 920-9N110-00F7-0C0, 920-9N110-00F7-0N0, 920-9N110-00F7-0X2, 920-9N110-00R7-0N0, 920-9N110-00R7-0X2 | MSN2010-CB2F3C / MSN2010-CB2FO / MSN2010-CB2F / MSN2010-CB2RO / MSN2010-CB2R | 18x SFP28 (25GbE); 4x QSFP28 (100GbE) | [sn2000hw](https://networking-docs.nvidia.com/sn2000hw) |
| SN2410 | end_of_life | 920-9N112-00F7-0C2, 920-9N112-00F7-0C3, 920-9N112-00F7-0N2, 920-9N112-00F7-0N3, 920-9N112-00F7-0X0, 920-9N112-00F7-0X2, 920-9N112-00R7-0C2, 920-9N112-00R7-0C3, 920-9N112-00R7-0N1, 920-9N112-00R7-0X1, 920-9N112-00R7-0X2, 920-9N112-00R7-1C0 | MSN2410-CB2FC / MSN2410-BB2FC / MSN2410-CB2FO / MSN2410-BB2FO / MSN2410-BB2F / MSN2410-CB2F / MSN2410-CB2RC / MSN2410-BB2RC / MSN2410-BB2RO / MSN2410-CB2R / MSN2410-BB2R / MSN2410-CBBRC | 48x SFP28 (25GbE); 8x QSFP28 (100GbE) | [sn2000hw](https://networking-docs.nvidia.com/sn2000hw) |
| SN3700C | end_of_life | 920-9N201-00F7-0N1, 920-9N201-00F7-0X0, 920-9N201-00R7-0N0, 920-9N201-00R7-0X0, 920-9N201-00F7-0C0, 920-9N201-00R7-0C0 | MSN3700-CS2FO / MSN3700-CS2F / MSN3700-CS2RO / MSN3700-CS2R / MSN3700-CS2FC / MSN3700-CS2RC | 32x QSFP28 (100GbE) | [sn3000hw](https://networking-docs.nvidia.com/sn3000hw) |
| SN3700 | end_of_life | 920-9N201-00FA-0N0, 920-9N201-00FA-0X0, 920-9N201-00RA-0N0, 920-9N201-00RA-0X0, 920-9N201-00FA-0C0, 920-9N201-00RA-0C0 | MSN3700-VS2FO / MSN3700-VS2F / MSN3700-VS2RO / MSN3700-VS2R / MSN3700-VS2FC / MSN3700-VS2RC | 32x QSFP56 (200GbE) | [sn3000hw](https://networking-docs.nvidia.com/sn3000hw) |

### InfiniBand switches, routers, gateways, long-haul, modular — 21
| Model | Status | NVIDIA OPN | Legacy OPN | Key data | Source |
|---|---|---|---|---|---|
| QM9700 | MP | 920-9B210-00FN-0M0, 920-9B210-00RN-0M2 | MQM9700-NS2F / MQM9700-NS2R | 32x OSFP (NDR 400Gb/s (64 ports via twin-port OSFP)) | [qm97x0hw](https://networking-docs.nvidia.com/qm97x0hw) |
| QM9701 | MP | 920-9B210-00RN-0M6 | MQM9701-NS2R | 32x OSFP (NDR 400Gb/s (64 ports via twin-port OSFP)) | [qm97x0hw](https://networking-docs.nvidia.com/qm97x0hw) |
| QM9790 | MP | 920-9B210-00FN-0D0, 920-9B210-00RN-0D0 | MQM9790-NS2F / MQM9790-NS2R | 32x OSFP (NDR 400Gb/s (64 ports via twin-port OSFP)) | [qm97x0hw](https://networking-docs.nvidia.com/qm97x0hw) |
| QM8700 | end_of_life | 920-9B110-00FH-0MD, 920-9B110-00RH-0M0 | MQM8700-HS2F / MQM8700-HS2R | 40x QSFP56 (HDR 200Gb/s) | [qm87xx](https://networking-docs.nvidia.com/qm87xx) |
| QM8790 | end_of_life | 920-9B110-00FH-0D0, 920-9B110-00RH-0D0 | MQM8790-HS2F / MQM8790-HS2R | 40x QSFP56 (HDR 200Gb/s) | [qm87xx](https://networking-docs.nvidia.com/qm87xx) |
| SB7700 | end_of_life | 920-9B010-00FE-0M2, 920-9B010-00RE-0M0, 920-9B010-00FE-0M0 | MSB7700-ES2F / MSB7700-ES2R / MSB7700-EB2F | 36x QSFP28 (EDR 100Gb/s) | [sb77x0edr](https://networking-docs.nvidia.com/sb77x0edr) |
| SB7790 | end_of_life | 920-9B010-00FE-0D1, 920-9B010-00FE-0D0, 920-9B010-00RE-0D0 | MSB7790-ES2F / MSB7790-EB2F / MSB7790-ES2R | 36x QSFP28 (EDR 100Gb/s) | [sb77x0edr](https://networking-docs.nvidia.com/sb77x0edr) |
| SB7800 | end_of_life | 920-9B110-00FE-0M3, 920-9B110-00RE-0M0 | MSB7800-ES2F / MSB7800-ES2R | 36x QSFP28 (EDR 100Gb/s) | [sb77x0edr](https://networking-docs.nvidia.com/sb77x0edr) |
| SB7890 | end_of_life | 920-9B110-00FE-0D0, 920-9B110-00RE-0D0 | MSB7890-ES2F / MSB7890-ES2R | 36x QSFP28 (EDR 100Gb/s) | [sb77x0edr](https://networking-docs.nvidia.com/sb77x0edr) |
| SB7780 | end_of_life | 920-9B010-00FE-0M1 | MSB7780-ES2F | 36x QSFP28 (EDR 100Gb/s) | [sb77x0edr](https://networking-docs.nvidia.com/sb77x0edr) |
| SB7880 | end_of_life | 920-9B110-00FE-0M1, 920-9B110-00RE-0M1 | MSB7880-ES2F / MSB7880-ES2R | 36x QSFP28 (EDR 100Gb/s) | [sb77x0edr](https://networking-docs.nvidia.com/sb77x0edr) |
| TQ8100 | end_of_life | 920-9B110-00FH-0M2 | MTQ8100-HS2F | 2x QSFP28 (100Gb/s long-reach); 8x QSFP56 (HDR 200Gb/s) | [tq8x00](https://networking-docs.nvidia.com/tq8x00) |
| TQ8200 | end_of_life | 920-9B110-00FH-0M1 | MTQ8200-HS2F | 2x QSFP28 (100Gb/s long-reach); 8x QSFP56 (HDR 200Gb/s) | [tq8x00](https://networking-docs.nvidia.com/tq8x00) |
| CS7500 | documented | — | — | 648x QSFP28 (EDR 100Gb/s) | [cs7500edr](https://networking-docs.nvidia.com/cs7500edr) |
| MSB7510-E | documented | MSB7510-E | MSB7510-E | 36x QSFP28 (EDR 100Gb/s) | [cs7500edr](https://networking-docs.nvidia.com/cs7500edr) |
| MSB7560-E | documented | MSB7560-E | MSB7560-E | 36x QSFP28 (EDR 100Gb/s) | [cs7500edr](https://networking-docs.nvidia.com/cs7500edr) |
| MSB7520-E | documented | MSB7520-E | MSB7520-E | 100Gb/s EDR | [cs7500edr](https://networking-docs.nvidia.com/cs7500edr) |
| MSB7570-E | documented | MSB7570-E | MSB7570-E | 100Gb/s EDR | [cs7500edr](https://networking-docs.nvidia.com/cs7500edr) |
| MMB7500 | documented | MMB7500 | MMB7500 | x86 dual-core chassis management module, RoHS R6; fits CS7500; fits CS7520 | [cs7500edr](https://networking-docs.nvidia.com/cs7500edr) |
| CS7520 | documented | — | — | 216x QSFP28 (EDR 100Gb/s) | [cs7520edr](https://networking-docs.nvidia.com/cs7520edr) |
| CS8500 | end_of_life | — | — | 800x QSFP56 (HDR 200Gb/s) | [cs8500sysum](https://networking-docs.nvidia.com/cs8500sysum) |

### BlueField DPUs / controllers / accessories — 52
| Model | Status | NVIDIA OPN | Legacy OPN | Key data | Source |
|---|---|---|---|---|---|
| BlueField-3 DPU B3240 | MP | 900-9D3B6-00CN-PA0, 900-9D3L6-00CN-AA0, 900-9D3B6-00CN-AB0, 900-9D3B6-00SN-AB0 | — | PCIe FHHL · PCIe Gen5.0 x16 · VPI (IB/ETH) · 2x QSFP112 (400G / NDR) | [bf3dpu](https://networking-docs.nvidia.com/bf3dpu) |
| BlueField-3 DPU B3220 | MP | 900-9D3B6-00CV-AA0, 900-9D3B6-00SV-AA0 | — | PCIe FHHL · PCIe Gen5.0 x16 · VPI (IB/ETH) · 2x QSFP112 (200G / NDR200) | [bf3dpu](https://networking-docs.nvidia.com/bf3dpu) |
| BlueField-3 DPU B3210 | documented | 900-9D3B6-00CC-AA0, 900-9D3B6-00SC-AA0 | — | PCIe Gen5.0 x16 · VPI (IB/ETH) · 2x QSFP112 (100G / HDR100) | [bf3dpu](https://networking-docs.nvidia.com/bf3dpu) |
| BlueField-3 DPU B3210E | documented | 900-9D3B6-00CC-EA0, 900-9D3B6-00SC-EA0 | — | PCIe FHHL · PCIe Gen5.0 x16 · VPI (IB/ETH) · 2x QSFP112 (100G / HDR100) | [bf3dpu](https://networking-docs.nvidia.com/bf3dpu) |
| MBF2H332A-AECOT | MP | 900-9D206-0083-ST3 | MBF2H332A-AECOT | PCIe HHHL · PCIe Gen4.0 x8 · ETH · 2x SFP56 (25G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2H332A-AEEOT | MP | 900-9D206-0063-ST2 | MBF2H332A-AEEOT | PCIe HHHL · PCIe Gen4.0 x8 · ETH · 2x SFP56 (25G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2H332A-AENOT | MP | 900-9D206-0053-SQ0 | MBF2H332A-AENOT | PCIe HHHL · PCIe Gen4.0 x8 · ETH · 2x SFP56 (25G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2H512C-AECOT | MP | 900-9D218-0083-ST2 | MBF2H512C-AECOT | PCIe FHHL · PCIe Gen4.0 x8 · ETH · 2x SFP56 (25G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2H512C-AESOT | MP | 900-9D218-0073-ST1 | MBF2H512C-AESOT | PCIe FHHL · PCIe Gen4.0 x8 · ETH · 2x SFP56 (25G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2H512C-AEUOT | MP | 900-9D218-0073-ST4 | MBF2H512C-AEUOT | PCIe FHHL · PCIe Gen4.0 x8 · ETH · 2x SFP56 (25G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2H532C-AECOT | MP | 900-9D218-0083-ST4 | MBF2H532C-AECOT | PCIe FHHL · PCIe Gen4.0 x8 · ETH · 2x SFP56 (25G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2H532C-AESOT | MP | 900-9D218-0073-ST0 | MBF2H532C-AESOT | PCIe FHHL · PCIe Gen4.0 x8 · ETH · 2x SFP56 (25G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2H516C-CECOT | MP | 900-9D208-0086-SQ0 | MBF2H516C-CECOT | PCIe FHHL · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2H516C-CESOT | MP | 900-9D208-0076-ST1 | MBF2H516C-CESOT | PCIe FHHL · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2H516C-CEUOT | MP | 900-9D208-0076-STA | MBF2H516C-CEUOT | PCIe FHHL · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2M516C-CECOT | MP | 900-9D208-0086-ST3 | MBF2M516C-CECOT | PCIe FHHL · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2M516C-CESOT | MP | 900-9D208-0076-ST5 | MBF2M516C-CESOT | PCIe FHHL · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2H536C-CECOT | MP | 900-9D208-0086-ST2 | MBF2H536C-CECOT | PCIe FHHL · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2H536C-CESOT | MP | 900-9D208-0076-ST3 | MBF2H536C-CESOT | PCIe FHHL · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2H536C-CEUOT | MP | 900-9D208-0076-STB | MBF2H536C-CEUOT | PCIe FHHL · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2M355A-VECOT | end_of_life | 900-9D250-0048-ST0 | MBF2M355A-VECOT | PCIe Gen4.0 x16 · ETH · 1x QSFP56 (200G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2M355A-VESOT | end_of_life | 900-9D250-0038-ST3 | MBF2M355A-VESOT | PCIe Gen4.0 x16 · ETH · 1x QSFP56 (200G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2H516A-CEEOT | end_of_life | 900-9D219-0006-ST0 | MBF2H516A-CEEOT | PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2H516A-CENOT | end_of_life | 900-9D219-0056-ST2 | MBF2H516A-CENOT | PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2M516A-CECOT | end_of_life | 900-9D219-0086-ST1 | MBF2M516A-CECOT | PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2M516A-CEEOT | end_of_life | 900-9D219-0066-ST2 | MBF2M516A-CEEOT | PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2M516A-CENOT | end_of_life | 900-9D219-0056-SN1 | MBF2M516A-CENOT | PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G) | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) |
| MBF2M345A-HECOT | MP | 900-9D250-0048-ST1 | MBF2M345A-HECOT | PCIe HHHL · PCIe Gen4.0 x16 · VPI (IB/ETH) · 1x QSFP56 (200G / HDR) | [bluefield2vpihw](https://networking-docs.nvidia.com/bluefield2vpihw) |
| MBF2M345A-HESOT | MP | 900-9D250-0038-ST1 | MBF2M345A-HESOT | PCIe HHHL · PCIe Gen4.0 x16 · VPI (IB/ETH) · 1x QSFP56 (200G / HDR) | [bluefield2vpihw](https://networking-docs.nvidia.com/bluefield2vpihw) |
| MBF2H516A-EEEOT | end_of_life | 900-9D219-0066-ST3 | MBF2H516A-EEEOT | PCIe HHHL · PCIe Gen4.0 x16 · VPI (IB/ETH) · 2x QSFP56 (100G / HDR100 / EDR) | [bluefield2vpihw](https://networking-docs.nvidia.com/bluefield2vpihw) |
| MBF2H516A-EENOT | end_of_life | 900-9D219-0056-SQ0 | MBF2H516A-EENOT | PCIe HHHL · PCIe Gen4.0 x16 · VPI (IB/ETH) · 2x QSFP56 (100G / HDR100 / EDR) | [bluefield2vpihw](https://networking-docs.nvidia.com/bluefield2vpihw) |
| MBF2H516C-EECOT | end_of_life | 900-9D208-0086-ST1 | MBF2H516C-EECOT | PCIe HHHL · PCIe Gen4.0 x16 · VPI (IB/ETH) · 2x QSFP56 (100G / HDR100 / EDR) | [bluefield2vpihw](https://networking-docs.nvidia.com/bluefield2vpihw) |
| MBF2H516C-EESOT | end_of_life | 900-9D208-0076-ST2 | MBF2H516C-EESOT | PCIe HHHL · PCIe Gen4.0 x16 · VPI (IB/ETH) · 2x QSFP56 (100G / HDR100 / EDR) | [bluefield2vpihw](https://networking-docs.nvidia.com/bluefield2vpihw) |
| MBF2M516A-EECOT | end_of_life | 900-9D219-0086-ST0 | MBF2M516A-EECOT | PCIe HHHL · PCIe Gen4.0 x16 · VPI (IB/ETH) · 2x QSFP56 (100G / HDR100 / EDR) | [bluefield2vpihw](https://networking-docs.nvidia.com/bluefield2vpihw) |
| MBF2M516A-EEEOT | end_of_life | 900-9D219-0066-ST0 | MBF2M516A-EEEOT | PCIe HHHL · PCIe Gen4.0 x16 · VPI (IB/ETH) · 2x QSFP56 (100G / HDR100 / EDR) | [bluefield2vpihw](https://networking-docs.nvidia.com/bluefield2vpihw) |
| MBF2M516A-EENOT | end_of_life | MBF2M516A-EENOT | MBF2M516A-EENOT | PCIe HHHL · PCIe Gen4.0 x16 · VPI (IB/ETH) · 2x QSFP56 (100G / HDR100 / EDR) | [bluefield2vpihw](https://networking-docs.nvidia.com/bluefield2vpihw) |
| MBF2M516C-EECOT | end_of_life | 900-9D208-0086-ST4 | MBF2M516C-EECOT | PCIe HHHL · PCIe Gen4.0 x16 · VPI (IB/ETH) · 2x QSFP56 (100G / HDR100 / EDR) | [bluefield2vpihw](https://networking-docs.nvidia.com/bluefield2vpihw) |
| MBF2M516C-EESOT | end_of_life | 900-9D208-0076-ST6 | MBF2M516C-EESOT | PCIe HHHL · PCIe Gen4.0 x16 · VPI (IB/ETH) · 2x QSFP56 (100G / HDR100 / EDR) | [bluefield2vpihw](https://networking-docs.nvidia.com/bluefield2vpihw) |
| MBF2H516B-EENOT | documented | 900-9D205-0056-ST0 | MBF2H516B-EENOT | PCIe FHHL · PCIe Gen4 x16 · VPI (IB/ETH) · 2x QSFP56 (100G / 1G / HDR100 / EDR) | [bluefield2vpicontrollerhw](https://networking-docs.nvidia.com/bluefield2vpicontrollerhw) |
| MBF2H516B-EEEOT | documented | 900-9D205-0066-ST0 | MBF2H516B-EEEOT | PCIe FHHL · PCIe Gen4 x16 · VPI (IB/ETH) · 2x QSFP56 (100G / 1G / HDR100 / EDR) | [bluefield2vpicontrollerhw](https://networking-docs.nvidia.com/bluefield2vpicontrollerhw) |
| MBF2H515B-HENOT | documented | 900-9D205-0058-ST0 | MBF2H515B-HENOT | PCIe FHHL · PCIe Gen4 x16 · VPI (IB/ETH) · 1x QSFP56 (200G / 1G / HDR) | [bluefield2vpicontrollerhw](https://networking-docs.nvidia.com/bluefield2vpicontrollerhw) |
| MBF2H515B-HEEOT | documented | 900-9D205-0068-ST0 | MBF2H515B-HEEOT | PCIe FHHL · PCIe Gen4 x16 · VPI (IB/ETH) · 1x QSFP56 (200G / 1G / HDR) | [bluefield2vpicontrollerhw](https://networking-docs.nvidia.com/bluefield2vpicontrollerhw) |
| MBF2H516B-CEEOT | documented | MBF2H516B-CEEOT | MBF2H516B-CEEOT | FHHL * · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G) | [bf2endpucontroller](https://networking-docs.nvidia.com/bf2endpucontroller) |
| MBF2H516B-CENOT | documented | MBF2H516B-CENOT | MBF2H516B-CENOT | FHHL · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G) | [bf2endpucontroller](https://networking-docs.nvidia.com/bf2endpucontroller) |
| MBF1M606A-CSNAT | documented | MBF1M606A-CSNAT | MBF1M606A-CSNAT | PCIe Gen4.0 x16 · 2x QSFP28 (100G) | [bluefield1600hw](https://networking-docs.nvidia.com/bluefield1600hw) |
| MBF1M606A-ESNAT | documented | MBF1M606A-ESNAT | MBF1M606A-ESNAT | PCIe Gen4.0 x16 · VPI (IB/ETH) · 2x QSFP28 (100G) | [bluefield1600hw](https://networking-docs.nvidia.com/bluefield1600hw) |
| MBF1M616A-CSNAT | documented | MBF1M616A-CSNAT | MBF1M616A-CSNAT | PCIe Gen4.0 x16 · 2x QSFP28 (100G) | [bluefield1600hw](https://networking-docs.nvidia.com/bluefield1600hw) |
| MBF1M626A-CSNAT | documented | MBF1M626A-CSNAT | MBF1M626A-CSNAT | PCIe Gen3.0 x16 · 2x QSFP28 (100G) | [bluefield1600hw](https://networking-docs.nvidia.com/bluefield1600hw) |
| MBF1M636A-CSNAT | documented | MBF1M636A-CSNAT | MBF1M636A-CSNAT | PCIe Gen3.0 x16 · 2x QSFP28 (100G) | [bluefield1600hw](https://networking-docs.nvidia.com/bluefield1600hw) |
| MBF1M646A-CSNAT | documented | MBF1M646A-CSNAT | MBF1M646A-CSNAT | PCIe Gen4.0 x16 · ETH · 2x QSFP28 (100G) | [bluefield1600hw](https://networking-docs.nvidia.com/bluefield1600hw) |
| MBF1M656A-CSNAT | documented | MBF1M656A-CSNAT | MBF1M656A-CSNAT | PCIe Gen3.0 x16 · 2x QSFP28 (100G) | [bluefield1600hw](https://networking-docs.nvidia.com/bluefield1600hw) |
| 930-9XCBL-000A-000 | documented | 930-9XCBL-000A-000 | — | NVIDIA SuperNIC 200mm Cable Extender for Low-Speed Signals Over 30p Debug Connector | [bf4dpu](https://networking-docs.nvidia.com/bf4dpu) |

### SuperNICs — 4
| Model | Status | NVIDIA OPN | Legacy OPN | Key data | Source |
|---|---|---|---|---|---|
| BlueField-3 SuperNIC B3220L | MP | 900-9D3B4-00CV-EA0, 900-9D3B4-00SV-EA0 | — | PCIe FHHL · PCIe Gen5.0 x16 · VPI (IB/ETH) · 2x QSFP112 (200G / NDR200) | [bf3dpu](https://networking-docs.nvidia.com/bf3dpu) |
| BlueField-3 SuperNIC B3140H | MP | 900-9D3D4-00EN-HA0, 900-9D3D4-00NN-HA0 | — | PCIe HHHL · PCIe Gen5.0 x16 · VPI (IB/ETH) · 1x QSFP112 (400G / NDR) | [bf3dpu](https://networking-docs.nvidia.com/bf3dpu) |
| BlueField-3 SuperNIC B3210L | documented | 900-9D3B4-00CC-EA0, 900-9D3B4-00SC-EA0 | — | PCIe FHHL · PCIe Gen5.0 x16 · VPI (IB/ETH) · 2x QSFP112 (100G / HDR100) | [bf3dpu](https://networking-docs.nvidia.com/bf3dpu) |
| BlueField-3 SuperNIC B3140L | documented | 900-9D3B4-00EN-EA0, 900-9D3B4-00PN-EA0 | — | PCIe FHHL · PCIe Gen5.0 x16 · VPI (IB/ETH) · 1x QSFP112 (400G / NDR) | [bf3dpu](https://networking-docs.nvidia.com/bf3dpu) |

### ConnectX adapters (PCIe, OCP, legacy) and accessories — 196
| Model | Status | NVIDIA OPN | Legacy OPN | Key data | Source |
|---|---|---|---|---|---|
| MCX555A-ECAT | legacy | 900-9X5AD-0016-ST0 | MCX555A-ECAT | PCIe card · PCIe Gen3.0 x16 · VPI (IB/ETH) · 1x QSFP28 (100G / EDR) | [connectx5vpihw](https://networking-docs.nvidia.com/connectx5vpihw) |
| MCX556A-ECAT | legacy | 900-9X5AD-0056-ST8 | MCX556A-ECAT | PCIe card · PCIe Gen3.0 x16 · VPI (IB/ETH) · 2x QSFP28 (100G / EDR) | [connectx5vpihw](https://networking-docs.nvidia.com/connectx5vpihw) |
| MCX556A-ECUT | legacy | 900-9X5AD-0056-ST9 | MCX556A-ECUT | PCIe card · PCIe Gen3.0 x16 · VPI (IB/ETH) · 2x QSFP28 (100G / EDR) | [connectx5vpihw](https://networking-docs.nvidia.com/connectx5vpihw) |
| MCX556A-EDAT | legacy | 900-9X5AD-0056-STB | MCX556A-EDAT | PCIe card · PCIe Gen4.0 x16 · VPI (IB/ETH) · 2x QSFP28 (100G / EDR) | [connectx5vpihw](https://networking-docs.nvidia.com/connectx5vpihw) |
| MCX512A-ADAT | legacy | 900-9X5AZ-0053-ST5 | MCX512A-ADAT | PCIe card · PCIe Gen3.0/4.0 x8 · ETH · 2x SFP28 (25G) | [connectx5enhw](https://networking-docs.nvidia.com/connectx5enhw) |
| MCX516A-CDAT | legacy | 900-9X5AD-0056-ST7 | MCX516A-CDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 2x QSFP28 (100G) | [connectx5enhw](https://networking-docs.nvidia.com/connectx5enhw) |
| MCX516A-BDAT | legacy | 900-9X5AD-0054-ST0 | MCX516A-BDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 2x QSFP28 (40G) | [connectx5enhw](https://networking-docs.nvidia.com/connectx5enhw) |
| MCX512A-ACAT | legacy | 900-9X5AZ-0053-0T3 | MCX512A-ACAT | PCIe card · PCIe Gen3.0 x8 · ETH · 2x SFP28 (25G) | [connectx5enhw](https://networking-docs.nvidia.com/connectx5enhw) |
| MCX512A-ACUT | legacy | 900-9X5AZ-0053-ST4 | MCX512A-ACUT | PCIe card · PCIe Gen3.0 x8 · ETH · 2x SFP28 (10G / 25G) | [connectx5enhw](https://networking-docs.nvidia.com/connectx5enhw) |
| MCX512F-ACAT | legacy | 900-9X5AZ-0053-ST6 | MCX512F-ACAT | PCIe card · PCIe Gen3.0 x16 · ETH · 2x SFP28 (25G) | [connectx5enhw](https://networking-docs.nvidia.com/connectx5enhw) |
| MCX512F-ACHT | legacy | 900-9X5AZ-0053-ST0 | MCX512F-ACHT | PCIe card · PCIe Gen3.0 x16 · ETH · 2x SFP28 (25G) | [connectx5enhw](https://networking-docs.nvidia.com/connectx5enhw) |
| MCX515A-GCAT | legacy | 900-9X5AD-0015-ST0 | MCX515A-GCAT | PCIe card · PCIe Gen3.0 x16 · ETH · 1x QSFP28 (50G) | [connectx5enhw](https://networking-docs.nvidia.com/connectx5enhw) |
| MCX516A-GCAT | legacy | 900-9X5AD-0055-ST0 | MCX516A-GCAT | PCIe card · PCIe Gen3.0 x16 · ETH · 2x QSFP28 (50G) | [connectx5enhw](https://networking-docs.nvidia.com/connectx5enhw) |
| MCX515A-CCAT | legacy | 900-9X5AD-0016-ST1 | MCX515A-CCAT | PCIe card · PCIe Gen3.0 x16 · ETH · 1x QSFP28 (100G) | [connectx5enhw](https://networking-docs.nvidia.com/connectx5enhw) |
| MCX515A-CCUT | legacy | 900-9X5AD-0016-ST2 | MCX515A-CCUT | PCIe card · PCIe Gen3.0 x16 · ETH · 1x QSFP28 (100G) | [connectx5enhw](https://networking-docs.nvidia.com/connectx5enhw) |
| MCX516A-CCHT | legacy | 900-9X5AD-0056-ST6 | MCX516A-CCHT | PCIe card · PCIe Gen3.0 x16 · ETH · 2x QSFP28 (100G) | [connectx5enhw](https://networking-docs.nvidia.com/connectx5enhw) |
| MCX556M-ECAT-S25 | legacy | 900-9X5AD-0056-DT1 | MCX556M-ECAT-S25 | PCIe card + Socket Direct · PCIe Gen3.0 x8 (Socket Direct capable) · VPI (IB/ETH) · 2x QSFP28 (100G / EDR) | [connectx5vpisdhw](https://networking-docs.nvidia.com/connectx5vpisdhw) |
| MCX556M-ECAT-S35A | legacy | 900-9X5AD-0056-DT2 | MCX556M-ECAT-S35A | PCIe card + Socket Direct · PCIe Gen3.0 x8 (Socket Direct capable) · VPI (IB/ETH) · 2x QSFP28 (100G / EDR) | [connectx5vpisdhw](https://networking-docs.nvidia.com/connectx5vpisdhw) |
| MCX545A-ECAN | legacy | 900-9X568-0016-SN3 | MCX545A-ECAN | OCP 2.0 · PCIe Gen3.0 x16 · VPI (IB/ETH) · 1x QSFP28 (100G / EDR) | [connectx5ocp2hw](https://networking-docs.nvidia.com/connectx5ocp2hw) |
| MCX545B-ECAN | legacy | 900-9X568-0016-SN0 | MCX545B-ECAN | OCP 2.0 · PCIe Gen3.0 x16 · VPI (IB/ETH) · 1x QSFP28 (100G / EDR) | [connectx5ocp2hw](https://networking-docs.nvidia.com/connectx5ocp2hw) |
| MCX545M-ECAN | legacy | 900-9X568-0016-MN1 | MCX545M-ECAN | OCP 2.0 + Multi-Host · PCIe Gen3.0 x16 · VPI (IB/ETH) · 1x QSFP28 (100G / EDR) | [connectx5ocp2hw](https://networking-docs.nvidia.com/connectx5ocp2hw) |
| MCX546A-EDAN | legacy | 900-9X569-0056-SN0 | MCX546A-EDAN | OCP 2.0 · PCIe Gen4.0 x16 · VPI (IB/ETH) · 2x QSFP28 (100G / EDR) | [connectx5ocp2hw](https://networking-docs.nvidia.com/connectx5ocp2hw) |
| MCX562A-ACAI | legacy | 900-9X523-0053-SI1 | MCX562A-ACAI | OCP 3.0 SFF · PCIe Gen3.0 x16 · ETH · 2x SFP28 (25G) | [connectx5ocp3hw](https://networking-docs.nvidia.com/connectx5ocp3hw) |
| MCX562A-ACAB | legacy | 900-9X523-0053-SB1 | MCX562A-ACAB | OCP 3.0 SFF · PCIe Gen3.0 x16 · ETH · 2x SFP28 (25G) | [connectx5ocp3hw](https://networking-docs.nvidia.com/connectx5ocp3hw) |
| MCX566A-CCAI | legacy | 900-9X556-0056-SI1 | MCX566A-CCAI | OCP 3.0 SFF · PCIe Gen3.0 x16 · ETH · 2x QSFP28 (100G) | [connectx5ocp3hw](https://networking-docs.nvidia.com/connectx5ocp3hw) |
| MCX565A-CCAB | legacy | 900-9X556-0016-SB0 | MCX565A-CCAB | OCP 3.0 SFF · PCIe Gen3.0 x16 · ETH · 1x QSFP28 (100G) | [connectx5ocp3hw](https://networking-docs.nvidia.com/connectx5ocp3hw) |
| MCX566M-GDAI | legacy | 900-9X556-0055-MI0 | MCX566M-GDAI | OCP 3.0 SFF + Socket Direct + Multi-Host · PCIe Gen4.0/3.0 x16 (Socket Direct capable) · ETH · 2x QSFP28 (50G) | [connectx5ocp3hw](https://networking-docs.nvidia.com/connectx5ocp3hw) |
| MCX565M-CDAI | legacy | 900-9X556-0016-MI0 | MCX565M-CDAI | OCP 3.0 SFF + Socket Direct + Multi-Host · PCIe Gen4.0 x16 (Socket Direct capable) · ETH · 1x QSFP28 (100G) | [connectx5ocp3hw](https://networking-docs.nvidia.com/connectx5ocp3hw) |
| MCX565M-CDAB | legacy | 900-9X556-0016-MB0 | MCX565M-CDAB | OCP 3.0 SFF + Socket Direct + Multi-Host · PCIe Gen4.0 x16 (Socket Direct capable) · ETH · 1x QSFP28 (100G) | [connectx5ocp3hw](https://networking-docs.nvidia.com/connectx5ocp3hw) |
| MCX566A-CDAI | legacy | 900-9X556-0056-SI0 | MCX566A-CDAI | OCP 3.0 SFF · PCIe Gen4.0 x16 · ETH · 2x QSFP28 (100G) | [connectx5ocp3hw](https://networking-docs.nvidia.com/connectx5ocp3hw) |
| MCX566A-CDAB | legacy | 900-9X556-0056-SB0 | MCX566A-CDAB | OCP 3.0 SFF · PCIe Gen4.0 x16 · ETH · 2x QSFP28 (100G) | [connectx5ocp3hw](https://networking-docs.nvidia.com/connectx5ocp3hw) |
| MCX553Q-ECAS-AK70 | legacy | 900-9X515-0016-MP0 | MCX553Q-ECAS-AK70 | Multi-Host · PCIe Gen3.0 x4 · VPI (IB/ETH) · 1x QSFP28 (100G / EDR) | [connectx5mhhw](https://networking-docs.nvidia.com/connectx5mhhw) |
| MCX453A-FCAT | legacy | 900-9X426-0014-ST0 | MCX453A-FCAT | PCIe card · PCIe Gen3.0 x8 · VPI (IB/ETH) · 1x QSFP28 (40G / 56G / FDR) | [connectx4vpihw](https://networking-docs.nvidia.com/connectx4vpihw) |
| MCX454A-FCAT | legacy | 900-9X426-0054-ST0 | MCX454A-FCAT | PCIe card · PCIe Gen3.0 x8 · VPI (IB/ETH) · 2x QSFP28 (40G / 56G / FDR) | [connectx4vpihw](https://networking-docs.nvidia.com/connectx4vpihw) |
| MCX455A-FCAT | legacy | 900-9X4AC-0014-ST0 | MCX455A-FCAT | PCIe card · PCIe Gen3.0 x16 · VPI (IB/ETH) · 1x QSFP28 (40G / 56G / FDR) | [connectx4vpihw](https://networking-docs.nvidia.com/connectx4vpihw) |
| MCX456A-FCAT | legacy | 900-9X4AC-0054-ST0 | MCX456A-FCAT | PCIe card · PCIe Gen3.0 x16 · VPI (IB/ETH) · 2x QSFP28 (40G / 56G / FDR) | [connectx4vpihw](https://networking-docs.nvidia.com/connectx4vpihw) |
| MCX456A-ECAT | legacy | 900-9X4AC-0056-ST3 | MCX456A-ECAT | PCIe card · PCIe Gen3.0 x16 · VPI (IB/ETH) · 2x QSFP28 (100G / EDR) | [connectx4vpihw](https://networking-docs.nvidia.com/connectx4vpihw) |
| MCX413A-BCAT | legacy | 900-9X426-0014-ST1 | MCX413A-BCAT | PCIe card · PCIe Gen3.0 x8 · ETH · 1x QSFP28 (40G / 56G) | [connectx4enhw](https://networking-docs.nvidia.com/connectx4enhw) |
| MCX414A-BCAT | legacy | 900-9X426-0054-SQ0 | MCX414A-BCAT | PCIe card · PCIe Gen3.0 x8 · ETH · 2x QSFP28 (40G / 56G) | [connectx4enhw](https://networking-docs.nvidia.com/connectx4enhw) |
| MCX415A-BCAT | legacy | 900-9X4AC-0014-ST1 | MCX415A-BCAT | PCIe card · PCIe Gen3.0 x16 · ETH · 1x QSFP28 (40G / 56G) | [connectx4enhw](https://networking-docs.nvidia.com/connectx4enhw) |
| MCX416A-BCAT | legacy | 900-9X4AC-0054-ST1 | MCX416A-BCAT | PCIe card · PCIe Gen3.0 x16 · ETH · 2x QSFP28 (40G / 56G) | [connectx4enhw](https://networking-docs.nvidia.com/connectx4enhw) |
| MCX413A-GCAT | legacy | 900-9X426-0015-ST0 | MCX413A-GCAT | PCIe card · PCIe Gen3.0 x8 · ETH · 1x QSFP28 (50G) | [connectx4enhw](https://networking-docs.nvidia.com/connectx4enhw) |
| MCX414A-GCAT | legacy | 900-9X426-0055-ST0 | MCX414A-GCAT | PCIe card · PCIe Gen3.0 x8 · ETH · 2x QSFP28 (50G) | [connectx4enhw](https://networking-docs.nvidia.com/connectx4enhw) |
| MCX415A-GCAT | legacy | 900-9X4AC-0015-ST0 | MCX415A-GCAT | PCIe card · PCIe Gen3.0 x16 · ETH · 1x QSFP28 (50G) | [connectx4enhw](https://networking-docs.nvidia.com/connectx4enhw) |
| MCX416A-GCAT | legacy | 900-9X4AC-0055-ST0 | MCX416A-GCAT | PCIe card · PCIe Gen3.0 x16 · ETH · 2x QSFP28 (50G) | [connectx4enhw](https://networking-docs.nvidia.com/connectx4enhw) |
| MCX415A-CCAT | legacy | 900-9X4AC-0016-ST1 | MCX415A-CCAT | PCIe card · PCIe Gen3.0 x16 · ETH · 1x QSFP28 (100G) | [connectx4enhw](https://networking-docs.nvidia.com/connectx4enhw) |
| MCX416A-CCAT | legacy | 900-9X4AC-0056-ST1 | MCX416A-CCAT | PCIe card · PCIe Gen3.0 x16 · ETH · 2x QSFP28 (100G) | [connectx4enhw](https://networking-docs.nvidia.com/connectx4enhw) |
| MCX4111A-XCAT | legacy | 900-9X4B0-0012-0T1 | MCX4111A-XCAT | PCIe card · PCIe Gen3.0 x8 · ETH · 1x SFP28 (10G) | [connectx4lxhw](https://networking-docs.nvidia.com/connectx4lxhw) |
| MCX4121A-XCAT | legacy | 900-9X4B0-0052-0T1 | MCX4121A-XCAT | PCIe card · PCIe Gen3.0 x8 · ETH · 2x SFP28 (10G) | [connectx4lxhw](https://networking-docs.nvidia.com/connectx4lxhw) |
| MCX4121A-XCHT | legacy | 900-9X4B0-0052-ST0 | MCX4121A-XCHT | PCIe card · PCIe Gen3.0 x8 · ETH · 2x SFP28 (10G) | [connectx4lxhw](https://networking-docs.nvidia.com/connectx4lxhw) |
| MCX4111A-ACAT | legacy | 900-9X4B0-0013-0Q0 | MCX4111A-ACAT | PCIe card · PCIe Gen3.0 x8 · ETH · 1x SFP28 (25G) | [connectx4lxhw](https://networking-docs.nvidia.com/connectx4lxhw) |
| MCX4111A-ACUT | legacy | 900-9X4B0-0013-ST0 | MCX4111A-ACUT | PCIe card · PCIe Gen3.0 x8 · ETH · 1x SFP28 (25G) | [connectx4lxhw](https://networking-docs.nvidia.com/connectx4lxhw) |
| MCX4121A-ACUT | legacy | 900-9X4B0-0053-ST0 | MCX4121A-ACUT | PCIe card · PCIe Gen3.0 x8 · ETH · 2x SFP28 (25G) | [connectx4lxhw](https://networking-docs.nvidia.com/connectx4lxhw) |
| MCX4121A-ACHT | legacy | 900-9X4B0-0053-ST2 | MCX4121A-ACHT | PCIe card · PCIe Gen3.0 x8 · ETH · 2x SFP28 (25G) | [connectx4lxhw](https://networking-docs.nvidia.com/connectx4lxhw) |
| MCX4121A-ACST | legacy | 900-9X4B0-0053-ST3 | MCX4121A-ACST | PCIe card · PCIe Gen3.0 x8 · ETH · 2x SFP28 (25G) | [connectx4lxhw](https://networking-docs.nvidia.com/connectx4lxhw) |
| MCX4131A-BCAT | legacy | 900-9X429-0014-0T0 | MCX4131A-BCAT | PCIe card · PCIe Gen3.0 x8 · ETH · 1x QSFP28 (40G) | [connectx4lxhw](https://networking-docs.nvidia.com/connectx4lxhw) |
| MCX4131A-GCAT | legacy | 900-9X429-0015-0T0 | MCX4131A-GCAT | PCIe card · PCIe Gen3.0 x8 · ETH · 1x QSFP28 (50G) | [connectx4lxhw](https://networking-docs.nvidia.com/connectx4lxhw) |
| MCX4621A-XCAB | legacy | 900-9X422-0052-SB0 | MCX4621A-XCAB | OCP 3.0 SFF · PCIe Gen3.0 x8 · ETH · 2x SFP28 (10G) | [connectx4lxocphw](https://networking-docs.nvidia.com/connectx4lxocphw) |
| MCX4621A-ACAB | legacy | 900-9X422-0053-SB0 | MCX4621A-ACAB | OCP 3.0 SFF · PCIe Gen3.0 x8 · ETH · 2x SFP28 (25G) | [connectx4lxocphw](https://networking-docs.nvidia.com/connectx4lxocphw) |
| MCX4421A-XCQN | legacy | 900-9X414-0052-SN0 | MCX4421A-XCQN | OCP 2.0 Type 1 · PCIe Gen3.0 x8 · ETH · 2x SFP28 (10G) | [connectx4lxocp2hw](https://networking-docs.nvidia.com/connectx4lxocp2hw) |
| MCX4411A-ACAN | legacy | 900-9X414-0013-SN1 | MCX4411A-ACAN | OCP 2.0 Type 1 · PCIe Gen3.0 x8 · ETH · 1x SFP28 (25G) | [connectx4lxocp2hw](https://networking-docs.nvidia.com/connectx4lxocp2hw) |
| MCX4421A-ACAN | legacy | 900-9X414-0053-SN1 | MCX4421A-ACAN | OCP 2.0 Type 1 · PCIe Gen3.0 x8 · ETH · 2x SFP28 (25G) | [connectx4lxocp2hw](https://networking-docs.nvidia.com/connectx4lxocp2hw) |
| MCX4411A-ACQN | legacy | 900-9X414-0013-SN3 | MCX4411A-ACQN | OCP 2.0 Type 1 · PCIe Gen3.0 x8 · ETH · 1x SFP28 (25G) | [connectx4lxocp2hw](https://networking-docs.nvidia.com/connectx4lxocp2hw) |
| MCX4421A-ACQN | legacy | 900-9X414-0053-SN3 | MCX4421A-ACQN | OCP 2.0 Type 1 · PCIe Gen3.0 x8 · ETH · 2x SFP28 (25G) | [connectx4lxocp2hw](https://networking-docs.nvidia.com/connectx4lxocp2hw) |
| MCX4411A-ACUN | legacy | 900-9X414-0013-SN0 | MCX4411A-ACUN | OCP 2.0 Type 1 · PCIe Gen3.0 x8 · ETH · 1x SFP28 (25G) | [connectx4lxocp2hw](https://networking-docs.nvidia.com/connectx4lxocp2hw) |
| MCX4421A-ACUN | legacy | 900-9X414-0053-SN0 | MCX4421A-ACUN | OCP 2.0 Type 1 · PCIe Gen3.0 x8 · ETH · 2x SFP28 (25G) | [connectx4lxocp2hw](https://networking-docs.nvidia.com/connectx4lxocp2hw) |
| MCX4431A-GCAN | legacy | 900-9X473-0015-SN1 | MCX4431A-GCAN | OCP 2.0 Type 1 · PCIe Gen3.0 x8 · ETH · 1x QSFP28 (50G) | [connectx4lxocp2hw](https://networking-docs.nvidia.com/connectx4lxocp2hw) |
| MCX4431A-GCUN | legacy | 900-9X473-0015-SN0 | MCX4431A-GCUN | OCP 2.0 Type 1 · PCIe Gen3.0 x8 · ETH · 1x QSFP28 (50G) | [connectx4lxocp2hw](https://networking-docs.nvidia.com/connectx4lxocp2hw) |
| MCX4431M-GCAN | legacy | 900-9X473-0015-MN0 | MCX4431M-GCAN | OCP 2.0 Type 2 + Multi-Host · PCIe Gen3.0 x8 · ETH · 1x QSFP28 (50G) | [connectx4lxocp2hw](https://networking-docs.nvidia.com/connectx4lxocp2hw) |
| C9180P | prototype | 900-9X95E-00QB-MJ0 | — | OCP 3.0 TSFF + Socket Direct + Multi-Host · PCIe Gen6 x16 · VPI (IB/ETH) · 1x OSFP (800G / XDR) | [connectx9ocphw](https://networking-docs.nvidia.com/connectx9ocphw) |
| C9180P Partner Cooled | prototype | 900-9X95E-00QB-MP0 | — | OCP 3.0 TSFF + Socket Direct + Multi-Host · PCIe Gen6 x16 · VPI (IB/ETH) · 1x OSFP (800G / XDR) | [connectx9ocphw](https://networking-docs.nvidia.com/connectx9ocphw) |
| MCX653436A-HDAB | MP | 900-9X657-0058-SB0 | MCX653436A-HDAB | OCP 3.0 SFF · PCIe Gen4.0 x16 · VPI (IB/ETH) · 2x QSFP56 (200G / HDR) | [connectx6vpiocp3hw](https://networking-docs.nvidia.com/connectx6vpiocp3hw) |
| MCX653435M-HDAI | documented | 900-9X657-0018-MI0 | MCX653435M-HDAI | OCP 3.0 SFF · PCIe Gen4.0 x16 · VPI (IB/ETH) · 1x QSFP56 (200G / HDR) | [connectx6vpiocp3hw](https://networking-docs.nvidia.com/connectx6vpiocp3hw) |
| MCX653436A-HDAI | documented | 900-9X657-0058-SI2 | MCX653436A-HDAI | OCP 3.0 SFF · PCIe Gen4.0 x16 · VPI (IB/ETH) · 2x QSFP56 (200G / HDR) | [connectx6vpiocp3hw](https://networking-docs.nvidia.com/connectx6vpiocp3hw) |
| MCX653435A-HDAI | documented | 900-9X657-0018-SI0 | MCX653435A-HDAI | OCP 3.0 SFF · PCIe Gen4.0 x16 · VPI (IB/ETH) · 1x QSFP56 (200G / HDR) | [connectx6vpiocp3hw](https://networking-docs.nvidia.com/connectx6vpiocp3hw) |
| MCX653435A-EDAI | documented | 900-9X657-0016-SI0 | MCX653435A-EDAI | OCP 3.0 SFF · PCIe Gen3.0/4.0 x16 · VPI (IB/ETH) · 1x QSFP56 (100G / HDR100 / EDR) | [connectx6vpiocp3hw](https://networking-docs.nvidia.com/connectx6vpiocp3hw) |
| MCX653435A-HDAE | documented | 900-9X657-0018-SE0 | MCX653435A-HDAE | OCP 3.0 SFF · PCIe Gen4.0 x16 · VPI (IB/ETH) · 1x QSFP56 (200G / HDR) | [connectx6vpiocp3hw](https://networking-docs.nvidia.com/connectx6vpiocp3hw) |
| MCX613436A-VDAI | documented | 900-9X657-0008-SI0 | MCX613436A-VDAI | OCP 3.0 SFF · PCIe Gen3.0/4.0 x16 · ETH · 2x QSFP56 (200G) | [connectx6ocp3hw](https://networking-docs.nvidia.com/connectx6ocp3hw) |
| C8180P | prototype | 900-9X85E-00EX-MJ0 | — | OCP 3.0 TSFF + Socket Direct + Multi-Host · PCIe Gen6 x16 · VPI (IB/ETH) · 1x OSFP (800G / 400G / XDR) | [connectx8ocphw](https://networking-docs.nvidia.com/connectx8ocphw) |
| C8180P Partner Cooled | prototype | 900-9X85E-00EX-MP0 | — | OCP 3.0 TSFF + Socket Direct + Multi-Host · PCIe Gen6 x16 · VPI (IB/ETH) · 1x OSFP (800G / 400G / XDR) | [connectx8ocphw](https://networking-docs.nvidia.com/connectx8ocphw) |
| MCX631432AC-ADAB | documented | 900-9X625-0083-SB0 | MCX631432AC-ADAB | OCP 3.0 SFF · PCIe Gen4.0 x8 · ETH · 2x SFP28 (25G) | [connectx6lxocp3hw](https://networking-docs.nvidia.com/connectx6lxocp3hw) |
| MCX631432AS-ADAB | documented | 900-9X625-0073-SB1 | MCX631432AS-ADAB | OCP 3.0 SFF · PCIe Gen4.0 x8 · ETH · 2x SFP28 (25G) | [connectx6lxocp3hw](https://networking-docs.nvidia.com/connectx6lxocp3hw) |
| MCX631432AN-ADAB | documented | 900-9X625-0053-SB0 | MCX631432AN-ADAB | OCP 3.0 SFF · PCIe Gen4.0 x8 · ETH · 2x SFP28 (25G) | [connectx6lxocp3hw](https://networking-docs.nvidia.com/connectx6lxocp3hw) |
| MCX631432AE-ADAB | documented | 900-9X625-0063-SB0 | MCX631432AE-ADAB | OCP 3.0 SFF · PCIe Gen4.0 x8 · ETH · 2x SFP28 (25G) | [connectx6lxocp3hw](https://networking-docs.nvidia.com/connectx6lxocp3hw) |
| MCX631432AS-ADAI | documented | 900-9X625-0073-SI0 | MCX631432AS-ADAI | OCP 3.0 SFF · PCIe Gen4.0 x8 · ETH · 2x SFP28 (25G) | [connectx6lxocp3hw](https://networking-docs.nvidia.com/connectx6lxocp3hw) |
| MCX631435AN-GDAB | documented | 900-9X659-0015-SB1 | MCX631435AN-GDAB | OCP 3.0 SFF · PCIe Gen4.0 x8 · ETH · 1x QSFP28 (50G) | [connectx6lxocp3hw](https://networking-docs.nvidia.com/connectx6lxocp3hw) |
| MCX631435AC-GDAB | documented | 900-9X659-0045-SB0 | MCX631435AC-GDAB | OCP 3.0 SFF · PCIe Gen4.0 x8 · ETH · 1x QSFP28 (50G) | [connectx6lxocp3hw](https://networking-docs.nvidia.com/connectx6lxocp3hw) |
| MCX631435AE-GDAB | documented | 900-9X659-0025-SB0 | MCX631435AE-GDAB | OCP 3.0 SFF · PCIe Gen4.0 x8 · ETH · 1x QSFP28 (50G) | [connectx6lxocp3hw](https://networking-docs.nvidia.com/connectx6lxocp3hw) |
| MCX753436MS-HEBB | prototype | 900-9X760-0078-MB1 | MCX753436MS-HEBB | OCP 3.0 TSFF + Socket Direct + Multi-Host · PCIe Gen5.0 x16 (Socket Direct capable) · VPI (IB/ETH) · 2x QSFP112 (200G / NDR200 / HDR) | [connectx7ocp3hw](https://networking-docs.nvidia.com/connectx7ocp3hw) |
| MCX753436MC-HEAB | MP | 900-9X760-0018-MB2 | MCX753436MC-HEAB | OCP 3.0 SFF + Socket Direct + Multi-Host · PCIe Gen5.0 x16 (Socket Direct capable) · VPI (IB/ETH) · 2x QSFP112 (200G / NDR200 / HDR) | [connectx7ocp3hw](https://networking-docs.nvidia.com/connectx7ocp3hw) |
| MCX753436MS-HEAB | MP | 900-9X760-0078-MB0 | MCX753436MS-HEAB | OCP 3.0 SFF + Socket Direct + Multi-Host · PCIe Gen5.0 x16 (Socket Direct capable) · VPI (IB/ETH) · 2x QSFP112 (200G / NDR200 / HDR) | [connectx7ocp3hw](https://networking-docs.nvidia.com/connectx7ocp3hw) |
| MCX75343AMC-NEAC | MP | MCX75343AMC-NEAC | MCX75343AMC-NEAC | OCP 3.0 TSFF + Socket Direct + Multi-Host · PCIe Gen5.0 x16 (Socket Direct capable) · VPI (IB/ETH) · 1x OSFP (400G / NDR) | [connectx7ocp3hw](https://networking-docs.nvidia.com/connectx7ocp3hw) |
| MCX75343AMS-NEAC | MP | MCX75343AMS-NEAC | MCX75343AMS-NEAC | OCP 3.0 TSFF + Socket Direct + Multi-Host · PCIe Gen5.0 x16 (Socket Direct capable) · VPI (IB/ETH) · 1x OSFP (400G / NDR) | [connectx7ocp3hw](https://networking-docs.nvidia.com/connectx7ocp3hw) |
| MCX713434AS-ADAI | prototype | 900-9X7A6-00B3-SI0 | MCX713434AS-ADAI | OCP 3.0 SFF + Socket Direct + Multi-Host · PCIe Gen5.0 x16 (Socket Direct capable) · ETH · 4x SFP56 (25G) | [connectx7ocp3hw](https://networking-docs.nvidia.com/connectx7ocp3hw) |
| MCX623436MS-CDAB | documented | 900-9X658-0076-MB0 | MCX623436MS-CDAB | OCP 3.0 SFF + Socket Direct + Multi-Host · PCIe Gen4.0 x16 (Socket Direct capable) · ETH · 2x QSFP56 (100G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623430MS-CDAB | documented | 900-9X675-0076-MB0 | MCX623430MS-CDAB | OCP 3.0 SFF + Socket Direct + Multi-Host · PCIe Gen4.0 x16 (Socket Direct capable) · ETH · 2x DSFP (100G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623436AC-CDAB | documented | 900-9X658-0086-SB0 | MCX623436AC-CDAB | OCP 3.0 SFF · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623436AN-CDAB | documented | 900-9X658-0056-SB1 | MCX623436AN-CDAB | OCP 3.0 SFF · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623435AC-CDAI | documented | 900-9X658-0046-SI0 | MCX623435AC-CDAI | OCP 3.0 SFF · PCIe Gen4.0 x16 · ETH · 1x QSFP56 (100G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623432AS-ADAB | documented | 900-9X624-0073-SB0 | MCX623432AS-ADAB | OCP 3.0 SFF · PCIe Gen4.0 x16 · ETH · 2x SFP28 (25G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623432AE-ADAB | documented | 900-9X624-0063-SB0 | MCX623432AE-ADAB | OCP 3.0 SFF · PCIe Gen4.0 x16 · ETH · 2x SFP28 (25G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623432AC-GDAB | documented | 900-9X624-0085-SB0 | MCX623432AC-GDAB | OCP 3.0 SFF · PCIe Gen4.0 x16 · ETH · 2x SFP56 (50G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623432AS-GDAI | documented | 900-9X624-0075-SI0 | MCX623432AS-GDAI | OCP 3.0 SFF · PCIe Gen4.0 x16 · ETH · 2x SFP56 (50G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623435AN-CDAB | documented | 900-9X658-0016-SB0 | MCX623435AN-CDAB | OCP 3.0 SFF · PCIe Gen4.0 x16 · ETH · 1x QSFP56 (100G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623435AC-CDAB | documented | 900-9X658-0046-SB0 | MCX623435AC-CDAB | OCP 3.0 SFF · PCIe Gen4.0 x16 · ETH · 1x QSFP56 (100G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623436MN-CDAB | documented | 900-9X658-0056-MB0 | MCX623436MN-CDAB | OCP 3.0 SFF + Socket Direct + Multi-Host · PCIe Gen4.0 x16 (Socket Direct capable) · ETH · 2x QSFP56 (100G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623435AE-CDAB | documented | 900-9X658-0026-SB0 | MCX623435AE-CDAB | OCP 3.0 SFF · PCIe Gen4.0 x16 · ETH · 1x QSFP56 (100G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623435AS-VDAI | documented | 900-9X658-0038-SI0 | MCX623435AS-VDAI | OCP 3.0 SFF · PCIe Gen4.0 x16 · ETH · 1x QSFP56 (200G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623436AE-CDAB | documented | 900-9X658-0066-SB0 | MCX623436AE-CDAB | OCP 3.0 SFF · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623436AS-CDAI | documented | 900-9X658-0076-SI0 | MCX623436AS-CDAI | OCP 3.0 SFF · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623439MC-CDAB | documented | 900-9X675-0046-MB0 | MCX623439MC-CDAB | OCP 3.0 SFF + Socket Direct + Multi-Host · PCIe Gen4.0 x16 (Socket Direct capable) · ETH · 1x QSFP56 (100G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623432AC-ADAB | documented | 900-9X624-0083-SB0 | MCX623432AC-ADAB | OCP 3.0 SFF · PCIe Gen4.0 x16 · ETH · 2x SFP28 (25G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623432AN-ADAB | documented | 900-9X624-0003-SB0 | MCX623432AN-ADAB | OCP 3.0 SFF · PCIe Gen4.0 x16 · ETH · 2x SFP28 (25G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623432AN-GDAB | documented | 900-9X624-0055-SB0 | MCX623432AN-GDAB | OCP 3.0 SFF · PCIe Gen4.0 x16 · ETH · 2x SFP56 (50G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623435AC-VDAB | documented | 900-9X658-0048-SB0 | MCX623435AC-VDAB | OCP 3.0 SFF · PCIe Gen4.0 x16 · ETH · 1x QSFP56 (200G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623435MN-CDAB | documented | 900-9X658-0016-MB0 | MCX623435MN-CDAB | OCP 3.0 SFF + Socket Direct + Multi-Host · PCIe Gen4.0 x16 (Socket Direct capable) · ETH · 1x QSFP56 (100G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623435AN-VDAB | documented | 900-9X658-0018-SB0 | MCX623435AN-VDAB | OCP 3.0 SFF · PCIe Gen4.0 x16 · ETH · 1x QSFP56 (200G) | [connectx6dxocp3hw](https://networking-docs.nvidia.com/connectx6dxocp3hw) |
| MCX623405AC-CDAN | documented | 900-9X671-0046-SN0 | MCX623405AC-CDAN | OCP 2.0 Type 2 · PCIe Gen4.0 x16 · ETH · 1x QSFP56 (100G) | [connectx6dxocp2hw](https://networking-docs.nvidia.com/connectx6dxocp2hw) |
| MCX623405AC-VDAN | documented | MCX623405AC-VDAN | MCX623405AC-VDAN | OCP 2.0 Type 2 · PCIe Gen4.0 x16 · ETH · 1x QSFP56 (200G) | [connectx6dxocp2hw](https://networking-docs.nvidia.com/connectx6dxocp2hw) |
| MCX623405AN-CDAN | documented | 900-9X671-0016-SN0 | MCX623405AN-CDAN | OCP 2.0 Type 2 · PCIe Gen4.0 x16 · ETH · 1x QSFP56 (100G) | [connectx6dxocp2hw](https://networking-docs.nvidia.com/connectx6dxocp2hw) |
| MCX623405AN-VDAN | documented | 900-9X671-0018-SN0 | MCX623405AN-VDAN | OCP 2.0 Type 2 · PCIe Gen4.0 x16 · ETH · 1x QSFP56 (200G) | [connectx6dxocp2hw](https://networking-docs.nvidia.com/connectx6dxocp2hw) |
| MCX653105A-EFAT | documented | 900-9X603-0016-DT0 | MCX653105A-EFAT | PCIe card + Socket Direct · PCIe Gen3 (Socket Direct capable) · VPI (IB/ETH) · 1x QSFP56 (100G / HDR100 / EDR) | [connectx6vpihw](https://networking-docs.nvidia.com/connectx6vpihw) |
| MCX653106A-EFAT | documented | 900-9X603-0056-DT0 | MCX653106A-EFAT | PCIe card + Socket Direct · PCIe Gen3 (Socket Direct capable) · VPI (IB/ETH) · 2x QSFP56 (100G / HDR100 / EDR) | [connectx6vpihw](https://networking-docs.nvidia.com/connectx6vpihw) |
| MCX651105A-EDAT | documented | 900-9X628-0016-ST0 | MCX651105A-EDAT | PCIe card · PCIe Gen4.0 x8 · VPI (IB/ETH) · 1x QSFP56 (100G / HDR100 / EDR) | [connectx6vpihw](https://networking-docs.nvidia.com/connectx6vpihw) |
| MCX653105A-ECAT | documented | 900-9X6AF-0016-ST1 | MCX653105A-ECAT | PCIe card · PCIe Gen3.0/4.0 x16 · VPI (IB/ETH) · 1x QSFP56 (100G / HDR100 / EDR) | [connectx6vpihw](https://networking-docs.nvidia.com/connectx6vpihw) |
| MCX653106A-ECAT | documented | 900-9X6AF-0056-MT1 | MCX653106A-ECAT | PCIe card · PCIe Gen3.0/4.0 x16 · VPI (IB/ETH) · 2x QSFP56 (100G / HDR100 / EDR) | [connectx6vpihw](https://networking-docs.nvidia.com/connectx6vpihw) |
| MCX654106A-HCAT | documented | 900-9X6B4-0058-DT0 | MCX654106A-HCAT | PCIe card + Socket Direct · PCIe Gen3.0/4.0 (Socket Direct capable) · VPI (IB/ETH) · 2x QSFP56 (200G / HDR) | [connectx6vpihw](https://networking-docs.nvidia.com/connectx6vpihw) |
| MCX653105A-HDAL | documented | 900-9X6AF-0018-SS0 | MCX653105A-HDAL | PCIe card · PCIe Gen3.0/4.0 x16 · VPI (IB/ETH) · 1x QSFP56 (200G / HDR) | [connectx6vpihw](https://networking-docs.nvidia.com/connectx6vpihw) |
| MCX653106A-HDAL | documented | 900-9X6AF-0058-SS0 | MCX653106A-HDAL | PCIe card · PCIe Gen3.0/4.0 x16 · VPI (IB/ETH) · 2x QSFP56 (200G / HDR) | [connectx6vpihw](https://networking-docs.nvidia.com/connectx6vpihw) |
| MCX683105AN-HDAT | documented | 900-9X0BC-001H-ST1 | MCX683105AN-HDAT | PCIe card · PCIe Gen4.0 x16 · IB · 1x QSFP (200G / HDR) | [connectx6vpihw](https://networking-docs.nvidia.com/connectx6vpihw) |
| MCX654106A-ECAT | documented | 900-9X6B4-0056-DT0 | MCX654106A-ECAT | PCIe card + Socket Direct · PCIe Gen3.0/4.0 x16 (Socket Direct capable) · VPI (IB/ETH) · 2x QSFP56 (100G / HDR100 / EDR) | [connectx6vpihw](https://networking-docs.nvidia.com/connectx6vpihw) |
| MCX654105A-HCAT | documented | 900-9X6B4-0018-DT2 | MCX654105A-HCAT | PCIe card + Socket Direct · PCIe Gen3.0/4.0 (Socket Direct capable) · VPI (IB/ETH) · 1x QSFP56 (200G / HDR) | [connectx6vpihw](https://networking-docs.nvidia.com/connectx6vpihw) |
| MCX653105A-HDAT | documented | 900-9X6AF-0018-MT2 | MCX653105A-HDAT | PCIe card · PCIe Gen3.0/4.0 x16 · VPI (IB/ETH) · 1x QSFP56 (200G / HDR) | [connectx6vpihw](https://networking-docs.nvidia.com/connectx6vpihw) |
| MCX653106A-HDAT | documented | 900-9X6AF-0058-ST1 | MCX653106A-HDAT | PCIe card · PCIe Gen3.0/4.0 x16 · VPI (IB/ETH) · 2x QSFP56 (200G / HDR) | [connectx6vpihw](https://networking-docs.nvidia.com/connectx6vpihw) |
| MCX614106A-CCAT | documented | 900-9X6B4-0056-DT1 | MCX614106A-CCAT | PCIe card + Socket Direct · PCIe Gen3.0 x16 (Socket Direct capable) · ETH · 2x QSFP56 (100G) | [connectx6enhw](https://networking-docs.nvidia.com/connectx6enhw) |
| MCX614105A-VCAT | documented | 900-9X6B4-0018-DT1 | MCX614105A-VCAT | PCIe card + Socket Direct · PCIe Gen3.0 x16 (Socket Direct capable) · ETH · 1x QSFP56 (200G) | [connectx6enhw](https://networking-docs.nvidia.com/connectx6enhw) |
| MCX614106A-VCAT | documented | 900-9X6B4-0058-DT1 | MCX614106A-VCAT | PCIe card + Socket Direct · PCIe Gen3.0 x16 (Socket Direct capable) · ETH · 2x QSFP56 (200G) | [connectx6enhw](https://networking-docs.nvidia.com/connectx6enhw) |
| MCX613106A-VDAT | documented | 900-9X6AF-0058-MT1 | MCX613106A-VDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (200G) | [connectx6enhw](https://networking-docs.nvidia.com/connectx6enhw) |
| MCX631102AN-ADAT | documented | 900-9X662-0053-ST1 | MCX631102AN-ADAT | PCIe card · PCIe Gen4.0 x8 · ETH · 2x SFP28 (25G) | [connectx6lxhw](https://networking-docs.nvidia.com/connectx6lxhw) |
| MCX631102AC-ADAT | documented | 900-9X662-0083-ST0 | MCX631102AC-ADAT | PCIe card · PCIe Gen4.0 x8 · ETH · 2x SFP28 (25G) | [connectx6lxhw](https://networking-docs.nvidia.com/connectx6lxhw) |
| MCX631102AS-ADAT | documented | 900-9X662-0073-ST0 | MCX631102AS-ADAT | PCIe card · PCIe Gen4.0 x8 · ETH · 2x SFP28 (25G) | [connectx6lxhw](https://networking-docs.nvidia.com/connectx6lxhw) |
| MCX631102AE-ADAT | documented | 900-9X662-0063-ST0 | MCX631102AE-ADAT | PCIe card · PCIe Gen4.0 x8 · ETH · 2x SFP28 (25G) | [connectx6lxhw](https://networking-docs.nvidia.com/connectx6lxhw) |
| MCX631105AE-GDAT | documented | 900-9X601-0025-ST0 | MCX631105AE-GDAT | PCIe card · PCIe Gen4.0 x8 · ETH · 1x QSFP28 (50G) | [connectx6lxhw](https://networking-docs.nvidia.com/connectx6lxhw) |
| MCX631105AN-GDAT | documented | 900-9X601-0015-SQ0 | MCX631105AN-GDAT | PCIe card · PCIe Gen4.0 x8 · ETH · 1x QSFP28 (50G) | [connectx6lxhw](https://networking-docs.nvidia.com/connectx6lxhw) |
| MCX631105AC-GDAT | documented | 900-9X601-0045-ST0 | MCX631105AC-GDAT | PCIe card · PCIe Gen4.0 x8 · ETH · 1x QSFP28 (50G) | [connectx6lxhw](https://networking-docs.nvidia.com/connectx6lxhw) |
| MCX75310AAS-NEAT | MP | 900-9X766-003N-SQ0 | MCX75310AAS-NEAT | PCIe HHHL · PCIe Gen4.0/5.0 x16 · VPI (IB/ETH) · 1x OSFP (400G / NDR) | [connectx7hw](https://networking-docs.nvidia.com/connectx7hw) |
| MCX75310AAC-NEAT | MP | 900-9X766-003N-SR0 | MCX75310AAC-NEAT | PCIe HHHL · PCIe Gen4.0/5.0 x16 · VPI (IB/ETH) · 1x OSFP (400G / NDR) | [connectx7hw](https://networking-docs.nvidia.com/connectx7hw) |
| MCX75310AAS-HEAT | MP | 900-9X766-003N-ST0 | MCX75310AAS-HEAT | PCIe HHHL · PCIe Gen4.0/5.0 x16 · VPI (IB/ETH) · 1x OSFP (200G / NDR200) | [connectx7hw](https://networking-docs.nvidia.com/connectx7hw) |
| MCX713104AC-ADAT | MP | 900-9X7AO-00C3-STZ | MCX713104AC-ADAT | PCIe HHHL · PCIe Gen4.0 x16 · ETH · 4x SFP56 (50G / 25G) | [connectx7hw](https://networking-docs.nvidia.com/connectx7hw) |
| MCX713104AS-ADAT | MP | 900-9X7AO-0003-ST0 | MCX713104AS-ADAT | PCIe HHHL · PCIe Gen4.0 x16 · ETH · 4x SFP56 (50G / 25G) | [connectx7hw](https://networking-docs.nvidia.com/connectx7hw) |
| MCX713114TC-GEAT | MP | 900-9X7AH-004N-CT0 | MCX713114TC-GEAT | PCIe FHHL · PCIe Gen4.0 x16 · ETH · 4x SFP56 (50G / 25G) | [connectx7hw](https://networking-docs.nvidia.com/connectx7hw) |
| MCX715105AS-WEAT | MP | 900-9X7AH-0039-STZ | MCX715105AS-WEAT | PCIe HHHL + Socket Direct · PCIe Gen4.0/5.0 x16 (Socket Direct capable) · VPI (IB/ETH) · 1x QSFP112 (400G / NDR) | [connectx7hw](https://networking-docs.nvidia.com/connectx7hw) |
| MCX755106AS-HEAT | MP | 900-9X7AH-0078-DTZ | MCX755106AS-HEAT | PCIe HHHL + Socket Direct · PCIe Gen4.0/5.0 x16 (Socket Direct capable) · VPI (IB/ETH) · 2x QSFP112 (200G / NDR200) | [connectx7hw](https://networking-docs.nvidia.com/connectx7hw) |
| MCX755106AC-HEAT | MP | 900-9X7AH-0079-DTZ | MCX755106AC-HEAT | PCIe HHHL + Socket Direct · PCIe Gen4.0/5.0 x16 (Socket Direct capable) · VPI (IB/ETH) · 2x QSFP112 (200G / NDR200) | [connectx7hw](https://networking-docs.nvidia.com/connectx7hw) |
| MCX713106AC-VEAT | end_of_life | 900-9X7AH-0088-ST0 | MCX713106AC-VEAT | PCIe HHHL · PCIe Gen4.0/5.0 x16 · ETH · 2x QSFP112 (200G) | [connectx7hw](https://networking-docs.nvidia.com/connectx7hw) |
| MCX713106AS-VEAT | end_of_life | 900-9X7AH-0078-ST0 | MCX713106AS-VEAT | PCIe HHHL · PCIe Gen4.0/5.0 x16 · ETH · 2x QSFP112 (200G) | [connectx7hw](https://networking-docs.nvidia.com/connectx7hw) |
| MCX75510AAS-NEAT | end_of_life | 900-9X721-003N-DT0 | MCX75510AAS-NEAT | PCIe HHHL · PCIe Gen4.0/5.0 x16 · IB · 1x OSFP (400G / NDR) | [connectx7hw](https://networking-docs.nvidia.com/connectx7hw) |
| MCX713105AS-WEAT | end_of_life | 900-9X7AH-0039-ST1 | MCX713105AS-WEAT | PCIe HHHL · PCIe Gen4.0/5.0 x16 · ETH · 1x QSFP112 (400G) | [connectx7hw](https://networking-docs.nvidia.com/connectx7hw) |
| MCX75510AAS-HEAT | end_of_life | 900-9X721-003N-DT1 | MCX75510AAS-HEAT | PCIe HHHL · PCIe Gen4.0/5.0 x16 · IB · 1x OSFP (200G / NDR200) | [connectx7hw](https://networking-docs.nvidia.com/connectx7hw) |
| MCX713106AS-CEAT | end_of_life | 900-9X7AH-0076-ST0 | MCX713106AS-CEAT | PCIe HHHL · PCIe Gen4.0/5.0 x16 · ETH · 2x QSFP112 (100G) | [connectx7hw](https://networking-docs.nvidia.com/connectx7hw) |
| MCX713106AC-CEAT | end_of_life | 900-9X7AH-0086-SQ0 | MCX713106AC-CEAT | PCIe HHHL · PCIe Gen4.0/5.0 x16 · ETH · 2x QSFP112 (100G) | [connectx7hw](https://networking-docs.nvidia.com/connectx7hw) |
| MCX713114GC-GEAT | end_of_life | 900-9X7AH-004N-GT0 | MCX713114GC-GEAT | PCIe FHHL · PCIe Gen4.0 x16 · ETH · 4x SFP56 (50G / 25G) | [connectx7hw](https://networking-docs.nvidia.com/connectx7hw) |
| MCX623106AC-CDAT | documented | 900-9X6AG-0086-ST0 | MCX623106AC-CDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G / 50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623106AN-CDAT | documented | 900-9X6AG-0056-ST1 | MCX623106AN-CDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G / 50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623106AS-CDAT | documented | 900-9X6AG-0076-ST0 | MCX623106AS-CDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G / 50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX621202AS-ADAT | documented | MCX621202AS-ADAT | MCX621202AS-ADAT | PCIe card · PCIe Gen4.0 x8 · ETH · 2x SFP28 (25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX621202AC-ADAT | documented | MCX621202AC-ADAT | MCX621202AC-ADAT | PCIe card · PCIe Gen4.0 x8 · ETH · 2x SFP28 (25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623105AN-VDAT | documented | MCX623105AN-VDAT | MCX623105AN-VDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 1x QSFP56 (200G / 100G / 50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623102AS-ADAT | documented | MCX623102AS-ADAT | MCX623102AS-ADAT | PCIe card · PCIe Gen4.0 x16 · ETH · 2x SFP28 (25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX621102AN-ADAT | documented | MCX621102AN-ADAT | MCX621102AN-ADAT | PCIe card · PCIe Gen4.0 x8 · ETH · 2x SFP28 (25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX621102AC-ADAT | documented | MCX621102AC-ADAT | MCX621102AC-ADAT | PCIe card · PCIe Gen4.0 x8 · ETH · 2x SFP28 (25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623102AC-ADAT | documented | MCX623102AC-ADAT | MCX623102AC-ADAT | PCIe card · PCIe Gen4.0 x16 · ETH · 2x SFP28 (25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623102AN-ADAT | documented | MCX623102AN-ADAT | MCX623102AN-ADAT | PCIe card · PCIe Gen4.0 x16 · ETH · 2x SFP28 (25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX621102AE-ADAT | documented | MCX621102AE-ADAT | MCX621102AE-ADAT | PCIe card · PCIe Gen4.0 x8 · ETH · 2x SFP28 (25G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623102AC-GDAT | documented | MCX623102AC-GDAT | MCX623102AC-GDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 2x SFP56 (50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623102AN-GDAT | documented | MCX623102AN-GDAT | MCX623102AN-GDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 2x SFP56 (50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623102AE-GDAT | documented | MCX623102AE-GDAT | MCX623102AE-GDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 2x SFP56 (50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623102AS-GDAT | documented | MCX623102AS-GDAT | MCX623102AS-GDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 2x SFP56 (50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623105AN-CDAT | documented | MCX623105AN-CDAT | MCX623105AN-CDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 1x QSFP56 (100G / 50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623106PC-CDAT | documented | MCX623106PC-CDAT | MCX623106PC-CDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G / 50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623105AC-CDAT | documented | MCX623105AC-CDAT | MCX623105AC-CDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 1x QSFP56 (100G / 50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623105AE-CDAT | documented | MCX623105AE-CDAT | MCX623105AE-CDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 1x QSFP56 (100G / 50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623106AE-CDAT | documented | MCX623106AE-CDAT | MCX623106AE-CDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G / 50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623109AC-CDAT | documented | MCX623109AC-CDAT | MCX623109AC-CDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 1x DSFP (100G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623109AN-CDAT | documented | MCX623109AN-CDAT | MCX623109AN-CDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 1x DSFP (100G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623106GC-CDAT | documented | MCX623106GC-CDAT | MCX623106GC-CDAT | PCIe FHHL · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G / 50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623106TC-CDAT | documented | MCX623106TC-CDAT | MCX623106TC-CDAT | PCIe FHHL · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G / 50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623106GN-CDAT | documented | MCX623106GN-CDAT | MCX623106GN-CDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G / 50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623106PE-CDAT | documented | MCX623106PE-CDAT | MCX623106PE-CDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623106PN-CDAT | documented | MCX623106PN-CDAT | MCX623106PN-CDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G / 50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623106TN-CDAT | documented | MCX623106TN-CDAT | MCX623106TN-CDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 2x QSFP56 (100G / 50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623105AE-VDAT | documented | MCX623105AE-VDAT | MCX623105AE-VDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 1x QSFP56 (200G / 100G / 50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623105AS-VDAT | documented | MCX623105AS-VDAT | MCX623105AS-VDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 1x QSFP56 (200G / 100G / 50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| MCX623105AC-VDAT | documented | MCX623105AC-VDAT | MCX623105AC-VDAT | PCIe card · PCIe Gen4.0 x16 · ETH · 1x QSFP56 (200G / 100G / 50G / 25G / 10G / 1G) | [connectx6dxhw](https://networking-docs.nvidia.com/connectx6dxhw) |
| 930-9XAX6-0025-000 | documented | 930-9XAX6-0025-000 | — | NVIDIA SocketDirect Auxiliary Kit for Additional PCIe Gen6x16 Connection, 250mm MCIO Harn… | [connectx9hw](https://networking-docs.nvidia.com/connectx9hw) |
| 930-9XCBL-000A-000 | documented | 930-9XCBL-000A-000 | — | NVIDIA SuperNIC 200mm Cable Extender for Low-Speed Signals Over 30p Debug Connector; also… | [connectx9hw](https://networking-docs.nvidia.com/connectx9hw) |

### UFM appliances — 1
| Model | Status | NVIDIA OPN | Legacy OPN | Key data | Source |
|---|---|---|---|---|---|
| MUA950 (UFM-SDN Gen 2.0) | documented | 920-9B020-00F7-0D5, 920-9B020-09F7-0D0, 920-9B020-00F7-0D6, 920-9B020-00F7-0D1, 920-9B020-00F7-0D2, 920-9B020-00F7-0D3, 920-9B020-00F7-0D4 | MUA9402E-2SF-100 / MUA9402E-2SF-1K / MUA9402E-2SF-250 / MUA9402E-2SF-2K / MUA9402E-2SF-4K / MUA9402E-2SF-500 / MUA9402E-2SF-HA | 2x QSFP28 (EDR 100Gb/s) | [ufmsdn20apphw](https://networking-docs.nvidia.com/ufmsdn20apphw) |

## Removed
No product disappeared from NVIDIA documentation. The following family-level records were replaced by per-SKU / per-model records (rule: family records only where a manual has no ordering table); their OPNs are all carried by the new records:

- `QM9700 family` (InfiniBand switches, routers, gateways, long-haul, modular, 0 OPNs) — https://networking-docs.nvidia.com/switches#nvidiatab-hw-documentation
- `BlueField-3 DPU` (BlueField DPUs / controllers / accessories, 10 OPNs) — https://networking-docs.nvidia.com/bf3dpu
- `BlueField-3 SuperNIC` (SuperNICs, 8 OPNs) — https://networking-docs.nvidia.com/bf3dpu
- `ConnectX-7` (ConnectX adapters, 17 OPNs) — https://networking-docs.nvidia.com/connectx7hw
- `ConnectX-6` (ConnectX adapters, 0 OPNs) — https://networking-docs.nvidia.com/adapters
- `ConnectX-6 Dx` (ConnectX adapters, 0 OPNs) — https://networking-docs.nvidia.com/adapters
- `ConnectX-6 Lx` (ConnectX adapters, 0 OPNs) — https://networking-docs.nvidia.com/adapters

## Changed
Status and part-number changes (from the manuals' ordering tables):

- **SN5610** (Ethernet switches): `status`: documented -> pre_release
- **SN5600D** (Ethernet switches): `status`: documented -> pre_release
- **SN5400** (Ethernet switches): `status`: documented -> pre_release
- **SN4600C** (Ethernet switches): `status`: documented -> MP
- **SN4700** (Ethernet switches): `status`: documented -> MP
- **SN3420** (Ethernet switches): `legacy_opn`: MSN3420-CB2FC / MSN3420-CB2RC -> MSN3420-CB2FC / MSN3420-CB2RC / MSN3420-CB2FO / MSN3420-CB2F / MSN3420-CB2RO / MSN3420-CB2R; `part_numbers`: ["920-9N213-00F7-0C0", "920-9N213-00R7-0C0"] -> ["920-9N213-00F7-0C0", "920-9N213-00R7-0C0", "920-9N213-00F7-0N0", "920-9N213-00F7-0X0", "920-9N213-00R7-0N0", "920-9N213-00R7-0X0"]; `status`: documented -> MP
- **SN2201** (Ethernet switches): `status`: documented -> MP
- **SN4600** (Ethernet switches): `connectors`: 64x QSFP28 100GbE -> 64x QSFP56; `description`: Spectrum-3 SN4000 2U 100GbE Ethernet switch: 64x QSFP28 100GbE -> Spectrum-3 SN4000 2U 200GbE Ethernet switch: 64x QSFP56 (EOL SKUs MSN4600-VS2FC / MSN4600-VS2RC); `legacy_opn`: MSN4600-CS2FC / MSN4600-CS2RC -> MSN4600-VS2FC / MSN4600-VS2RC; `module_interfaces`: [{"interface_type": "QSFP28", "count": 64, "speed": "100GbE", "pluggable": true, "role": null, "applies_to": null}] -> [{"interface_type": "QSFP56", "count": 64, "speed": "200GbE", "pluggable": true, "role": null, "applies_to": null}]; `part_numbers`: ["920-9N302-00F7-0C2", "920-9N302-00R7-0C0"] -> ["920-9N302-00FA-0C0", "920-9N302-00RA-0C0"]; `port_counts`: {"100G": 64} -> {"200G": 64, "100G": 128}; `speed`: 100GbE -> 200GbE; `status`: documented -> end_of_life; `throughput`: 6.4 Tb/s class -> 25.6 Tb/s
- **SN4700D** (Ethernet switches): `status`: documented -> MP
- **Q3200-RA** (InfiniBand switches, routers, gateways, long-haul, modular): `source_url`: https://networking-docs.nvidia.com/switches#nvidiatab-hw-documentation -> https://networking-docs.nvidia.com/xdrswitcheshw; `status`: documented -> pre_release
- **Q3300-LD** (InfiniBand switches, routers, gateways, long-haul, modular): `status`: documented -> engineering_sample
- **Q3400-RA** (InfiniBand switches, routers, gateways, long-haul, modular): `source_url`: https://networking-docs.nvidia.com/switches#nvidiatab-hw-documentation -> https://networking-docs.nvidia.com/xdrswitcheshw; `status`: documented -> pre_release
- **Q3401-RD** (InfiniBand switches, routers, gateways, long-haul, modular): `source_url`: https://networking-docs.nvidia.com/switches#nvidiatab-hw-documentation -> https://networking-docs.nvidia.com/xdrswitcheshw; `status`: documented -> pre_release
- **Q3450-LD** (InfiniBand switches, routers, gateways, long-haul, modular): `source_url`: https://networking-docs.nvidia.com/switches#nvidiatab-hw-documentation -> https://networking-docs.nvidia.com/xdrswitcheshw; `status`: documented -> pre_release
- **Skyway-3** (InfiniBand switches, routers, gateways, long-haul, modular): `legacy_opn`: null -> MGA400-XS2
- **Q3450-LD** (Silicon Photonics): `status`: documented -> pre_release
- **BlueField-4 DPU** (BlueField DPUs / controllers / accessories): `status`: documented -> prototype
- **BlueField-3 DPU Controller (B3220SH E-Series)** (BlueField DPUs / controllers / accessories): `status`: documented -> MP
- **ConnectX-9 SuperNIC** (SuperNICs): `part_numbers`: ["900-9X91E-00EB-ST0", "900-9X91Q-00CN-ST0", "900-9X91E-00EB-DT0", "900-9X91E-00QB-ST0", "900-9X91Q-00RN-ST0", "900-9X91Q-00RV-ST0", "900-9… -> ["900-9X91E-00EB-ST0", "900-9X91Q-00CN-ST0", "900-9X91E-00EB-DT0", "900-9X91E-00QB-ST0", "900-9X91Q-00RN-ST0", "900-9X91Q-00RV-ST0", "900-9…; `status`: documented -> MP
- **ConnectX-8 SuperNIC** (SuperNICs): `part_numbers`: ["900-9X81E-00EX-ST0", "900-9X81Q-00CN-ST0", "900-9X81E-00EX-DT0", "900-9X81E-00EX-SL0"] -> ["900-9X81E-00EX-ST0", "900-9X81Q-00CN-ST0", "900-9X81E-00EX-DT0", "900-9X81E-00EX-SL0", "900-9X85E-00EX-MJ0", "900-9X85E-00EX-MP0"]; `status`: documented -> MP
- **C8180** (ConnectX adapters): `part_numbers`: ["900-9X81E-00EX-ST0", "900-9X81E-00EX-DT0"] -> ["900-9X81E-00EX-ST0", "900-9X81E-00EX-DT0", "900-9X81E-00EX-SL0"]
- **C8240** (ConnectX adapters): `status`: active -> MP
- **MCX516A-CCAT** (ConnectX adapters): `module_interfaces`: [{"interface_type": "QSFP28", "count": 2, "speed": "up to 100GbE per port / EDR InfiniBand", "pluggable": true, "role": null, "applies_to":… -> [{"interface_type": "QSFP28", "count": 2, "speed": "100G", "pluggable": true, "role": null, "applies_to": null}]; `speed`: up to 100GbE per port / EDR InfiniBand -> 100G
- **MCX455A-ECAT** (ConnectX adapters): `module_interfaces`: [{"interface_type": "QSFP28", "count": null, "speed": "100GbE / EDR InfiniBand class", "pluggable": null, "role": null, "applies_to": "MCX4… -> [{"interface_type": "QSFP28", "count": 1, "speed": "100G / EDR", "pluggable": true, "role": null, "applies_to": null}]; `speed`: 100GbE / EDR InfiniBand class -> 100G / EDR
- **MCX4121A-ACAT** (ConnectX adapters): `module_interfaces`: [{"interface_type": "SFP28", "count": 2, "speed": "up to 25GbE per port", "pluggable": true, "role": null, "applies_to": "MCX4121A-ACAT"}] -> [{"interface_type": "SFP28", "count": 2, "speed": "25G", "pluggable": true, "role": null, "applies_to": null}]; `speed`: up to 25GbE per port -> 25G
- **MUA970** (UFM appliances): `module_interfaces`: (new field) -> [{"interface_type": "OSFP", "count": 2, "speed": "400Gb/s XDR-capable (NDR profile)", "pluggable": true, "role": "2x ConnectX-8 single-port…
- **MUA970D** (UFM appliances): `module_interfaces`: (new field) -> [{"interface_type": "OSFP", "count": null, "speed": "400Gb/s", "pluggable": true, "role": "ConnectX-8", "applies_to": null}]
- **MUA9652H-2SF** (UFM appliances): `module_interfaces`: (new field) -> [{"interface_type": "QSFP56", "count": 4, "speed": "HDR 200Gb/s", "pluggable": true, "role": "2x ConnectX-6 VPI dual-port", "applies_to": n…
- **MUA960** (UFM appliances): `module_interfaces`: (new field) -> [{"interface_type": "QSFP56", "count": 2, "speed": "HDR 200Gb/s", "pluggable": true, "role": "ConnectX-6 HDR", "applies_to": null}]
- **MUA960B** (UFM appliances): `module_interfaces`: (new field) -> [{"interface_type": "OSFP", "count": 2, "speed": "NDR 400Gb/s", "pluggable": true, "role": "2x ConnectX-7 single-port", "applies_to": null}]
- **MUA950** (UFM appliances): `module_interfaces`: (new field) -> [{"interface_type": "QSFP56", "count": 2, "speed": "HDR 200Gb/s", "pluggable": true, "role": "ConnectX-6 HDR dual-port", "applies_to": null…
- **MUA975** (UFM appliances): `module_interfaces`: (new field) -> [{"interface_type": "OSFP", "count": 2, "speed": "400Gb/s", "pluggable": true, "role": "2x ConnectX-8 single-port", "applies_to": null}]
- **MAM1Q00A-QSA** (LinkX): `category`: Adapter -> Accessory
- **MAM1Q00A-QSA28** (LinkX): `category`: Adapter -> Accessory
- **MFP7E10-Nxxx** (LinkX): `category`: Fiber -> Accessory
- **MFP7E20-Nxxx** (LinkX): `category`: Fiber -> Accessory
- **MFP7E30-Nxxx** (LinkX): `category`: Fiber -> Accessory
- **MFP7E40-Nxxx** (LinkX): `category`: Fiber -> Accessory

LinkX per-length legacy OPNs backfilled into `legacy_opn` (from each product's ordering table): MCP1600-E0xxEyy: +9; MFP7E10-Nxxx: +11; MFP7E20-Nxxx: +8; MFP7E30-Nxxx: +14; MFS1S00-HxxxV: +18; MCP7Y60-Hxxx: +3; MCP7Y70-Hxxx: +5; MCP1660-W0xxEyy: +6; MCP7H60-W0xxRyy: +5; MCP7F60-W0xxRyy: +5; MCP1650-H0xxEyy: +10; MCP7H50-H0xxRyy: +8; MFS1S50-H0xxV: +6; MFS1S90-H0xxE: +6; MCP7F00-A0xxRyyz: +9; MCP7H00-G0xxxxxxx: +8; MCP2M00-A0xxEyyz: +10; MFA2P10-AXXX: +9.

New schema v11 fields filled on existing records (not product changes): sku_lifecycle ×34, family ×5, form_factor ×11, host_interface ×11, protocols ×11, description (adapters, also-documented-in note) ×3, interface_type ×3, LinkX legacy_opn (per-length OPNs appended) ×18. LinkX accessories (QSA adapters `MAM1Q00A-QSA`, `MAM1Q00A-QSA28`; fibers `MFP7E10/20/30/40-Nxxx`) now use category `Accessory` (was `Adapter` / `Fiber`).

## Coverage gaps

- None for hardware manuals: all 131 hardware manuals linked from the index pages were downloaded and each has ≥1 record; every NVIDIA SKU / legacy OPN in their ordering tables is in the JSON.
- CS8500 (cs8500sysum), CS7500 and CS7520 (cs7500edr, cs7520edr): the manuals have no system ordering table, so the chassis are family-level records; CS75x0 replacement-part OPNs (leaf/spine blades, management module as records; PSU, fans, blanks, kits as `replacement_parts`) are recorded.
- Adapter form factor: 90 ConnectX-4/5/6 PCIe SKUs are recorded as "PCIe card" because their ordering tables do not state the bracket height class (HHHL/FHHL); host interface, ports and speeds are recorded.
- Not refreshed this run: LinkX detailed attribute records (reach, medium, fabric) were not re-compared field by field; `port_interface_compatibility` (accepted modules) was not created for the backfilled EoL switches; UFM `MUA970D` OSFP port count is not stated in its manual.
- Index page https://www.nvidia.com/en-us/networking/products/silicon-photonics/ links no hardware manuals; its products stay mapped to the Q3xxx manual and the product page.

## Questions for you

- UFM software manuals linked from the UFM appliances page (ufmxdrenterpriseappsw, ufmxdrdcenterpriseappsw, ufmcyberai, ufmxdrcyberaiappsw, ufmenterpriseappliancesw, ufmsdnappswum, ufmsdnappcli, ufmsdn25apphw) are not hardware manuals and are not inventoried. Should they be tracked?
- Accessory OPNs (adapter auxiliary kits `930-9XAX6-0025-000`, cable extender `930-9XCBL-000A-000`, BlueField-2 accessory kits) and CS75x0 field-replaceable parts are now in the inventory. Keep them, or move them to a separate accessories list?
- The UFM-SDN Gen 2.0 manual labels its SKUs (MUA9402E-2SF-*) as model "MUA950", the same model name as the Gen 2.5 appliance; it is stored as `MUA950 (UFM-SDN Gen 2.0)`. OK?

---
Generated from `data/nvidia-interconnects.json` (schema v11, snapshot 2026-12-06) in https://github.com/pi4-dev/nvidia-networking — report page: https://pi4-dev.github.io/nvidia-networking/
