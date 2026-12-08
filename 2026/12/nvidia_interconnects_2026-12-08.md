# NVIDIA networking hardware inventory — change report 2026-12-08

This run re-read the nine index pages (139 links: 132 hardware manuals and 7 UFM software manuals, unchanged since 2026-12-07) and 782 manual pages (ordering, introduction, specification, kit, replacement-part and revision-history pages). **3 records added (backfill), 0 removed, 1 record changed.** The change is a lifecycle update on the BlueField-4 manual, whose landing page was updated on 2026-12-07 after the previous run. Schema stays v11.

## Added (backfill)

These accessory kits are published in the "Accessories Kit" ordering tables ("should be ordered separately") but were missing from the inventory. They are not new on the NVIDIA site.

| Section | Model | Status | NVIDIA OPN | Legacy OPN | Key data | Source |
|---|---|---|---|---|---|---|
| DPU accessory | MBF20-DKIT | documented | — | MBF20-DKIT | BlueField-2 debug kit: USB 2.0 Type-A to Mini USB Type-B cable + 30-pin shrouded-connector cable; for MBF2H516A/MBF2M516A (-CE*/-EE*), earlier BF2500 controllers | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) (also bluefield2vpihw, bf2endpucontroller) |
| DPU accessory | MBF25-DKIT | documented | — | MBF25-DKIT | BlueField-2 debug kit: 4-pin USB to USB Type-A cable + 30-pin shrouded-connector cable; for MBF2M355A, MBF2H332A and other BlueField-2 VPI DPUs | [bluefield2hw](https://networking-docs.nvidia.com/bluefield2hw) (also bluefield2vpihw) |
| DPU accessory | MBF35-DKIT | documented | — | MBF35-DKIT | BlueField debug kit: 4-pin USB to USB Type-A cable + 20-pin shrouded connector to USB Type-A cable; for BlueField-3 DPUs/SuperNICs/controllers and BlueField-2 FHHL OPNs with on-board BMC | [bf3dpu](https://networking-docs.nvidia.com/bf3dpu) (also bf3controllerhw, bluefield2hw) |

## Removed

None.

## Changed

| Record | Field | Old -> New | Source |
|---|---|---|---|
| BlueField-4 DPU (B4240, B4240L) | status | `prototype` -> `MP` | [bf4dpu](https://networking-docs.nvidia.com/bf4dpu) |
| BlueField-4 DPU | sku_lifecycle `900-9D4B4-00CW-AA0` (B4240, dual-slot FH3/4L, air-cooled) | `prototype` -> `MP` (Mass Production) | same |
| BlueField-4 DPU | sku_lifecycle `900-9D4B4-00CW-SA0` (B4240L, single-slot FHFL, liquid-cooled) | `prototype` -> `MP` (Mass Production) | same |
| BlueField-4 DPU | description | "… lifecycle Prototype" -> "… lifecycle Mass Production" | same |

The B4240 and B4240L keep their port data (2x QSFP112, 400GbE default / NDR IB, PCIe Gen6 x16). The bf4dpu revision history lists "Nov. 2026: First public release of the document".

## Coverage gaps

- **MCA7J60-Nxxx**: the LinkX index still links it to the MMA4Z00-NS-T manual, and `/mca7j60nxxx800pub` does not exist. No MCA7J60 ordering table is reachable, so the record has no OPNs.
- **Part numbers outside ordering tables, not recorded** (unchanged from 2026-12-07): `MCX542A-ACAN`, `MBF2H516A-EECOT`, `MCX623439MN-CDAB`, `MCX453A-FACT`, `MEB000386`, `930-9DPWR-B400-000`, `MCP7Y40`/`MCP7Y50`. Newly noted: BlueField-2 OPNs that appear only in revision-history entries and in no current ordering table: `MBF2H515B-VEEOT`, `MBF2H515B-VENOT` (removed from bf2endpucontroller in Jun 2021), `MBF2H522C-AECOT`, `MBF2H522C-AESOT`, `MBS2M512C-AECOT`, `MBS2M512C-AESOT` (bluefield2hw) and `MBF2M516H-EECOT` (bluefield2vpihw).
- **Switch field-replaceable units not recorded**: fans, PSUs, rail kits, power cords, cleaning kits and blanks (`930-9B*`, `930-9N*`, `930-9S*`, `MTEF-*`, `MTDF-*`) on the "Accessory and Replacement Parts" and ELS replacement pages of qm87xx, qm97x0hw, sb77x0edr, sn2000hw, sn2201hw, sn3000hw, sn4000hw, sn5000hw, sn6000hw, tq8x00 and xdrswitcheshw. This run's broader scan found 109 such part numbers (the 2026-12-07 count was 69 with a narrower method), including the Quantum-X Photonics ELS module `692-9IAG1-0P00IH` and the Q3450-LD service assembly `920-9B36M-00MX-XXX`.
- **Not refreshed**: LinkX detail attributes (reach, medium, fabric) were not re-compared field by field. Lifecycle was checked only where the manuals publish a lifecycle column (353 OPNs; only the two BlueField-4 OPNs differed).

## Questions for you

- Should switch FRUs (see above) go into `replacement_parts`, as they already do for CS7500/CS8500?
- UFM software manuals (ufmxdrenterpriseappsw, ufmxdrdcenterpriseappsw, ufmcyberai, ufmxdrcyberaiappsw, ufmenterpriseappliancesw, ufmsdnappswum, ufmsdnappcli) are still not inventoried. Track them?

---
Generated from `data/nvidia-interconnects.json` (schema v11, snapshot 2026-12-08) in https://github.com/pi4-dev/nvidia-networking — report page: https://pi4-dev.github.io/nvidia-networking/
