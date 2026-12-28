# NVIDIA networking hardware inventory: change report 2026-12-28

**1 part number added (backfill), 0 products added, 0 removed, 9 records changed.** Everything here corrects our own data for nine end-of-life BlueField-2 cards. Nothing is new on the NVIDIA site: the manual page dates from June 2024.

Effect: still 439 products, 248 of them retired. No status changed. Schema stays v11.

Run: 9 index pages, 140 manual links (133 hardware manuals and 7 UFM software manuals, the same number as on 2026-12-25), and all their subpages.

## Added

| Product | Status | Legacy OPN | NVIDIA OPN | Source |
|---|---|---|---|---|
| BlueField-2 DPU MBF2M516A-EENOT (existing record, part number backfill) | end_of_life | `MBF2M516A-EENOT` | `900-9D219-0056-ST` | [bluefield2vpihw](https://networking-docs.nvidia.com/bluefield2vpihw) |

NVIDIA's ordering table prints this SKU without a final digit (similar cards end in `ST0`, `ST2` or `ST3`). It is recorded exactly as printed. **Check it with NVIDIA before ordering or searching by it.** Until now the record repeated the legacy OPN instead. The 2026-12-11 report mentioned the SKU, but it was never recorded, so the 2026-12-25 statement that every ordering-table part number was recorded was wrong.

## Removed

None.

## Changed

All nine cards are in the [BlueField-2 InfiniBand/Ethernet DPU manual](https://networking-docs.nvidia.com/bluefield2vpihw), under "Legacy (EOL) Ordering Part Numbers".

### Form factor: `PCIe HHHL -> PCIe FHHL` (9 records)

Source: [specifications](https://networking-docs.nvidia.com/bluefield2vpihw/specifications) and [hardware installation](https://networking-docs.nvidia.com/bluefield2vpihw/hardware-installation). Both list these cards as FHHL.

| Model / Legacy OPN | NVIDIA OPN |
|---|---|
| MBF2H516A-EEEOT | `900-9D219-0066-ST3` |
| MBF2H516A-EENOT | `900-9D219-0056-SQ0` |
| MBF2H516C-EECOT | `900-9D208-0086-ST1` |
| MBF2H516C-EESOT | `900-9D208-0076-ST2` |
| MBF2M516A-EECOT | `900-9D219-0086-ST0` |
| MBF2M516A-EEEOT | `900-9D219-0066-ST0` |
| MBF2M516A-EENOT | `900-9D219-0056-ST` |
| MBF2M516C-EECOT | `900-9D208-0086-ST4` |
| MBF2M516C-EESOT | `900-9D208-0076-ST6` |

### Memory in the description (5 records)

NVIDIA's table prints the memory values of the E-series cards one column too far left, and we had copied them that way.

| Models | External power | DDR memory | eMMC memory |
|---|---|---|---|
| MBF2M516A-EECOT, MBF2M516A-EEEOT, MBF2M516A-EENOT | `16GB -> not stated` | `64GB -> 16GB` | `not stated -> 64GB` |
| MBF2M516C-EECOT, MBF2M516C-EESOT | `16GB -> not stated` | `128GB -> 16GB` | `✓ -> 128GB` |

### Other fields of MBF2M516A-EENOT

- `part_numbers`: `MBF2M516A-EENOT -> 900-9D219-0056-ST`
- `sku_lifecycle`: `none -> 900-9D219-0056-ST: end_of_life`

## Coverage gaps

- **MCA7J60-Nxxx**: unchanged. The LinkX index still links it to the MMA4Z00-NS-T manual, so the record has no OPNs.
- **Part numbers mentioned only outside ordering tables, not recorded** (unchanged): `900-9D3L6-00CN-SA0`, `MCX542A-ACAN`, `MCX623439MN-CDAB`, `MCX753436AS-HEAB`, `MBF2H516A-EECOT`, `MEB000386`, `930-9DPWR-B400-000`, and BlueField-2 OPNs that appear only in revision histories (`MBF2H515B-VEEOT`, `MBF2H515B-VENOT`, `MBF2H522C-AECOT`, `MBF2H522C-AESOT`, `MBS2M512C-AECOT`, `MBS2M512C-AESOT`, `MBF2M516H-EECOT`).
- **No published lifecycle** (unchanged): 55 hardware records stay `documented`.
- **Not refreshed**: LinkX detail attributes (reach, medium, fabric) were not re-compared field by field. Form factors were checked against the specifications pages only for this manual.

Switch and appliance FRUs and the UFM software manuals are left out by the owner's decision of 2026-12-22.

---
Generated for `data/nvidia-interconnects.json` (schema v11, snapshot 2026-12-28) in https://github.com/pi4-dev/nvidia-networking. Report page: https://pi4-dev.github.io/nvidia-networking/
