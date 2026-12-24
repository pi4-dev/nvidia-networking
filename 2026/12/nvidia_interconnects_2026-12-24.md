# NVIDIA networking hardware inventory: change report 2026-12-24

**0 added, 0 removed, 4 changed.** All four changes correct our own data (backfill); they are not news on the NVIDIA site. The ConnectX-6 Dx OCP 2.0 manual lists its four cards under "Legacy (EOL) Ordering Part Numbers". The table has no lifecycle column and the title is bold text, not a heading, so the 2026-12-22 correction missed it. The cards were recorded as `documented`, which counts as current. They are now `end_of_life`.

Effect: retired hardware records go from 212 to 216, and current ones from 130 to 126. The four cards are now hidden by default on the report page. Part numbers did not change. Schema stays v11.

Run: 9 index pages, the same 140 links as on 2026-12-22 (133 hardware manuals and 7 UFM software manuals), and all their subpages.

## Added

None.

## Removed

None.

## Changed

### ConnectX-6 Dx, OCP 2.0: [connectx6dxocp2hw](https://networking-docs.nvidia.com/connectx6dxocp2hw) (4 records, backfill)

| Model / Legacy OPN | NVIDIA OPN | Card | status |
|---|---|---|---|
| MCX623405AC-CDAN | `900-9X671-0046-SN0` | 100GbE, 1x QSFP56, crypto and secure boot | `documented -> end_of_life` |
| MCX623405AC-VDAN | N/A in the manual | 200GbE, 1x QSFP56, crypto and secure boot | `documented -> end_of_life` |
| MCX623405AN-CDAN | `900-9X671-0016-SN0` | 100GbE, 1x QSFP56, no crypto | `documented -> end_of_life` |
| MCX623405AN-VDAN | `900-9X671-0018-SN0` | 200GbE, 1x QSFP56, no crypto | `documented -> end_of_life` |

The matching `sku_lifecycle` entries change the same way. MCX623405AC-VDAN has none, because the manual gives no NVIDIA SKU for it.

## NVIDIA pages updated since the last run, no inventory change

- [Q3xxx XDR switch manual](https://networking-docs.nvidia.com/xdrswitcheshw) (landing page, updated 2026-12-23): SKUs and lifecycles match the inventory.
- [SN6000 liquid cooling specifications](https://networking-docs.nvidia.com/sn6000hw/liquid-cooling-specifications) (2026-12-23): coolant, flow and pressure data, which the inventory does not record.
- [BlueField-4 supported servers](https://networking-docs.nvidia.com/bf4dpu/supported-servers-and-power-cords) (2026-12-23): server compatibility list, which the inventory does not record.

## Coverage gaps

- **MCA7J60-Nxxx**: unchanged. The LinkX index still links it to the MMA4Z00-NS-T manual, so the record has no OPNs.
- **Part numbers mentioned only outside ordering tables, not recorded** (unchanged): `900-9D3L6-00CN-SA0`, `MCX542A-ACAN`, `MCX623439MN-CDAB`, `MCX753436AS-HEAB`, `MBF2H516A-EECOT`, `MEB000386`, `930-9DPWR-B400-000`, and BlueField-2 OPNs that appear only in revision histories (`MBF2H515B-VEEOT`, `MBF2H515B-VENOT`, `MBF2H522C-AECOT`, `MBF2H522C-AESOT`, `MBS2M512C-AECOT`, `MBS2M512C-AESOT`, `MBF2M516H-EECOT`).
- **No published lifecycle**: 55 hardware records stay `documented`. Their manuals give neither a lifecycle nor an EoL title for them.
- **Not refreshed**: LinkX detail attributes (reach, medium, fabric) were not re-compared field by field. No LinkX manual page with an update date is newer than the last run.

Switch and appliance FRUs and the UFM software manuals are left out by the owner's decision of 2026-12-22.

---
Generated for `data/nvidia-interconnects.json` (schema v11, snapshot 2026-12-24) in https://github.com/pi4-dev/nvidia-networking. Report page: https://pi4-dev.github.io/nvidia-networking/
