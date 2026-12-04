# Changelog

Notable changes to this repository and `compatibility-validator`, newest first.
Entries describe implemented behavior and its effect on users. Proposed work belongs
in issues or planning documents.

`Unreleased` tracks changes after the latest recorded milestone, including changes
already on `main`. Dated `-dev` entries identify development milestones, not stable
releases. Historical dates below come from their referenced commits. The `v0.01`,
`v0.02`, `v0.03`, `v0.04` and `v0.05` branches preserve earlier repository states.

## [Unreleased]

### Changed

- The report page speed matrix now classifies products by the speed of a single link
  (logical port) instead of the highest port or module speed. Devices appear in every
  speed they support, including breakouts, taken from `port_counts`, documented
  supported speeds, cage speeds and compatibility-validator port modes. For example,
  SN5610 appears at 800G, 400G, 200G, 100G and 25G. LinkX products appear at the speed of
  each link they carry (`interface_speed`): twin-port 1.6T transceivers are 2×800G and
  move from 1.6T to 800G, and the 2×2×200G AOC splitters move to 200G. The matrix has no
  totals, since one device can appear in several rows. Catalog details show "Link speeds",
  and the `speed=` filter matches any supported link speed. Limitations: aggregate
  figures (e.g. "up to 1.6 Tb/s per GPU") are not used, and "up to" speeds do not imply
  lower ones. LinkX products no longer for sale have no link-level data and are left out.
  MCA4K00/MCA4K50 remain at 1.6T because both the inventory and the validator describe
  them as one 1600G link. Validation: the build ran locally, and a Chromium check of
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
  and interface tables' OPN is recorded. No products added or removed. The validator's
  BlueField-4 DPU profile now states 2 QSFP112 cages and the new source. `network_equipment.md`
  and `.xlsx` updated. Validation: JSON diff shows only the BlueField-4 DPU row and its
  interface record; profile/catalog consistency checked with a script; validator tests did
  not run because PyPI (`fastapi`, `pydantic`) is unreachable in this environment. Limitations: EoL/Quantum-2 switch SKUs, legacy/OCP adapters,
  BlueField-2 and accessory kits remain out of scope; LinkX attributes not fully
  machine-compared.
- Inventory snapshot 2026-11-25 (schema v10, unchanged; report
  `2026/11/nvidia_interconnects_2026-11-25.md`): added Quantum-X800 InfiniBand switch
  `Q3300-LD` (`920-9B36F-00NX-GS0`; 3U, 144x 800Gb/s XDR over 72 flat-top RHS OSFP cages plus
  one OSFP FNM port, 400/800Gb/s per port, NDR not supported, 115.2 Tb/s, 100% liquid-cooled,
  48VDC bus bar), from the Q3xxx XDR switch manual v1.6 (November 2026). Its cages are stored
  as `OSFP-flattop` in `module_interfaces` and `port_interface_compatibility`. No products
  removed or changed. The validator gained a Q3300-LD device profile (72x twin-port OSFP,
  flat-top modules only, 2x800G XDR). `network_equipment.md` and `.xlsx` updated. The report
  manual count is corrected from 101 to 96. Validation: JSON diff shows only the Q3300-LD row
  and its interface record; validator tests did not run because PyPI (`fastapi`,
  `pydantic`) is unreachable in this environment. Limitations: EoL/Quantum-2 switch SKUs,
  legacy/OCP adapters and accessory kits remain out of scope; LinkX attributes not fully
  machine-compared.
- Inventory snapshot 2026-11-16 (schema v10, unchanged; report
  `2026/11/nvidia_interconnects_2026-11-16.md`): LinkX transceiver `MMS4X90-NR` now has
  NVIDIA OPN `980-9IB70-00YL00` and legacy OPN `MMS4X90-NR` (previously empty), taken from
  the product's "Ordering Information v1.0" page. The main ordering page still shows the
  MMS4X50-NM OPN and was not used. No products added or removed; validator unchanged
  (its MMS4X90-NR profile stores no OPN). `network_equipment.md` and `.xlsx` updated.
  Limitations: EoL/Quantum-2 switch SKUs, legacy/OCP adapters and accessory kits remain
  out of scope; LinkX attributes not fully machine-compared.
- Inventory snapshot 2026-11-12 (schema v10, unchanged; report
  `2026/11/nvidia_interconnects_2026-11-12.md`): Spectrum-6 CPO switches `SN6810-LD`
  (`920-9N64K-00LI-GC0`, 128 ports) and `SN6800-LD` (`920-9N67K-00LA-GC0`, 512 ports) now list
  MMC-16 rather than MMC-12 fiber connectors in `connectors`, `description`,
  `module_interfaces` and `port_interface_compatibility`. The SN6000 manual (updated
  2026-11-04) gives MMC-16; port counts, speeds and throughput are unchanged. No products
  added or removed. The validator accepts the `MMC-16` connector family, and both device
  profiles use it. `network_equipment.md` and `.xlsx` are updated. The SN2201-SN6000
  ordering tables are now available as HTML, and their in-scope OPNs match the inventory.
  Validation: catalog and profile schema checks pass, and 68 unit tests pass. The
  `test_validator` module did not run because `fastapi` is not installed in this
  environment. Limitations: EoL switch SKUs, legacy/OCP adapters and accessory kits remain
  out of scope; LinkX attributes not fully machine-compared.
- Inventory snapshot 2026-11-10 (schema v10, unchanged; report
  `2026/11/nvidia_interconnects_2026-11-10.md`): added LinkX transceivers `MMA4Z00-NS`
  (finned OSFP, OPN `980-9I510-00NS00`) and `MMA4Z00-NS-FLT` (flat-top OSFP, OPN
  `980-9I51A-00NS00`): 800G twin-port, 2x 400Gb/s 2xSR4, MPO-12/APC, MM, OM3 30 m / OM4 50 m,
  IB and ETH; both were listed on the LinkX index but missing from the inventory. No products
  removed or changed. The validator device profiles gained both transceivers.
  `network_equipment.md` and `.xlsx` updated (Transceivers, All products, snapshot date;
  Search verified by recalculating in LibreOffice). Limitations: SN2201/SN3000-SN6000 switch
  OPNs could not be re-verified (no machine-readable ordering tables); legacy/OCP adapters and
  EoL switch SKUs remain out of scope; LinkX attributes not machine-compared; validator tests
  not run.
- Inventory snapshot 2026-11-04 (schema v10, unchanged; report
  `2026/11/nvidia_interconnects_2026-11-04.md`): added DPU `BlueField-3 DPU Controller
  (B3220SH E-Series)` (OPNs `900-9D3C6-00CV-GA0`, `900-9D3C6-00CV-DA0`, `900-9D3C6-00SV-DA0`;
  2x QSFP112 200Gb/s), which the DPU/DOCA index already linked but the inventory lacked.
  No products removed or changed; validator unchanged. `network_equipment.md` and `.xlsx`
  updated (DPU tab, All products, snapshot date; Search verified by recalculating in
  LibreOffice). Limitations: legacy/OCP adapters and EoL switch SKUs remain out of scope;
  LinkX attributes not machine-compared; validator tests not run.
- Inventory snapshot 2026-11-02 (schema v10, unchanged; report
  `2026/11/nvidia_interconnects_2026-11-02.md`): added UFM Enterprise Gen 3.5 (XDR)
  appliance `MUA970` (OPN `920-9B020-00RI-0D0`, legacy `MUA9702H-2SFS`, 1U, 2x ConnectX-8
  400Gb/s InfiniBand), previously missing next to the tracked `MUA970D`. No other
  products added or removed; validator unchanged. `network_equipment.md` and `.xlsx`
  updated for the new row and snapshot date. Limitations: legacy/OCP adapters and
  EoL switch SKUs remain out of scope; LinkX attributes not machine-compared; validator
  tests not run.
- Inventory snapshot 2026-10-26 (schema v10, unchanged; report
  `2026/10/nvidia_interconnects_2026-10-26.md`): added SN2201 SKU `920-9N110-00R1-NC0`
  (legacy `MSN2201-CSMRC`) and the first published OPNs for Spectrum-6 `SN6600-LD`
  (`920-9N62F-00LI-GC1`), `SN6600` (`920-9N63F-00RI-3C0`), `SN6810-LD`
  (`920-9N64K-00LI-GC0`) and `SN6800-LD` (`920-9N67K-00LA-GC0`). No products added or
  removed; validator unchanged. `network_equipment.md` and `.xlsx` patched for these rows
  and the snapshot date (Search verified by recalculating in LibreOffice). Limitations: the
  SN5000 and BlueField-3 PDF manuals returned 403 and were not compared; EoL SN3700 and
  SN4600 200GbE SKUs remain outside the inventory scope; validator tests not run.
- Inventory snapshot 2026-10-25 (schema v10, unchanged; report
  `2026/10/nvidia_interconnects_2026-10-25.md`): captured published OPN / legacy OPN
  pairs for Skyway (`920-9B020-00FA-0D2` / `MGA100-HS2`) and the legacy ConnectX-4
  (`MCX455A-ECAT` -> `900-9X4AC-0016-ST0`), ConnectX-4 Lx (`MCX4121A-ACAT` ->
  `900-9X4B0-0053-0T1`) and ConnectX-5 (`MCX516A-CCAT` -> `900-9X5AD-0056-ST1`)
  adapters, which previously stored model-style part numbers only. No products added or
  removed; validator unchanged. `network_equipment.md` and `.xlsx` patched for the
  Skyway row and snapshot date. Limitations: LinkX and several switch ordering tables
  were not machine-compared; the validator tests were not run.
- Inventory snapshot 2026-10-24 (schema v10, unchanged; report
  `2026/10/nvidia_interconnects_2026-10-24.md`): removed Spectrum-6 `SN6200-LD` (no longer
  in the SN6000 manual) and ConnectX-8 `C8220` / OPN `900-9X81Q-00CV-ST0` (no longer in the
  ConnectX-8 ordering table, also dropped from the ConnectX-8 SuperNIC OPN list);
  corrected 404 source URLs for Skyway and the legacy ConnectX-4, 4 Lx and 5 adapters. The
  validator device profile `ethernet:SN6200-LD` was removed accordingly.
  `network_equipment.md` and `.xlsx` patched (rows, links, snapshot date; Search re-checked
  by recalculating in LibreOffice). Limitation: the validator test suite could not be run
  here (pytest/pydantic unavailable offline); LinkX ordering tables were not machine-compared.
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
- The validator requires schema 10 and validates the new columns strictly
  (`legacy_opn` may be null, other general columns may not be missing).

- Pinned the `0.06-dev` milestone and comparison links to its implementation
  commit, keeping subsequent development separate.
- Regression coverage now includes 48 frontend tests and 113 backend tests.
  Connection dropdown filtering was also checked against the live API with the
  bundled MQM9700, DGX B200 and SN5600 port profiles.

### Fixed

- compatibility-validator rejected the whole catalog from inventory snapshot 2026-11-16 on,
  because transceiver `MMS4X90-NR` gained OPN `980-9IB70-00YL00` while its profile in
  `device-profiles.json` kept an empty SKU list ("SKU profile must match the canonical
  part numbers"). The 2026-11-16 entry's statement that the validator needed no change
  was wrong. The profile now lists that OPN; the validator loads the catalog again, and
  its unit tests pass (117 tests; 5 errors before the fix).

- Fixed validator startup on `main`: the `Copper|MCA7K10|IHS-to-2xRHS` SKU profile
  listed no SKUs while the catalog (2026-10-12 refresh) lists three OPNs, so the
  catalog was rejected. The profile now lists `980-9IAO5-00X001`, `-00X01A` and
  `-00X002` with unknown lengths.
- Validator README and DATA_MODEL now describe the current schema.
- Validation: 103 backend unit tests (validator excluding the HTTP API class,
  features, cabling, topology, project map) pass, including new tests for the
  general columns, interface facts and schema-version rejection. `APITests` and the
  frontend tests could not be run here (FastAPI/pytest/npm dependencies are
  unavailable offline).

- Fixed validator startup with the schema v9 inventory: switch/appliance rows
  now accept the optional `status`, `part_numbers` and `source_url` fields,
  validating source URLs and rejecting duplicate part numbers, while unknown
  fields remain rejected. Previously the whole catalog was rejected, so the
  service returned 503 and backend tests failed at import. Devices without
  interface metadata now keep their row source URL. Corrected the
  port-interface summary counter from 28 to 29 after the Skyway-3 addition.
  Verified with 113 backend tests, 48 frontend tests and the HTTP smoke test
  against a local server; the Docker smoke test was not run locally.

- Fixed production startup on hosts whose repository files are not readable by container UID/GID `10001:10001`: the default Compose no longer overlays the image-owned `/data` and `/profiles` files with host bind mounts. Host-backed live reload remains available through the explicit `docker-compose.live-data.yml` override and requires matching host read/traverse permissions.

- Fixed validator startup after the 2026-10-01 inventory expansion by adding strict schema validation for the new `network_adapters` and `ufm_appliances` catalog tables. Corrected the port-interface summary to 28 records and made device-count regression checks derive from canonical catalog/profile IDs instead of the stale fixed value 33. Coverage verifies the new row types, source URLs, part-number lists and summary counters while retaining top-level `extra="forbid"` protection.

- Fixed the 2026-09-30 inventory refresh regression after adding the MMS4A50 IHS/RHS variants: catalog `summary` counters are now synchronized with canonical rows, and regression coverage derives interconnect totals while explicitly validating all summary counters.
- Fixed container startup for the non-root runtime user by assigning copied application and bundled data files to UID/GID `10001:10001` during the image build. This prevents `PermissionError` while importing `/app/app/__init__.py` when restrictive source-file permissions are present in the Docker build context.
- Connection A ↔ B module/cable and termination lists now use the existing
  host-port evaluator separately for A and B, including exact hardware, observed
  identity, mode and fabric. Known incompatible and retired products are hidden
  by default, with an explicit diagnostic toggle. Unknown compatibility remains
  labeled and requires complete connection validation.
- Port-selection changes refresh the candidates, clear rejected selections and
  prevent stale responses or API failures from exposing the full catalog.
  Valid saved/shared selections and assistant proposals retain their PN and
  termination; automatic cable copying to B respects B's filtered list.

### Added

- "What fits" on the hardware report page: expanding a device in the catalog lists the
  active LinkX modules and cables that fit each of its profiled port groups. Expanding a
  LinkX product lists the device ports it fits, including DGX systems and MQM9700-NS2F
  profiles. Chips link between the two. Results come from compatibility-validator's own
  rules (`LiveCatalog` and `evaluate`, the host-port fit used by its API) at build time,
  so the page and the validator agree. Every fit is currently `conditional`: cage, OSFP
  mechanics, fabric, mode and capacity pass, but electrical lanes, lane rate and FEC are
  not documented. Products that cannot be confirmed are listed separately with the
  missing data; incompatible products are hidden. The report workflow installs the
  validator's hash-locked dependencies (a block `run:` keeps the `:all:` flag valid in
  YAML) and also rebuilds on validator app or data changes. If the validator rejects the catalog, the page says compatibility data is
  unavailable and the build logs a warning. Limitations: only one host port is checked
  (not complete A-to-B links), devices without a pluggable port profile (UFM, BlueField-4
  STX, CPO switches) show no list, and the 107 fits and 209 unconfirmed results cover
  39 port groups. Validation: the build ran with the locked dependencies on Python 3.12;
  a Chromium check of device→LinkX and LinkX→device lists, navigation between them,
  the CPO and no-profile messages showed no console errors.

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
  Validator tests could not be run in this environment (dependencies
  unavailable); summary counters were checked against the rows by script.
- Inventory schema v9 (commit `7b33a60`, 2026-10-05) adds required `status`,
  `part_numbers` and `source_url` metadata to InfiniBand records,
  `supported_speeds` to pluggable interface metadata, and the Skyway-3
  InfiniBand-to-Ethernet gateway. The 2026-10-06 refresh (commit `9d0e3a1`)
  added the UFM Cyber-AI Gen 4.5 appliance MUA975. Skyway-3 has no explicit
  port profile yet, so its link compatibility remains `unknown`.

## [0.06-dev] - 2026-09-23

### Added

- Interactive project connection map with device nodes, cable/harness assemblies,
  one shared breakout head and separate physical branch terminations. Selecting
  a cable or line exposes ordering PNs, modes, installation data and validation.
- Physical cage inventory with native port markings, occupied/free ordinals,
  exact-board capacity and logical interfaces within an explicitly selected mode.
  Duplicate and out-of-range assignments remain visible; unresolved or conflicting
  device/profile identities never imply free capacity.
- Device/fabric/result/text filters, zoom, scrolling, keyboard selection and a
  connection button list. Large maps page 40 assemblies and cage grids page 64
  ordinals, while occupancy counters retain whole-project scope.
- Revision-consistent `POST /api/project/map`, sharing project input limits and
  validation. Draft edits and catalog changes cancel pending map responses and
  clear old details. The map adds no persisted project fields or dependencies.

### Changed

- Project allocation conflicts are highlighted separately from individual
  connection compatibility. Unmapped logical interfaces never count as spare
  physical cages; free capacity describes this project, not live discovery.
- Regression coverage increased to 110 backend and 40 frontend tests. The HTTP
  smoke test also checks map topology, exact cage counts and logical head links;
  existing cabling PDF/XLSX exports remain covered.
- Preserved the current repository state, including the September 23 catalog
  refresh, in `v0.05` before beginning map development on `main` (`0.06-dev`).
- Recorded the earlier September 23 inventory/report refresh (commits `2423116`,
  `194bc04` and `8035ee9`): Spectrum-X Ethernet Photonics availability was updated
  in the catalog and generated reference; no validator rule change was included.
- Pinned the `0.05-dev` milestone and comparison links to its implementation
  commit, so future changes on `main` remain distinguishable.

Previous state: branch [`v0.05`](https://github.com/pi4-dev/nvidia-networking/tree/v0.05),
commit [`8035ee9`](https://github.com/pi4-dev/nvidia-networking/commit/8035ee9ecb537f1738af2a95ac469a5dfece50ff).

Reference: commit [`1f6b729`](https://github.com/pi4-dev/nvidia-networking/commit/1f6b729cfa32bb77187a2f73e0023378d1acd701).

## [0.05-dev] - 2026-09-22

### Added

- Cabling plans with rack/U locations, native port markings, stable and editable
  cable IDs, per-branch installation rows, and labels for both ends. Complete
  breakouts share one head label per physical connector.
- A4 installation-plan and cut-out label PDFs, plus XLSX with separate plan and
  label worksheets. Exports retain catalog revision, application version,
  provisional status and installation declarations.
- Installed/checked controls in the project GUI and JSON metadata for locations,
  labels, cable IDs, progress and notes. Existing project JSON remains supported.
- Revision-aware cabling API routes, a ready-to-edit installation example, and
  bundled DejaVu Sans with its license for self-contained PDF generation.
- Repository changelog with reconstructed history from the `v0.01` baseline through
  `0.04-dev`, linked from both READMEs.
- Changelog maintenance instructions in `AGENTS.md` so future repository changes
  include their history entry in the same commit.

### Changed

- Installation confirmations are bound to the physical definition, including
  rack/port markings, cable ID, PN and effective length. Changes invalidate stale
  confirmations; installer declarations never upgrade compatibility.
- Missing installation details remain explicit, and unresolved compatibility
  keeps documents provisional. Optical module PNs remain separate from the
  labeled fiber/harness PN; cut-out labels use variable-size cards, not a
  pre-cut adhesive-stock template.
- Project JSON and browser drafts retain installation metadata. Point-to-point
  CSV export rejects nonempty cabling metadata to prevent silent data loss;
  PDF/XLSX files are snapshots and XLSX edits cannot be reimported.
- ReportLab/openpyxl and their dependencies are pinned with hashes. Export
  concurrency is bounded; spreadsheet strings remain literal and PDF text is
  escaped. Exports generate in memory without runtime network requests.
- Regression coverage increased to 97 backend and 32 frontend tests, verified
  with a clean runtime dependency installation. The HTTP smoke test now checks
  the cabling plan and all PDF/XLSX downloads. PDF and worksheet previews were
  visually reviewed, including Polish text and long paginated PDF rows.

Previous state: branch [`v0.04`](https://github.com/pi4-dev/nvidia-networking/tree/v0.04),
commit [`231c96f`](https://github.com/pi4-dev/nvidia-networking/commit/231c96fe07230279edfe8817da89528c754ee4e5).

Reference: commit [`4b78e98`](https://github.com/pi4-dev/nvidia-networking/commit/4b78e9855fccaa96c4312c726d019d540b457154).

## [0.04-dev] - 2026-09-22

### Added

- Complete cable and optical breakout validation for one shared head and up to
  16 branches: explicit operating modes, termination and logical-link coverage,
  aggregate bandwidth, common FEC, and optical Tx/Rx lane mapping.
- Project validation for connections and complete breakouts, with physical device
  identities, cage allocation and detection of duplicate ports or conflicting
  hardware/runtime declarations.
- Consolidated BOM and project-wide inventory allocation, counting each physical
  assembly and shared head module once and reporting required, reused, to-buy and
  unused quantities.
- Breakout and project GUI workflows, saved browser drafts, complete JSON
  interchange, point-to-point CSV import/export, and BOM CSV export.
- Breakout/project APIs, documented limits and ready-to-edit JSON/CSV examples.

### Changed

- Incomplete single-leg or multi-connector selections remain required unknowns in
  projects. A valid individual branch does not approve the entire breakout.
- Scoped harness/interoperability evidence stays with the project; manufacturer
  and lab evidence remain distinct from hardware/firmware/OS qualification.
- Invalid or unresolved entries remain visible in a provisional BOM.
- Catalog refresh preserves unapplied JSON edits. Draft changes invalidate reports,
  and stale or unversioned imports require renewed physical mapping confirmation.
- Regression coverage increased to 83 backend and 27 frontend tests; the HTTP smoke
  test also exercises a complete breakout and project BOM.

Reference: commit [`674fad8`](https://github.com/pi4-dev/nvidia-networking/commit/674fad8f5d87413f81a02bfd342a0c2d14a67041).

## [0.03-dev] - 2026-09-21

### Added

- Exact board profiles with OPN/SKU/variant identity, observed PSID, firmware and OS
  context, dated manufacturer/lab sources, and actionable evidence gaps.
- Product-specific qualification results kept separate from technical compatibility.
- Connection assistant comparing cables and module–fiber–module assemblies by
  fabric, per-link bandwidth, minimum length, exact PNs and inventory reuse.
- Four sourced ConnectX-8 hardware profiles and 21 fiber ordering assemblies,
  without inventing missing PSIDs, firmware qualifications or FEC values.
- Hardware inspection and recommendation APIs, GUI workflows, configuration
  sharing, JSON reports and stale-response protection.

### Changed

- Assistant results expose exact SKU length, port orientation/settings, quantities,
  incomplete ordering evidence and bounded-search truncation.
- Regression coverage expanded to 58 backend and 17 frontend tests, with hardware
  inspection and recommendations included in the HTTP smoke test.

Snapshot: branch [`v0.03`](https://github.com/pi4-dev/nvidia-networking/tree/v0.03),
commit [`a2a41c6`](https://github.com/pi4-dev/nvidia-networking/commit/a2a41c6210a3267068daae0b387a31fa0c49cee2).

## [0.02-dev] - 2026-09-21

### Added

- Complete A–B connection checks for both cable ends and optical paths, using
  explicit per-cage modes, SKU lengths, optical parameters and common FEC.
- Rejected/retired-product diagnostics, saved and shared configurations, JSON
  result export and protection against obsolete browser responses.
- Structured data-model documentation and GitHub Actions regression/container
  checks: 34 backend tests, 11 frontend tests and an HTTP smoke test.

### Changed

- Split the application into strict contracts, catalog loading, validation rules,
  HTTP routes and browser modules.
- Expanded schema and cross-file validation for explicit hardware profiles. Failed
  reloads retain the last valid snapshot and expose ready/degraded catalog status.
- Missing required mechanical, electrical or optical evidence remains `unknown`;
  an exact cage match alone does not approve a complete connection.

Snapshot: branch [`v0.02`](https://github.com/pi4-dev/nvidia-networking/tree/v0.02),
commit [`d52782b`](https://github.com/pi4-dev/nvidia-networking/commit/d52782bd3ba8d282d1e999ba16b4f2073f501b67).

## [0.01] - 2026-09-19

This is the retrospectively named repository baseline. Its original FastAPI
metadata reported `0.5.0`; the snapshot label does not rewrite that historical value.

### Included in the baseline

- NVIDIA networking reference catalog, canonical JSON data and the web validator
  renamed from `bom-calculator` to `compatibility-validator`.
- Host-port compatibility filtering, explicit profile data and Docker Compose startup.
- Bounded input/schema checks, revision-aware caching, last-valid catalog fallback,
  minimal health responses and errors that omit internal exception details.
- Hardened container runtime and pinned Python dependencies with SHA-256 hashes
  and binary-only installation.

### Fixed

- Dockerfile `pip` command continuation that prevented the image from building.

Snapshot: branch [`v0.01`](https://github.com/pi4-dev/nvidia-networking/tree/v0.01),
commit [`6071fa9`](https://github.com/pi4-dev/nvidia-networking/commit/6071fa9f05b7ea5e116094f518fd4b6c15992867).

## Maintaining this file

- Update `Unreleased` in the same commit as each meaningful application, catalog,
  profile, dependency, deployment, documentation or workflow change.
- Use applicable categories: `Added`, `Changed`, `Fixed`, `Security`, `Deprecated`,
  `Removed`. Omit empty categories and describe the user-visible effect concisely.
- When recording the next version, move the accumulated entries into a dated
  section, leave `Unreleased` ready for subsequent changes, and keep the application
  version and READMEs consistent. Documentation-only updates do not require a bump.
- Preserve historical entries, dates and snapshot references. Correct factual
  errors explicitly; never record planned features as completed or tests as passed
  unless they actually ran successfully.

[Unreleased]: https://github.com/pi4-dev/nvidia-networking/compare/1f6b729cfa32bb77187a2f73e0023378d1acd701...main
[0.06-dev]: https://github.com/pi4-dev/nvidia-networking/compare/4b78e9855fccaa96c4312c726d019d540b457154...1f6b729cfa32bb77187a2f73e0023378d1acd701
[0.05-dev]: https://github.com/pi4-dev/nvidia-networking/compare/674fad8f5d87413f81a02bfd342a0c2d14a67041...4b78e9855fccaa96c4312c726d019d540b457154
[0.04-dev]: https://github.com/pi4-dev/nvidia-networking/compare/a2a41c6210a3267068daae0b387a31fa0c49cee2...674fad8f5d87413f81a02bfd342a0c2d14a67041
[0.03-dev]: https://github.com/pi4-dev/nvidia-networking/compare/d52782bd3ba8d282d1e999ba16b4f2073f501b67...a2a41c6210a3267068daae0b387a31fa0c49cee2
[0.02-dev]: https://github.com/pi4-dev/nvidia-networking/compare/6071fa9f05b7ea5e116094f518fd4b6c15992867...d52782bd3ba8d282d1e999ba16b4f2073f501b67
[0.01]: https://github.com/pi4-dev/nvidia-networking/tree/6071fa9f05b7ea5e116094f518fd4b6c15992867
