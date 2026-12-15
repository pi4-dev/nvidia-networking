# NVIDIA networking hardware inventory — change report 2026-12-15

This run re-read the nine index pages. They had 139 links, the same set as on 2026-12-11: 132 hardware manuals and 7 UFM software manuals. It read 1,864 manual pages (software manuals and versioned trees included) and checked 1,009 part numbers from their tables against the inventory. **0 records added, 0 removed, 2 records changed and 4 port-compatibility entries changed (correction).** One hardware manual changed after the previous run: the Spectrum-3 SN4000 manual (`sn4000hw/latest`). Its introduction, ordering information, specifications, data-interfaces and installation pages were updated on 2026-12-14. Some UFM software-manual pages were also updated, but those manuals are not inventoried. Schema stays v11.

## Added

None. The SN4000 ordering tables still list the same SKUs with the same lifecycles: SN4600C `920-9N302-00F7-0C2`/`MSN4600-CS2FC` and `920-9N302-00R7-0C0`/`MSN4600-CS2RC` (MP), SN4700 `920-9N301-00FB-0C0`/`MSN4700-WS2FC` and `920-9N301-00RB-0C0`/`MSN4700-WS2RC` (MP), SN4700D `920-9N301-00RB-NC0`/`MSN4700-WSARC` (MP), and SN4600 `920-9N302-00FA-0C0`/`MSN4600-VS2FC` and `920-9N302-00RA-0C0`/`MSN4600-VS2RC` (EOL).

## Removed

None.

## Changed

| Record | Field | Old -> New | Source |
|---|---|---|---|
| Ethernet switch SN4700D (`920-9N301-00RB-NC0`, MP) | port_counts | `400G: 32` -> `400G: 32, 200G: 64, 100G: 128, 50G: 128, 40G: 64, 25G: 128` | [sn4000hw introduction](https://networking-docs.nvidia.com/sn4000hw/latest/introduction) |
| same | throughput | `12.8 Tb/s class` -> `12.8 Tb/s` | [sn4000hw specifications](https://networking-docs.nvidia.com/sn4000hw/latest/specifications) |
| same, port compatibility | supported_speeds | `400GbE` -> `400/200/100/50/40/25/10/1GbE` | [sn4000hw data interfaces](https://networking-docs.nvidia.com/sn4000hw/latest/data-interfaces-and-high-power-transceivers-support) |
| Ethernet switch SN4600 (`920-9N302-00FA-0C0`, `920-9N302-00RA-0C0`, end_of_life) | port_counts | `200G: 64, 100G: 128` -> `200G: 64, 100G: 128, 50G: 128, 40G: 64, 25G: 128` | same |
| same, port compatibility | accepted_pluggables | `QSFP28` -> `QSFP56, QSFP28` | same |
| same, port compatibility | supported_speeds | `100GbE` -> `200/100/50/40/25/10/1GbE` | same |
| SN4600C, port compatibility | supported_speeds | `100GbE` -> `100/50/40/25/10/1GbE` | same |
| SN4700, port compatibility | supported_speeds | `400GbE` -> `400/200/100/50/40/25/10/1GbE` | same |

The four port-compatibility entries now point to the data-interfaces page instead of the ordering page or the generic product page. These are **corrections (backfill)**. The manual's speed tables list the SN4700D together with the SN4700 ("SN4700/SN4700D": 32x 400GbE, 64x 40/200GbE, 128x 1/10/25/50/100GbE). The pages were updated on 2026-12-14, after the previous run, and no older copy was available, so this run cannot tell whether the SN4700D row is new on the pages. The SN4600 compatibility entry listed the QSFP28/100GbE values of the SN4600C, although the SN4600 record itself is the 200GbE QSFP56 model. The manual gives conflicting throughput figures (the introduction gives 25.6 Tb/s for SN4600, SN4700 and SN4700D; the specifications give 12.8 Tb/s), so the SN4600, SN4600C and SN4700 throughput values were left as they are.

## Coverage gaps

- **MCA7J60-Nxxx**: unchanged. The LinkX index still links it to the MMA4Z00-NS-T manual, so the record has no OPNs.
- **Part numbers outside ordering tables, not recorded** (unchanged): `MCX542A-ACAN`, `MBF2H516A-EECOT`, `MEB000386`, `930-9DPWR-B400-000`, `900-9D3L6-00CN-SA0` and the BlueField-2 OPNs that appear only in revision histories (`MBF2H515B-VEEOT`, `MBF2H515B-VENOT`, `MBF2H522C-AECOT`, `MBF2H522C-AESOT`, `MBS2M512C-AECOT`, `MBS2M512C-AESOT`, `MBF2M516H-EECOT`). Pattern placeholders such as `MCP1600-XXXXXXX` and the typo `MXC4111A-XCAT` are not part numbers.
- **Field-replaceable units not recorded** (unchanged): 68 switch fan, PSU, rail-kit, power-cord and ELS part numbers (`930-9B*`, `930-9N*`, `930-9S*`, `930-9IAW0-00K00`), plus UFM, gateway and MetroX FRUs (`MUA9602H-SD`, `MUA97D-SD`, `MUA97D-SKIT`, `MGA100-PS`, `MGA100-RKIT`, `MGA400-PS`, `MGA400-RKIT` and others).
- **Not refreshed**: LinkX detail attributes (reach, medium, fabric) were not re-compared field by field. No table part number from a page updated after the previous run is missing from the inventory.

## Questions for you

- Should switch and appliance FRUs (see above) go into `replacement_parts`, as they already do for CS7500/CS8500?
- The UFM software manuals (ufmxdrenterpriseappsw, ufmxdrdcenterpriseappsw, ufmcyberai, ufmxdrcyberaiappsw, ufmenterpriseappliancesw, ufmsdnappswum, ufmsdnappcli) are still not inventoried. Should they be tracked?

---
Generated from `data/nvidia-interconnects.json` (schema v11, snapshot 2026-12-15) in https://github.com/pi4-dev/nvidia-networking. Report page: https://pi4-dev.github.io/nvidia-networking/
