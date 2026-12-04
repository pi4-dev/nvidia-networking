# Changelog

Notable changes to this repository, newest first.
Entries describe implemented behavior and its effect on users. Proposed work belongs
in issues or planning documents.

`Unreleased` tracks changes not yet assigned to a version, including changes already
on `main`.

## [Unreleased]

### Changed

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
