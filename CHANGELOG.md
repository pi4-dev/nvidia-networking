# Changelog

Notable changes to this repository, newest first.
Entries describe implemented behavior and its effect on users. Proposed work belongs
in issues or planning documents.

`Unreleased` tracks changes not yet assigned to a version, including changes already
on `main`.

## [Unreleased]

### Changed

- `network_equipment.xlsx` is updated for snapshot 2027-01-02 with the same 16 changed products as
  `network_equipment.md`, on the LinkX tabs and in All products, and the Info date. The tabs,
  columns and formulas are unchanged. Validation: a cell-by-cell comparison with the previous file
  shows only these changes. After a recalculation in LibreOffice, searching "MFS1S00-H003E" and
  "mcp1600-c0" each returned only the retired cable, without formula errors. Not tested in Excel.
- `network_equipment.md` is updated for snapshot 2027-01-02. It still lists 439 products (248
  retired). The legacy OPN changed in 16 LinkX rows, 14 of them retired. The columns are unchanged,
  so the added BlueField port speeds are only in the JSON and on the report page. Validation: only
  these rows and the snapshot date changed.
- Inventory snapshot 2027-01-02, schema v11 unchanged (report
  `2027/01/nvidia_interconnects_2027-01-02.md`). Backfill and corrections of 77 product records; no
  product was added or removed, and no status changed. 44 legacy part numbers of six retired LinkX
  cables (MFS1S00-HxxxE, MFS1S00-VxxxE, MFS1S50-H0xxE, MCP1600-C0xxEyyz, MCP1650-V0xxEyy,
  MCP7H50-V0xxRyy) move to their own `no_longer_for_sale` records. Before, they were listed in
  sibling products, 27 of them in the active MFS1S00-HxxxV and MCP1600-E0xxEyy. Six transceivers and
  adapters get their missing legacy OPN, and MCP7Y70-H004/-H005 are removed because the MCP7Y70
  manual does not list them. All published port speeds are listed for 59 BlueField cards, 48 of
  which had no port compatibility entry, so the speed matrix now shows their lower speeds.
  Validation: a JSON diff shows only these fields, the compatibility record count, the snapshot
  dates and a note. 140 manual links and their subpages were read, and no ordering-table product OPN
  is missing. `site/build.py` ran (429 catalog records), and in Chromium the sampled retired
  products and the new note were hidden by default and shown with "Show EoL / retired" on, without
  page errors. Limitations: retired LinkX records still have no reach, medium, connector or fabric
  fields, and most ConnectX adapters list only the highest port speed.
- `network_equipment.xlsx` is updated for snapshot 2027-01-01 with the same 99 changed products as
  `network_equipment.md`, on the category tabs and in All products, and the Info date. The tabs,
  columns and formulas are unchanged. Validation: a cell-by-cell comparison with the previous file
  shows only these changes. After a recalculation in LibreOffice, searching "hhhl" returned the
  expected 126 products, without formula errors. Not tested in Excel.
- `network_equipment.md` is updated for snapshot 2027-01-01. It still lists 439 products (248
  retired). 99 rows changed: form factor of 97 adapters (four of them also host interface), throughput
  of SN3420 and legacy OPN of MMS4X50-NM. The columns are unchanged, so the added port speeds are only
  in the JSON and on the report page. Validation: only these rows and the snapshot date changed.
- Inventory snapshot 2027-01-01, schema v11 unchanged (report
  `2027/01/nvidia_interconnects_2027-01-01.md`). Backfill of 117 product records from the manuals;
  nothing was added or removed, and no product part number or status changed. The form factor of 97
  adapters goes from `PCIe card` to `PCIe HHHL`. All published port speeds are listed for 17 switches
  and the ConnectX-8 and ConnectX-9 SuperNICs. Corrections: SN3420 throughput is 4.8 Tb/s, not
  2.4 Tb/s, and its 50GbE port count is added; four ConnectX-6 cards get their PCIe generation or lane
  count; MMS4X50-NM gets its legacy OPN. Validation: a JSON diff shows only these fields, the snapshot
  dates and a note. 140 manual links and their subpages were read, and no ordering-table product OPN is
  missing. `site/build.py` ran (429 catalog records), and in Chromium the retired cards were hidden by
  default and shown with "Show EoL / retired" on, without page errors. Limitations: for 42 ConnectX-4
  and ConnectX-5 cards HHHL is derived from the published low-profile board size. Three MCX614* cards
  keep `PCIe card + Socket Direct` because their manual contradicts itself.
- `network_equipment.xlsx` is updated for snapshot 2026-12-31 with the same six switches as
  `network_equipment.md`, on the Ethernet switches tab and in All products, and the Info date. The
  tabs, columns and formulas are unchanged. Validation: a cell-by-cell comparison with the previous
  file shows only these changes. After a recalculation in LibreOffice, searching "920-9N112" returned
  SN2410, without formula errors. Not tested in Excel.
- `network_equipment.md` is updated for snapshot 2026-12-31. It still lists 439 products (248
  retired). Six retired Ethernet switch rows gained throughput, and SN2410 its height. The columns are
  unchanged. Validation: only these rows and the snapshot date changed.
- Inventory snapshot 2026-12-31, schema v11 unchanged (report
  `2026/12/nvidia_interconnects_2026-12-31.md`). Backfill from the SN2000 and SN3000 manuals for six
  `end_of_life` switches (SN2010, SN2100, SN2410, SN2700, SN3700, SN3700C): port counts per speed,
  throughput, port compatibility entries with supported speeds, and the height of SN2410. Nothing was
  added or removed, and no part number or status changed. Validation: a JSON diff shows only these
  records and entries, the compatibility record count, the snapshot dates and a note. 140 manual links
  and their subpages were read, and no ordering-table product OPN is missing. Limitations: SN2740 stays
  without these values, and the manual gives no 50GbE port count for SN2410 and SN2700.
- The report page now also hides the notes under "Notes & sources" that name retired products or
  statuses unless "Show EoL / retired" is on, and says how many are hidden. A note that mentions both
  current and retired products is hidden as a whole. Validation: `site/build.py` ran (429 catalog
  records), and in Chromium 18 of 43 notes were hidden by default and shown with the switch on, the
  sampled retired switches appeared in the catalog only with the switch on, and there were no page errors.
- `network_equipment.xlsx` is updated for snapshot 2026-12-30 with the same six changed transceivers as
  `network_equipment.md`, on the Transceivers tab and in All products, and the Info date. The tabs,
  columns and formulas are unchanged. Validation: a cell-by-cell comparison with the previous file
  shows only these changes. After a recalculation in LibreOffice, searching "980-9IAU1" returned both
  MMS4C11 variants and the MMS4C1X family row, without formula errors. Not tested in Excel.
- `network_equipment.md` is updated for snapshot 2026-12-30. It still lists 439 products (248
  retired). Six transceiver rows changed: fabric of MMS4C11 (two rows) and MMS4X00-NM-HGX, and reach of
  MMS4X00-NS400, MMA4Z00-NS400-T and MMA1Z00-NS400-T. The columns are unchanged. Validation: only
  these rows and the snapshot date changed.
- Inventory snapshot 2026-12-30, schema v11 unchanged (report
  `2026/12/nvidia_interconnects_2026-12-30.md`). Six LinkX transceiver records changed; nothing was
  added or removed, and no part number or status changed. Corrections: MMS4C11 (RHS and IHS) supports
  InfiniBand and Ethernet, not Ethernet only; MMS4X00-NS400 reaches 500 m, not 100 m; `NVL` is removed
  from MMS4X00-NM-HGX, whose manual does not mention NVLink. Backfill: OM3 30 m and OM4 50 m reach of
  MMA4Z00-NS400-T and MMA1Z00-NS400-T. Validation: a JSON diff shows only these records, the snapshot
  dates and a note. 140 manual links and the subpages of the hardware manuals were read, no
  ordering-table product OPN is missing, and every lifecycle published in a table column matches the
  inventory. `site/build.py` ran (429 catalog records), and in Chromium the page showed the new values
  for MMS4C11 and MMS4X00-NS400. Limitations: reach and fabric were compared for 51 of the 55 detailed
  LinkX records. MMS4X00-NS-T stays at 100 m although its introduction page says 500 m.
- `network_equipment.xlsx` is updated for snapshot 2026-12-29 with the same 20 changed products as
  `network_equipment.md`, on the category tabs and in All products, and the Info date. The tabs,
  columns and formulas are unchanged. Validation: a cell-by-cell comparison with the previous file
  shows only these changes. After a recalculation in LibreOffice, searching "FH3/4L" returned the
  seven BF1600 controllers and BlueField-4, without formula errors. Not tested in Excel.
- `network_equipment.md` is updated for snapshot 2026-12-29. It still lists 439 products (248
  retired). 20 rows changed: form factor or protocols of 17 DPU rows, and port data of SN2201,
  Skyway-3 and MetroX-3 XC. The columns are unchanged. Validation: only these rows and the snapshot
  date changed.
- Inventory snapshot 2026-12-29, schema v11 unchanged (report
  `2026/12/nvidia_interconnects_2026-12-29.md`). 20 records changed; nothing was added or removed,
  and no part number or status changed. Backfill of required fields that were empty although the
  manuals publish them: form factor of 15 DPU records (BlueField-3 B3210, seven BlueField-2 Ethernet
  cards, seven BF1600 controllers), protocol `ETH` of five BF1600 controllers, cage speeds or counts
  of SN2201 and MetroX-3 XC. Correction: Skyway-3 is NDR 400Gb/s / 400GbE, not XDR. Two BF2500 form
  factor labels now read `PCIe FHHL`. Validation: a JSON diff shows only these records, the matching
  interface compatibility entries, the snapshot dates and a note. 140 manual links and their
  subpages were read, no ordering-table product OPN is missing, and every lifecycle published in a
  table column matches the inventory. `site/build.py` ran (429 catalog records), and in Chromium the
  sampled retired products appeared as catalog or history rows only with "Show EoL / retired" on.
  Limitations: the Skyway-3 manual contradicts itself on speed, because its introduction page lists
  only up to HDR and 200GbE. LinkX detail attributes were not re-compared.
- `network_equipment.xlsx` is updated for snapshot 2026-12-28 with the same changes as
  `network_equipment.md`: nine retired BlueField-2 rows on the DPU tab and in All products, and the
  Info date. The tabs, columns and formulas are unchanged. Validation: a cell-by-cell comparison with
  the previous file shows only these changes. After a recalculation in LibreOffice, searching
  "900-9D219-0056-ST" returned MBF2M516A-EENOT (and MBF2H516A-CENOT, whose OPN starts the same way).
  Not tested in Excel.
- `network_equipment.md` is updated for snapshot 2026-12-28. It still lists 439 products (248
  retired). Nine retired BlueField-2 rows show `PCIe FHHL`, five of them have corrected memory values,
  and MBF2M516A-EENOT shows the NVIDIA OPN `900-9D219-0056-ST`. The columns are unchanged.
  Validation: only these rows and the snapshot date changed.
- Inventory snapshot 2026-12-28, schema v11 unchanged (report
  `2026/12/nvidia_interconnects_2026-12-28.md`). Corrections to nine `end_of_life` BlueField-2 cards
  (MBF2H516A/C-EE*, MBF2M516A/C-EE*) from the `bluefield2vpihw` manual. All nine go from `PCIe HHHL`
  to `PCIe FHHL`. MBF2M516A-EENOT now has the NVIDIA SKU `900-9D219-0056-ST` with its lifecycle
  (backfill); before, it repeated the legacy OPN. The five MBF2M516* descriptions now give 16GB DDR
  and 64GB or 128GB eMMC, because NVIDIA's table prints these values one column off. Nothing was
  added or removed, and no status changed. Validation: a JSON diff shows only these records, the
  snapshot date and a note. 140 manual links and their subpages were read, and with exact matching
  no other ordering-table product OPN is missing. `site/build.py` ran (429 catalog records), and in
  Chromium the page hid the nine cards from the catalog and history by default. Limitations: the
  SKU is recorded as printed and seems to lack its last digit. Form factors of other manuals and
  LinkX detail attributes were not re-compared.
- `network_equipment.xlsx` is updated for snapshot 2026-12-25 and matches `network_equipment.md`:
  439 products (248 retired). The LinkX accessories tab has two new rows, the AOC tab has one, and
  All products has all three. The All products and Search formula ranges now reach row 440, and the
  Info date and counts changed. The tabs and columns are unchanged. Validation: model, status, legacy
  OPN and link match the Markdown file for all rows. After a recalculation in LibreOffice, searching
  "SFP25G-AOC" and "qsa28_e" each returned the new product. Not tested in Excel.
- `network_equipment.md` is updated for snapshot 2026-12-25. It now lists 439 products (248
  retired). New rows: `MAM1Q00A-QSA_E` and `MAM1Q00A-QSA28_E` in LinkX accessories, and
  `SFP25G-AOCxxM-TG` among the retired AOCs. The columns are unchanged. Validation: only these rows,
  two Contents counts and the snapshot date changed.
- Inventory snapshot 2026-12-25, schema v11 unchanged (report
  `2026/12/nvidia_interconnects_2026-12-25.md`). Backfill of eight LinkX part numbers that were in
  NVIDIA's ordering tables but missing here, as three new records: accessories `MAM1Q00A-QSA_E` and
  `MAM1Q00A-QSA28_E` (extended-temperature QSA adapters, `active`) and AOC `SFP25G-AOCxxM-TG`
  (customized 25GbE SFP28 cable in 3, 5, 7, 10, 20 and 30 m, `no_longer_for_sale`, documented in the
  MFA2P10 manual). NVIDIA publishes no SKU for them, so they are legacy OPNs. LinkX summary counts:
  83 total, 51 active, 32 no longer for sale. Nothing was removed or changed. Validation: 140 manual
  links and their subpages were read, and every product part number found in their ordering tables is
  now recorded. `site/build.py` ran (429 catalog records), and in Chromium the page hid the retired
  cable from the catalog by default. Limitations: the report page catalog has no LinkX accessories,
  so the two adapters are only in the JSON, Markdown and Excel files. LinkX detail attributes were
  not re-compared.
- `network_equipment.xlsx` is updated for snapshot 2026-12-24 and matches `network_equipment.md`:
  436 products (247 retired). On the Network adapters tab and in All products, the four
  ConnectX-6 Dx OCP 2.0 rows (`MCX623405*`) moved to the grey retired rows with status
  `end_of_life`, and the Info date and retired count changed. The tabs, columns and formulas are
  unchanged. Validation: model, status and link match the Markdown file for all rows. After a
  recalculation in LibreOffice, searching "MCX623405" returned the four cards as `end_of_life`.
  Not tested in Excel.
- `network_equipment.md` is updated for snapshot 2026-12-24. It still lists 436 products, now with
  247 retired (was 243). The four ConnectX-6 Dx OCP 2.0 rows (`MCX623405*`) moved to the Retired
  subsection of Network adapters with status `end_of_life`. The columns are unchanged. Validation:
  apart from these rows, only the Contents count and the snapshot date changed.
- Inventory snapshot 2026-12-24, schema v11 unchanged (report
  `2026/12/nvidia_interconnects_2026-12-24.md`). Status correction (backfill): the four ConnectX-6
  Dx OCP 2.0 cards MCX623405AC-CDAN, MCX623405AC-VDAN, MCX623405AN-CDAN and MCX623405AN-VDAN go from
  `documented` to `end_of_life`, so the page hides them by default. Their manual lists them under
  "Legacy (EOL) Ordering Part Numbers"; the title is bold text, not a heading, so the 2026-12-22
  correction missed it. Retired hardware records go from 212 to 216 (126 current). Nothing was
  added or removed, and part numbers are unchanged. Validation: a JSON diff shows only these
  records, the snapshot date, two summary counts and a note. The 140 index links match the previous
  run, no ordering-table product OPN is missing, and every lifecycle published in a table column
  matches the inventory. `site/build.py` ran. Limitations: part numbers outside ordering tables are
  still not recorded, and LinkX detail attributes were not re-compared.
- BlueField-3 DPU B3240 is split by mechanical variant in `data/nvidia-interconnects.json`,
  `network_equipment.md` and `network_equipment.xlsx`. `BlueField-3 DPU B3240` is now only the
  single-slot card for cold-aisle servers (`900-9D3B6-00CN-PA0`, `MP`). The dual-slot card
  (`900-9D3B6-00CN-AB0`, `-00SN-AB0`) and the liquid-cooled card (`900-9D3L6-00CN-AA0`) have
  their own `end_of_life` records, so they are hidden by default. The inventory has 436 products
  (243 retired); snapshot date and schema v11 are unchanged. Workbook formula and filter ranges
  now reach row 437. The 2026-12-22 report has a follow-up section. Validation: the Markdown and
  workbook rows match, `site/build.py` ran (428 catalog records), and a LibreOffice search for
  "B3240" returned the three cards. Not tested in Excel.
- Scope decision by the repository owner, recorded in `README.md` and the dataset notes: switch
  and appliance FRUs and the UFM software manuals are not inventoried. Later runs should not list
  them as coverage gaps or ask about them. The CS7500/CS8500 replacement parts stay.
- `network_equipment.xlsx` is updated for snapshot 2026-12-22 and matches
  `network_equipment.md`: 434 products (241 retired). On the DPU, SuperNIC and Network adapters
  tabs, 90 rows moved to the grey retired rows with status `end_of_life`. All products has the
  same statuses and order, and the Info date and retired count are updated. The tabs, columns
  and formula ranges are unchanged. Validation: model, status and link match the Markdown file
  for all 434 rows. After a recalculation in LibreOffice, searching "B3140L" returned that
  row as `end_of_life`. Not tested in Excel.
- `network_equipment.md` is updated for snapshot 2026-12-22. It still lists 434 products, now
  with 241 retired (was 151). 90 rows moved to the Retired subsections with status
  `end_of_life`: 80 network adapters, 8 DPU rows and 2 SuperNIC rows. The B3240 description
  lists its end-of-life SKUs. The columns are unchanged. Validation: apart from status and
  position, only the B3240 row changed.
- Report page, change history: a product that is retired in the newest snapshot is now hidden
  by default in every history entry, including the entry where it became retired. Before,
  entries from when it still counted as current stayed visible. "Show EoL / retired" still
  shows them (`site/build.py`).
- Inventory snapshot 2026-12-22, schema v11 unchanged (report
  `2026/12/nvidia_interconnects_2026-12-22.md`). Status correction (backfill): 90 records go
  from `documented` to `end_of_life`: 80 ConnectX-6, 6 Dx and 6 Lx adapters (PCIe and OCP 3.0),
  6 BlueField-2 controllers, BlueField-3 DPU B3210 and B3210E, and BlueField-3 SuperNIC B3210L
  and B3140L. Their manuals list them under an "EOL'ed" or "Legacy (EOL)" heading in tables
  without a lifecycle column, which earlier runs did not read as a status. BlueField-3 DPU B3240
  stays `MP`, but three of its four SKUs are now `end_of_life` in `sku_lifecycle` and in its
  description. Retired hardware records go from 120 to 210, so the page hides these products by
  default. Nothing was added or removed, and part numbers are unchanged. Validation: a JSON
  diff shows only these changes, the snapshot date, two summary counts and a note. The 140 index
  links match the previous run, and no ordering-table product OPN from 1,859 manual pages is
  missing. `site/build.py` ran (426 catalog records). Limitations: FRUs and part numbers outside
  ordering tables are still not recorded, and LinkX detail attributes were not re-compared.
- `network_equipment.xlsx` is updated for snapshot 2026-12-16 and matches
  `network_equipment.md`: 434 products (151 retired). The Copper - DAC - ACC tab and All
  products have a row for the MCA7K20 active copper splitter (`980-9IAQ5-00X001`, `-00X01A`,
  `-00X002`) with its link. The All products and Search formula ranges now reach row 435,
  and the Info count and date are updated. The tabs and columns are unchanged. Validation:
  after a recalculation in LibreOffice, searching "9iaq5" returned the MCA7K20 row. Not
  tested in Excel.
- `network_equipment.md` is updated for snapshot 2026-12-16. It now lists 434 products
  (151 retired). The Copper - DAC - ACC section has a new row for the MCA7K20 active copper
  splitter (`980-9IAQ5-00X001`, `-00X01A`, `-00X002`; 14 current). The layout and columns are
  unchanged. Validation: only this row, the Contents count and the snapshot date changed.
- Inventory snapshot 2026-12-16, schema v11 unchanged (report
  `2026/12/nvidia_interconnects_2026-12-16.md`). Added the LinkX active copper splitter
  **MCA7K20**. Its manual (`mca7k20osfpihsrhs`, revision 1.0, Dec. 2026) is a new link on the
  Interconnect index. The cable splits 1600Gb/s OSFP to 4x 400Gb/s OSFP. Its switch end is
  OSFP finned (IHS), for Quantum-3, and its four ends are OSFP flat-top (RHS), for ConnectX-8/9
  adapters. It reaches up to 2 m and is InfiniBand only. Part numbers: `980-9IAQ5-00X001`,
  `980-9IAQ5-00X01A` and `980-9IAQ5-00X002`. It has an `active` and a `copper` record, and
  the LinkX summary counts went up by one (80 total, 49 active, 14 active copper). Status is
  `active` because the ordering table has no lifecycle column. Validation: the 140 index links
  were read (one more than on 2026-12-15), and so were 1,674 manual pages. Of the 1,039 part
  numbers in their tables, the MCA7K20 ones were the only new ones missing from the inventory.
  A JSON diff shows only the two records, the summary counts, the snapshot date and a note.
  `site/build.py` ran (426 catalog records). Limitations: FRUs and part numbers outside ordering
  tables are still not recorded, and LinkX detail attributes of existing records were not
  re-compared.
- `network_equipment.xlsx` is updated for snapshot 2026-12-15 and matches
  `network_equipment.md`: 433 products (151 retired). The SN4700D throughput cell on the
  Ethernet switches tab and its All products Details cell now show `12.8 Tb/s`, and the Info
  snapshot date changed. The tabs, columns and formulas are unchanged. Validation: after a
  recalculation in LibreOffice, searching "SN4700D" returned the SN4700D row. Not tested in
  Excel.
- `network_equipment.md` is updated for snapshot 2026-12-15. It still lists 433 products
  (151 retired). The SN4700D row shows throughput `12.8 Tb/s` instead of `12.8 Tb/s class`.
  Port counts and compatibility are not columns of this file. The layout and columns are
  unchanged. Validation: only this row and the snapshot date changed.
- Inventory snapshot 2026-12-15, schema v11 unchanged (report
  `2026/12/nvidia_interconnects_2026-12-15.md`). Correction to the Spectrum-3 SN4000 switches,
  from the sn4000hw introduction, specifications and data-interfaces pages (updated
  2026-12-14). SN4700D now has the same breakout port counts as SN4700 (32x 400G, 64x 200G,
  128x 100G and lower speeds), and its throughput is `12.8 Tb/s` instead of `12.8 Tb/s class`.
  The EOL SN4600 (QSFP56) gains its breakout port counts, and its port compatibility entry now
  lists QSFP56/QSFP28 and 200GbE to 1GbE. Before, it repeated the SN4600C values (QSFP28,
  100GbE). The SN4600C, SN4700 and SN4700D compatibility entries list every supported speed and
  point to the data-interfaces page. Part numbers and lifecycles are unchanged, and nothing was
  added or removed. Validation: a JSON diff shows only these two records, four compatibility
  entries, the snapshot date and a note. The 139 index links match the previous run, and 1,009
  table part numbers from 1,864 pages were checked against the inventory: none from a page
  updated after the previous run is missing. `site/build.py` ran (425 catalog records).
  Limitations: the manual's conflicting throughput figures (25.6 vs 12.8 Tb/s) were left as
  they were for SN4600, SN4600C and SN4700. FRUs and part numbers outside ordering tables are
  still not recorded, and LinkX detail attributes were not re-compared.
- `network_equipment.xlsx` is updated for snapshot 2026-12-11 and matches
  `network_equipment.md`: 433 products (151 retired). On the Ethernet switches tab and in
  All products (including its Details column), the Ports / cages and Description cells of
  SN6600-LD, SN6600, SN6810-LD and SN6800-LD changed, and so did the Info snapshot date. The
  tabs, columns and formulas are unchanged. Validation: after a recalculation in LibreOffice,
  searching "SFP28 (25/10/1GbE)" returned the SN6600 row. Not tested in Excel.
- `network_equipment.md` is updated for snapshot 2026-12-11. It still lists 433 products
  (151 retired). The Interfaces and Description cells of the Spectrum-6 rows SN6600-LD,
  SN6600, SN6810-LD and SN6800-LD now show the RHS/IHS OSFP cage types and the QSFP112 and
  SFP28 ports. The layout and columns are unchanged. Validation: only these four rows and the
  snapshot date changed.
- Inventory snapshot 2026-12-11, schema v11 unchanged (report
  `2026/12/nvidia_interconnects_2026-12-11.md`). Correction to the Spectrum-6 SN6000 switch
  interfaces, from the sn6000hw introduction and ordering pages (updated 2026-12-10).
  SN6600-LD now lists 64x OSFP RHS cages (`OSFP-flattop`) and 1x QSFP112. SN6600 lists
  64x OSFP IHS cages (`OSFP-finned`), 1x QSFP112 and 2x SFP28 (25/10/1GbE; port count `25G: 2`).
  SN6810-LD gains 1x QSFP112 and SN6800-LD gains 4x QSFP112. Their port compatibility entries
  now point to the manual and list these pluggables. The part numbers and statuses are
  unchanged, and nothing was added or removed. Validation: a JSON diff shows only these four
  records, their compatibility entries, the snapshot date and a note. Every part number in the
  manual tables was checked against the inventory, and so were 331 rows with a lifecycle
  column. Limitations: FRUs and part numbers outside ordering tables are still not recorded,
  and LinkX detail attributes were not re-compared.
- `network_equipment.xlsx` is updated for snapshot 2026-12-10 and matches
  `network_equipment.md`: 433 products (151 retired). The Copper - DAC - ACC tab and All products
  have rows for `980-9IAO6-00X00x` and `980-9IAQ6-00X00x`. The `MCX75343AMC-NEAC` and
  `MCX75343AMS-NEAC` rows show their new NVIDIA OPNs. The All products and Search formula
  ranges now reach row 434, and the Info counts and date are updated. The tabs and columns are
  unchanged. Validation: after a recalculation in LibreOffice, searching "9iaq6" returned the
  `980-9IAQ6-00X00x` row. Not tested in Excel.
- `network_equipment.md` is updated for snapshot 2026-12-10. It now lists 433 products
  (151 retired). The Copper - DAC - ACC section has two new rows for the Spectrum-6 LACC
  splitters `980-9IAO6-00X00x` and `980-9IAQ6-00X00x` (13 current). The ConnectX-7 OCP 3.0 rows
  `MCX75343AMC-NEAC` and `MCX75343AMS-NEAC` show the NVIDIA OPNs `900-9X7AX-004NMC0` and
  `900-9X7AX-003NMC0`. The layout and columns are unchanged. Validation: only these rows,
  the Contents count and the snapshot date changed.
- Inventory snapshot 2026-12-10, schema v11 unchanged (report
  `2026/12/nvidia_interconnects_2026-12-10.md`). The completeness check now parses every table
  on manual pages that list part numbers, so it found ordering-table OPNs that earlier runs
  missed. Backfill: two LinkX Linear Active Copper splitter records from the Spectrum-6
  manual's interconnect table (page updated 2026-11-04). `980-9IAO6-00X001`/`-00X002` is
  1600G to 2x800G, and `980-9IAQ6-00X001`/`-00X002` is 1600G to 4x400G. Both are OSFP RHS to
  RHS, Ethernet, status `active`, and each has a summary and a copper detail record. The
  table publishes no LinkX model number, so the OPN family is the model. Correction: ConnectX-7
  OCP 3.0 `MCX75343AMC-NEAC` and `MCX75343AMS-NEAC` now carry their NVIDIA SKUs
  `900-9X7AX-004NMC0` and `900-9X7AX-003NMC0` with lifecycle `MP`. Before, the inventory
  repeated the legacy OPN as the NVIDIA OPN. Nothing was removed. Validation: a JSON diff
  shows only these changes plus the snapshot date, the LinkX summary counts and a note. Every
  row of the ordering tables that have a lifecycle column matches the inventory, and
  `site/build.py` ran (425 catalog records). Limitations: switch and appliance FRUs and part
  numbers mentioned only outside ordering tables are still not recorded. LinkX detail
  attributes were not re-compared.
- `network_equipment.xlsx` is updated for snapshot 2026-12-09 and matches
  `network_equipment.md`: 431 products (151 retired). The Q3450-LD, Q3300-LD and MUA970D cells
  changed on the category tabs, All products (including its search-text column), and the Info
  snapshot date. The tabs, columns and formulas are unchanged. Validation: after a
  recalculation in LibreOffice, searching "Q3450" returned the Q3450-LD rows with status
  `engineering_sample`. Not tested in Excel.
- `network_equipment.md` is updated for snapshot 2026-12-09. It still lists 431 products
  (151 retired). The Q3450-LD rows (InfiniBand and Silicon Photonics) show
  `engineering_sample`, the Q3300-LD row has the new ordering description, and the MUA970D row
  lists its 2x OSFP, 2x QSFP and 2x 10GBASE-T interfaces. The layout and columns are unchanged.
  Validation: only these four rows and the snapshot date changed.
- Inventory snapshot 2026-12-09, schema v11 unchanged (report
  `2026/12/nvidia_interconnects_2026-12-09.md`). The Q3450-LD CPO switch
  (`920-9B36M-00MX-8ES`) changes from `pre_release` (P-Rel) to `engineering_sample` in both
  its InfiniBand and Silicon Photonics records, as the xdrswitcheshw ordering table now shows
  (page updated 2026-12-08). The Q3300-LD description now uses the reworded ordering-table text
  ("Managed Switch … 48VDC Busbar Power … MGX1.2 Compatible"). Correction: the UFM XDR-DC
  appliance MUA970D now lists 2x ConnectX-8 OSFP (FNM), one dual-port ConnectX-8 QSFP card and
  2x 10GBASE-T, taken from its hardware-overview page. Before, it had a single OSFP entry with
  no count. Nothing was added or removed. This run also read the versioned page
  trees (`xdrswitcheshw/1.6`, `sn2000hw/latest`). Validation: a JSON diff shows
  only these changes plus the snapshot date and a note. The lifecycle columns of 145 published
  OPNs were compared with the inventory, and `site/build.py` ran (423 catalog records).
  Limitations: switch and appliance field-replaceable parts are still not recorded, and LinkX
  detail attributes were not re-compared.
- `network_equipment.xlsx` is regenerated for snapshot 2026-12-08 and matches
  `network_equipment.md`: 431 products (151 retired). The tabs (Info, All products, Search,
  then one tab per category), columns and formulas are unchanged. Validation: the generator
  reproduced every cell value, fill, link and column width of the 2026-12-07 workbook from
  the 2026-12-07 Markdown. After a recalculation in LibreOffice, searching "dkit" returned
  MBF20-DKIT, MBF25-DKIT and MBF35-DKIT. Not tested in Excel.
- `network_equipment.md` is updated for snapshot 2026-12-08. It now lists 431 products: the
  BlueField-4 DPU row shows status `MP`, and the DPU section has the `MBF20-DKIT`,
  `MBF25-DKIT` and `MBF35-DKIT` rows (45 current, 16 retired). The layout and columns are
  unchanged. Validation: the table rows were counted (431).
- Inventory snapshot 2026-12-08, schema v11 unchanged (report
  `2026/12/nvidia_interconnects_2026-12-08.md`). BlueField-4 DPU B4240 (`900-9D4B4-00CW-AA0`)
  and B4240L (`900-9D4B4-00CW-SA0`) change from prototype to `MP` (Mass Production), as the
  bf4dpu ordering table now shows. Three BlueField accessories kits are backfilled as
  "DPU accessory" records: `MBF20-DKIT` and `MBF25-DKIT` (BlueField-2) and `MBF35-DKIT`
  (BlueField-3 and BlueField-2 with on-board BMC). They were already in the manuals'
  "Accessories Kit" tables. Nothing was removed. Validation: a JSON diff shows only these
  changes, plus the snapshot date, summary counts and a note. The lifecycle columns of 353
  published OPNs were compared with the inventory, and `site/build.py` ran (423 catalog
  records). Limitations: switch field-replaceable parts and part numbers mentioned only
  outside ordering tables are still not recorded (see the report's coverage gaps). LinkX
  detail attributes were not re-compared.
- `network_equipment.xlsx` is regenerated for snapshot 2026-12-07 and matches
  `network_equipment.md`: 428 products (151 retired), with the same tabs (Info, All products,
  Search, then one tab per category), columns and formulas. Validation: the generator
  reproduced every cell value, fill, link and column width of the 2026-12-06 workbook from
  the 2026-12-06 JSON. After a recalculation in LibreOffice, searching "mtmk9100" returned
  MTMK9100-T15, -T25 and -T35. Not tested in Excel.
- `network_equipment.md` is regenerated for snapshot 2026-12-07. It now lists 428 products,
  including the 2026-12-07 backfill and the corrected LinkX and CS8500 OPNs. The layout and
  columns are unchanged. Validation: the generator reproduced the 2026-12-06 file byte for
  byte from the 2026-12-06 JSON, and the table rows were counted (428).
- Inventory snapshot 2026-12-07, schema v11 unchanged (report
  `2026/12/nvidia_interconnects_2026-12-07.md`). The completeness check now also reads kit,
  accessory and replacement-part pages and short legacy OPNs. It found published part
  numbers that were missing, so 14 records are backfilled. LinkX: CPO-interoperable
  transceivers `980-9IAH3-00XM00` (1600G, finned OSFP) and `980-9IAT3-00XM00` (800G, flat-top
  OSFP), each with a summary and a detail record, and SMF fiber `980-9I58G-00N030`
  (accessory). These come from the Q3xxx XDR manual (page updated 2026-11-24), which has no
  LinkX model numbers, so the OPN is used as the model. Also added: CS8500 blades `MQM8510-H`
  and `MQM8520-H` and module `MMB8500` (end_of_life), BlueField-3 auxiliary kits
  `930-9DAX5-0015-000`, `930-9DAX4-0035-000` and harness `930-9DHAR-0001-000`, and ConnectX-7
  auxiliary kits `MTMK9100-T15/T25/T35`. CS8500 now has OPNs `MCS8500-A/-C`, `MCS8500` and
  `MCS8500-WL`, plus 14 replacement parts. Legacy OPNs are filled in for MMS4A20, MMS4B10-XM
  (per OSFP variant) and MFA1A00-xxxx. MCA7J65/MCA7J75 now have their OPNs. Fix: MCA7J60-Nxxx
  no longer carries the MMA4Z00-NS-T OPN, which was copied from the manual the NVIDIA index
  wrongly links. No lifecycle status changed and nothing was removed. Validation: a JSON diff
  shows only these records, and `site/build.py` ran (420 catalog records). Limitations: 69
  switch field-replaceable part numbers are not recorded (an open question in the report),
  and LinkX detail attributes were not re-compared.
- Report page: the "Latest update" panel (change tags and report button) is removed from
  the overview. The header now has a "Latest update" pill next to "Snapshot". It shows the date
  of the newest snapshot or change report and links to the change history, which still has
  every change and report. Validation: a Chromium check showed the pill, 22 change-history
  entries and no console errors.
- Report page overview: the "Inventory size over time" chart is removed. "Records by
  category" now spans the full width as a column chart, with the categories side by side
  left to right and the count above each column. Clicking a column still opens that category
  in the catalog. It follows the "Show EoL / retired" switch. On narrow screens the chart
  scrolls sideways inside its card. `site/build.py` no longer writes per-snapshot
  `counts_current`, which only the removed chart used. Validation: Chromium check at
  1300 px and 390 px showed no page-level horizontal scroll, 11 columns with retired
  products shown, a working click-through to the catalog and no console errors.
- `network_equipment.xlsx` is regenerated for snapshot 2026-12-06 and matches
  `network_equipment.md`: all 416 products with a Status column, one tab per category (retired
  rows shaded grey) and a link per product. The tabs are Info, All products and Search, then
  the categories. All products has Model, Category (the detail tab name), Status, Legacy OPN,
  NVIDIA OPN, Description, Link and a Details column with every field of the product.
  Search lists every product matching the text in `Search!B2` in any field, with full
  details. It uses plain `SEARCH`/`SMALL`/`INDEX` formulas. Validation: after a recalculation
  in LibreOffice, searching "qm97" returned QM9700, QM9701 and QM9790. Not tested in Excel.
- `network_equipment.md` is regenerated for snapshot 2026-12-06 (schema v11) and now lists
  all 416 products, including EoL, end-of-support, legacy and no-longer-for-sale ones. Each
  category (LinkX transceivers, AOC, copper, accessories, Ethernet, InfiniBand, photonics,
  DPU, SuperNIC, adapters, UFM) shows current products first, then a "Retired (EoL / legacy
  / no longer for sale)" subsection. Tables have a Status column and a link to each
  product's NVIDIA manual. LinkX families no longer for sale appear as family-level rows. The
  README now describes the status values and that retired products are included. Validation:
  the table rows were counted against the JSON (416).
- Inventory snapshot 2026-12-06, schema v11 (report
  `2026/12/nvidia_interconnects_2026-12-06.md`). This run covers every hardware manual
  linked from the NVIDIA index tabs, including EoL, legacy, OCP and products no longer for
  sale, and backfills what earlier runs left out of scope. 281 records added: 196 ConnectX
  adapter SKUs (ConnectX-4/4 Lx/5/6/6 Dx/6 Lx/7 PCIe, OCP 2.0/3.0, Socket Direct,
  Multi-Host, ConnectX-8/9 OCP 3.0 and accessory kits), 52 BlueField records
  (BlueField-3 per model; BlueField-2, BF2500 and BF1600 per SKU), 21 InfiniBand
  records (QM9700/QM9701/QM9790, QM87xx, SB77x0 switches and routers, TQ8100/TQ8200,
  CS7500/CS7520/CS8500 chassis and CS75x0 blades), 7 Ethernet switches (SN2010, SN2100,
  SN2410, SN2700, SN2740, SN3700, SN3700C), 4 BlueField-3 SuperNIC models and the UFM-SDN
  Gen 2.0 appliance. Seven family-level records (`ConnectX-6`, `ConnectX-6 Dx`,
  `ConnectX-6 Lx`, `ConnectX-7`, `BlueField-3 DPU`, `BlueField-3 SuperNIC`,
  `QM9700 family`) are replaced by these per-SKU or per-model records. Statuses now come
  from the manuals' lifecycle columns: `MP`, `pre_release` (P-Rel), `engineering_sample`,
  `prototype`, `end_of_life`, `end_of_support`. Adapters on the Legacy tab without a
  lifecycle column are `legacy`, and records with no published lifecycle stay `documented`.
  Schema v11 adds `form_factor`, `host_interface`, `protocols` and `sku_lifecycle` to
  adapters, DPUs and SuperNICs. It adds `sku_lifecycle` to switches, photonics and UFM,
  `replacement_parts` to InfiniBand records and `module_interfaces` to UFM appliances.
  LinkX QSA adapters and MFP7E fibers now use category `Accessory`, and LinkX per-length
  legacy OPNs are added to `legacy_opn`. Fix: `SN4600` is now the 200GbE 64x QSFP56
  model with EOL SKUs `MSN4600-VS2FC/RC`. Before, it repeated the SN4600C data.
  `site/build.py` reads the new fields unchanged. Validation: a completeness script found
  every one of the 132 linked hardware manuals with ≥1 record and every ordering-table
  OPN in the JSON. Limitations: 90 older PCIe adapter SKUs record only "PCIe card", because
  the tables give no bracket height class. CS7500, CS7520 and CS8500 are chassis-level
  records, because their manuals have no system ordering table. LinkX detail records were
  not re-compared field by field. Accepted modules are not recorded for the backfilled EoL
  switches.
- Report page: a global "Show EoL / retired" switch in the sticky navigation bar replaces
  the per-view retired options. While it is off (the default), retired products (EoL, end of
  support, legacy, no longer for sale) are hidden in every view: summary tiles and lead,
  category bars, the inventory trend (new `counts_current` per snapshot), latest changes,
  change history (changes to retired products are hidden with a count), catalog and speed
  matrix. The setting is kept in the address as `?retired=1`. Choosing "All statuses" or
  "Retired only" in the catalog, or opening a link with `status=all|retired`, turns it on.
  New status labels: pre-release, engineering sample, end of support. These `site/` changes
  reached `main` in commit `64a3394` (by mistake, together with the report correction).
  Before this entry, that commit had no changelog entry. Validation: Chromium check
  showed 261 of 409 records by default and 409 with the switch on, the URL parameter
  working, and no console errors.

- The report page speed matrix now classifies products by the speed of a single link
  (logical port) instead of the highest port or module speed. Devices appear in every
  speed they support, including breakouts, taken from `port_counts`, documented
  supported speeds and cage speeds. For example,
  SN5610 appears at 800G, 400G, 200G, 100G and 25G. LinkX products appear at the speed of
  each link they carry (`interface_speed`): twin-port 1.6T transceivers are 2×800G and
  move from 1.6T to 800G, and the 2×2×200G AOC splitters move to 200G. The matrix has no
  totals, since one device can appear in several rows. Catalog details show "Link speeds",
  and the `speed=` filter matches any supported link speed. Limitations: aggregate
  figures (e.g. "up to 1.6 Tb/s per GPU") are not used, and "up to" speeds do not imply
  lower ones. LinkX products no longer for sale have no link-level data and are left out.
  MCA4K00/MCA4K50 remain at 1.6T because the inventory describes them as one 1600G link. Validation: the build ran locally, and a Chromium check of
  rows, hover, cell-to-catalog filtering, details and dark/light layouts showed no
  console errors.
- The report page workflow now links `index.html` to `data.js?v=<content hash>`. A browser
  can no longer combine a fresh page with a cached `data.js` from an earlier build (GitHub
  Pages caches files for 10 minutes), which had shown Polish category labels and "do … m"
  reach values on the English page.
- Hardware report page (https://pi4-dev.github.io/nvidia-networking/) is now in English,
  including category and status labels, dates, the workflow name and `site/build.py`
  output. The catalog hides retired products (EoL, legacy, no longer for sale) by default
  with the new "Current" status filter. "All statuses" or "Retired only" shows them, and
  clicking a category bar in the overview shows all of its records. Filter links are now
  `#catalog&cat=…&status=all|retired&q=…`, which replaces the Polish `#katalog&kat=…`
  anchors. Validation: the build ran locally, and a Chromium check showed 99 of 135
  records by default, 135 with "All statuses", 36 with "Retired only", working hash
  filters and no console errors.
- Inventory snapshot 2026-11-28 (schema v10, unchanged; report
  `2026/11/nvidia_interconnects_2026-11-28.md`): DPU `BlueField-4 DPU` is now sourced from its
  new hardware user guide (`bf4dpu`, first public release November 2026). It gains NVIDIA OPNs
  `900-9D4B4-00CW-AA0` (B4240, air-cooled) and `900-9D4B4-00CW-SA0` (B4240L, liquid-cooled),
  both lifecycle Prototype. `module_interfaces` changes from QSFP112 (count unknown, 800Gb/s)
  to 2x QSFP112 at 400Gb/s per port (400GbE default / NDR). `port_interface_compatibility`
  now cites the Supported Interfaces page, lists `400GbE` and `400Gb/s NDR`, and drops the DGX
  Rubin scope note. The specifications page shows B4240L as `900-9D4C4-00CW-SA0`; the ordering
  and interface tables' OPN is recorded. No products added or removed. `network_equipment.md`
  and `.xlsx` updated. Validation: JSON diff shows only the BlueField-4 DPU row and its
  interface record. Limitations: EoL/Quantum-2 switch SKUs, legacy/OCP adapters,
  BlueField-2 and accessory kits remain out of scope; LinkX attributes not fully
  machine-compared.
- Inventory snapshot 2026-11-25 (schema v10, unchanged; report
  `2026/11/nvidia_interconnects_2026-11-25.md`): added Quantum-X800 InfiniBand switch
  `Q3300-LD` (`920-9B36F-00NX-GS0`; 3U, 144x 800Gb/s XDR over 72 flat-top RHS OSFP cages plus
  one OSFP FNM port, 400/800Gb/s per port, NDR not supported, 115.2 Tb/s, 100% liquid-cooled,
  48VDC bus bar), from the Q3xxx XDR switch manual v1.6 (November 2026). Its cages are stored
  as `OSFP-flattop` in `module_interfaces` and `port_interface_compatibility`. No products
  removed or changed. `network_equipment.md` and `.xlsx` updated. The report
  manual count is corrected from 101 to 96. Validation: JSON diff shows only the Q3300-LD row
  and its interface record. Limitations: EoL/Quantum-2 switch SKUs,
  legacy/OCP adapters and accessory kits remain out of scope; LinkX attributes not fully
  machine-compared.
- Inventory snapshot 2026-11-16 (schema v10, unchanged; report
  `2026/11/nvidia_interconnects_2026-11-16.md`): LinkX transceiver `MMS4X90-NR` now has
  NVIDIA OPN `980-9IB70-00YL00` and legacy OPN `MMS4X90-NR` (previously empty), taken from
  the product's "Ordering Information v1.0" page. The main ordering page still shows the
  MMS4X50-NM OPN and was not used. No products added or removed. `network_equipment.md` and `.xlsx` updated.
  Limitations: EoL/Quantum-2 switch SKUs, legacy/OCP adapters and accessory kits remain
  out of scope; LinkX attributes not fully machine-compared.
- Inventory snapshot 2026-11-12 (schema v10, unchanged; report
  `2026/11/nvidia_interconnects_2026-11-12.md`): Spectrum-6 CPO switches `SN6810-LD`
  (`920-9N64K-00LI-GC0`, 128 ports) and `SN6800-LD` (`920-9N67K-00LA-GC0`, 512 ports) now list
  MMC-16 rather than MMC-12 fiber connectors in `connectors`, `description`,
  `module_interfaces` and `port_interface_compatibility`. The SN6000 manual (updated
  2026-11-04) gives MMC-16; port counts, speeds and throughput are unchanged. No products
  added or removed. `network_equipment.md` and `.xlsx` are updated. The SN2201-SN6000
  ordering tables are now available as HTML, and their in-scope OPNs match the inventory. Limitations: EoL switch SKUs, legacy/OCP adapters and accessory kits remain
  out of scope; LinkX attributes not fully machine-compared.
- Inventory snapshot 2026-11-10 (schema v10, unchanged; report
  `2026/11/nvidia_interconnects_2026-11-10.md`): added LinkX transceivers `MMA4Z00-NS`
  (finned OSFP, OPN `980-9I510-00NS00`) and `MMA4Z00-NS-FLT` (flat-top OSFP, OPN
  `980-9I51A-00NS00`): 800G twin-port, 2x 400Gb/s 2xSR4, MPO-12/APC, MM, OM3 30 m / OM4 50 m,
  IB and ETH; both were listed on the LinkX index but missing from the inventory. No products
  removed or changed.
  `network_equipment.md` and `.xlsx` updated (Transceivers, All products, snapshot date;
  Search verified by recalculating in LibreOffice). Limitations: SN2201/SN3000-SN6000 switch
  OPNs could not be re-verified (no machine-readable ordering tables); legacy/OCP adapters and
  EoL switch SKUs remain out of scope; LinkX attributes not machine-compared.
- Inventory snapshot 2026-11-04 (schema v10, unchanged; report
  `2026/11/nvidia_interconnects_2026-11-04.md`): added DPU `BlueField-3 DPU Controller
  (B3220SH E-Series)` (OPNs `900-9D3C6-00CV-GA0`, `900-9D3C6-00CV-DA0`, `900-9D3C6-00SV-DA0`;
  2x QSFP112 200Gb/s), which the DPU/DOCA index already linked but the inventory lacked.
  No products removed or changed. `network_equipment.md` and `.xlsx`
  updated (DPU tab, All products, snapshot date; Search verified by recalculating in
  LibreOffice). Limitations: legacy/OCP adapters and EoL switch SKUs remain out of scope;
  LinkX attributes not machine-compared.
- Inventory snapshot 2026-11-02 (schema v10, unchanged; report
  `2026/11/nvidia_interconnects_2026-11-02.md`): added UFM Enterprise Gen 3.5 (XDR)
  appliance `MUA970` (OPN `920-9B020-00RI-0D0`, legacy `MUA9702H-2SFS`, 1U, 2x ConnectX-8
  400Gb/s InfiniBand), previously missing next to the tracked `MUA970D`. No other
  products added or removed. `network_equipment.md` and `.xlsx`
  updated for the new row and snapshot date. Limitations: legacy/OCP adapters and
  EoL switch SKUs remain out of scope; LinkX attributes not machine-compared.
- Inventory snapshot 2026-10-26 (schema v10, unchanged; report
  `2026/10/nvidia_interconnects_2026-10-26.md`): added SN2201 SKU `920-9N110-00R1-NC0`
  (legacy `MSN2201-CSMRC`) and the first published OPNs for Spectrum-6 `SN6600-LD`
  (`920-9N62F-00LI-GC1`), `SN6600` (`920-9N63F-00RI-3C0`), `SN6810-LD`
  (`920-9N64K-00LI-GC0`) and `SN6800-LD` (`920-9N67K-00LA-GC0`). No products added or
  removed. `network_equipment.md` and `.xlsx` patched for these rows
  and the snapshot date (Search verified by recalculating in LibreOffice). Limitations: the
  SN5000 and BlueField-3 PDF manuals returned 403 and were not compared; EoL SN3700 and
  SN4600 200GbE SKUs remain outside the inventory scope.
- Inventory snapshot 2026-10-25 (schema v10, unchanged; report
  `2026/10/nvidia_interconnects_2026-10-25.md`): captured published OPN / legacy OPN
  pairs for Skyway (`920-9B020-00FA-0D2` / `MGA100-HS2`) and the legacy ConnectX-4
  (`MCX455A-ECAT` -> `900-9X4AC-0016-ST0`), ConnectX-4 Lx (`MCX4121A-ACAT` ->
  `900-9X4B0-0053-0T1`) and ConnectX-5 (`MCX516A-CCAT` -> `900-9X5AD-0056-ST1`)
  adapters, which previously stored model-style part numbers only. No products added or
  removed. `network_equipment.md` and `.xlsx` patched for the
  Skyway row and snapshot date. Limitations: LinkX and several switch ordering tables
  were not machine-compared.
- Inventory snapshot 2026-10-24 (schema v10, unchanged; report
  `2026/10/nvidia_interconnects_2026-10-24.md`): removed Spectrum-6 `SN6200-LD` (no longer
  in the SN6000 manual) and ConnectX-8 `C8220` / OPN `900-9X81Q-00CV-ST0` (no longer in the
  ConnectX-8 ordering table, also dropped from the ConnectX-8 SuperNIC OPN list);
  corrected 404 source URLs for Skyway and the legacy ConnectX-4, 4 Lx and 5 adapters.
  `network_equipment.md` and `.xlsx` patched (rows, links, snapshot date; Search re-checked
  by recalculating in LibreOffice). Limitation: LinkX ordering tables were not machine-compared.
- Inventory snapshot 2026-10-23 (schema v10, unchanged; report
  `2026/10/nvidia_interconnects_2026-10-23.md`): applied the 2026-10-21 OPN additions
  that had not yet been written to `data/nvidia-interconnects.json` (XDR switch,
  ConnectX-7/8/9 and SuperNIC OPNs, C8180L Partner Cooled, C9220/C9210). New: MetroX-3 XC
  OPNs `920-9B020-00FA-0DZ`/`-6DZ` with legacy OPNs `MTQ8400-HS2R`/`-HS2RC`, status now
  `end_of_life`, 2x long-haul QSFP112 100Gb/s; Skyway-3 source URL moved to
  `/skyway3hw` (old URL returns 404). `network_equipment.md` and `.xlsx` patched for these
  rows; workbook tab order is now Info, All products, Search (Search was verified by
  recalculating in LibreOffice; not opened in Excel). Limitation: two PDF manual URLs
  were unreachable and not compared.
- Regenerated `network_equipment.md` and added `network_equipment.xlsx` from the schema v10
  inventory (snapshot 2026-10-20): one section/sheet per category for active products
  with Legacy OPN, NVIDIA OPN, interfaces/cages, fabric and a product link column;
  no-longer-for-sale LinkX items are excluded. The three legacy ConnectX adapters
  stay in a separate section. The workbook also has an `All products` sheet (every product in one filterable table)
  and a `Search` sheet (type text in B2 to list up to 200 matching products with links,
  using plain formulas that need no Excel 365 features). Search was verified by
  recalculating in LibreOffice; not opened in Excel.
- Inventory schema v10: every inventory row (LinkX summaries, transceivers, AOC,
  copper, switches, gateways, silicon photonics, DPUs, SuperNICs, adapters, UFM
  appliances) now has `category`, `model`, `status`, `legacy_opn`, `part_numbers`,
  `description` and a product `source_url`. Transceiver, AOC and copper rows carry
  `fabric_compatibility` (IB/ETH/NVL) in the row, replacing the removed
  `transceiver_fabric_compatibility` map and `transceiver_fields` list; this also
  fixes eight XDR/Ethernet transceiver variants (MMS4C10, MMS4C11, MMS4A00, MMS4A50)
  that were not found by the old lookup. Switches, gateways, DPUs, SuperNICs and
  adapters list `module_interfaces` (cage type, count, speed, pluggable). All 72
  LinkX summary rows (including 31 no-longer-for-sale) now include description,
  URL and, where the ordering page lists them, OPNs and legacy OPNs. Switch OPNs
  come from the SN2201, SN3420, SN4000 and SN5000 ordering pages (SN5600 is marked
  `end_of_life` per its lifecycle column); BlueField-3 DPU/SuperNIC and
  ConnectX-8/9 SuperNIC OPNs come from the hardware manuals. Limitations: SN6000,
  Quantum-X800, QM9700, Skyway, MetroX-3, BlueField-4 and ConnectX-6/7 rows have no
  published OPN in the sources and keep empty `part_numbers`; MMS4X90-NR is empty
  because its ordering page lists another product's OPN; accessory fibers/QSA
  adapters and many legacy products publish only model-style part numbers. Legacy
  OPN is null where no legacy column exists. `module_interfaces` counts/speeds are
  null where the manuals do not state them (for example QM9700 cage count, BlueField
  port counts).

### Fixed

- Fixed the 2026-09-30 inventory refresh regression after adding the MMS4A50 IHS/RHS variants: catalog `summary` counters are now synchronized with canonical rows.

### Added

- Speed matrix on the hardware report page: a table of current products by speed
  class (1.6T to 25G) and device type. The speed class is the highest per-port speed;
  for LinkX it is the module speed, so a twin-port 1.6T module counts as 1.6T. Cells are
  shaded by count, list their models on hover and open the catalog filtered by type,
  speed and fabric (new `speed=` and `fabric=` link parameters, removable filter
  pills). Matrix filters are All fabrics / Ethernet / InfiniBand and "Include retired".
  `site/build.py` derives the speed class and fabrics per record from `port_counts`,
  `module_interfaces`, `speed` and descriptions; SerDes lane rates are ignored. Catalog
  details show the speed class. Limitations: UFM appliances and records without a port
  speed (UFM software, Spectrum-X Ethernet Photonics, BlueField-4 STX) are listed under
  the matrix instead of counted. Records that state no fabric (e.g. BlueField-3 DPU)
  appear only under "All fabrics". Validation: the build ran locally, and a Chromium
  check covered the counts (86 current records), the hover list, cell-to-catalog
  filtering and links, fabric and retired toggles, dark/light/mobile layouts and no
  console errors.
- Hardware report page for GitHub Pages (`site/`, workflow `report-pages.yml`), published
  at https://pi4-dev.github.io/nvidia-networking/ in the same way as the `newsy` timeline.
  `site/build.py` (standard library only) turns `data/nvidia-interconnects.json`, its git
  history and the `20RR/MM/nvidia_interconnects_*.md` change reports into `site/data.js`.
  The Polish-language page shows summary tiles, inventory size per snapshot, counts per
  category, the latest changes and report, a searchable and sortable catalog (shareable
  `#katalog&kat=…&q=…` filters, row details with OPNs, interfaces, accepted modules and
  sources), a per-snapshot history of added, removed and changed products with the
  rendered report, and dataset notes and sources. It also offers `network_equipment.xlsx`
  for download. The page is rebuilt on every push to `main` that changes the inventory,
  reports, catalog files or `site/`, plus daily at 06:23 UTC. Limitations: history diffs
  are product-level (LinkX variants are compared together), schema migrations
  (2026-10-05, 2026-10-20) show many changed records, and the page appears only after the
  workflow reaches `main` and Pages uses "GitHub Actions" as its source. Validation: the
  build ran locally (135 records, 21 snapshots, 20 reports), and Chromium screenshots in
  dark, light and mobile layouts showed no console errors.
- 2026-10-12 inventory refresh (schema v9 unchanged): added the MMS4B10-XM IHS/TRO
  OSFP-finned 1600G transceiver (OPN `980-9IAJ0-00XM01`, SMF, 500 m, Ethernet)
  and the UFM Enterprise Gen 3.0 NDR appliance MUA960B (`920-9B020-00RA-0D0`).
  Summary counters were checked against the rows by script.
- Inventory schema v9 (commit `7b33a60`, 2026-10-05) adds required `status`,
  `part_numbers` and `source_url` metadata to InfiniBand records,
  `supported_speeds` to pluggable interface metadata, and the Skyway-3
  InfiniBand-to-Ethernet gateway. The 2026-10-06 refresh (commit `9d0e3a1`)
  added the UFM Cyber-AI Gen 4.5 appliance MUA975.

## Maintaining this file

- Update `Unreleased` in the same commit as each meaningful report page, catalog,
  dataset, dependency, deployment, documentation or workflow change.
- Use applicable categories: `Added`, `Changed`, `Fixed`, `Security`, `Deprecated`,
  `Removed`. Omit empty categories and describe the user-visible effect concisely.
- When recording a version, move the accumulated entries into a dated section and
  leave `Unreleased` ready for subsequent changes. Documentation-only updates do not
  require a version.
- Preserve historical entries and dates. Correct factual errors explicitly; never
  record planned features as completed or tests as passed unless they actually ran
  successfully.

[Unreleased]: https://github.com/pi4-dev/nvidia-networking/commits/main
