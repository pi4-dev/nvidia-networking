# NVIDIA Networking Reference

A compact technical reference for current NVIDIA networking products used in AI, HPC, data center, and accelerated computing environments.

The repository contains a human-readable equipment catalog together with the normalized JSON dataset used as its source of truth.

**Hardware report:** [pi4-dev.github.io/nvidia-networking](https://pi4-dev.github.io/nvidia-networking/)
is a browsable report of the current inventory (retired products hidden by default in the catalog): summary, searchable catalog,
speed matrix, change history between snapshots and the change reports. GitHub Actions rebuilds it from
`site/` whenever the inventory or reports change on `main`, and daily as a fallback. To
preview locally, run `python3 site/build.py` and open `site/index.html`.

See [CHANGELOG.md](CHANGELOG.md) for version history and ongoing changes, and
[AGENTS.md](AGENTS.md) for the changelog maintenance instructions.

## Repository contents

```text
.
├── README.md
├── network_equipment.md
├── data/
│   └── nvidia-interconnects.json
└── site/                     # GitHub Pages hardware report (build.py, index.html)
```

### `network_equipment.md`

Generated catalog of all NVIDIA networking products in the inventory, including EoL, legacy and no-longer-for-sale ones (each category lists current products first, then a "Retired" subsection). It covers:

- Spectrum Ethernet switches
- Quantum / Quantum-X InfiniBand switches and appliances
- Silicon Photonics platforms
- BlueField DPUs
- Ethernet SuperNICs
- UFM management products
- NVIDIA LinkX transceivers
- NVIDIA LinkX copper, optical, and adapter interconnects

Not inventoried, by decision of the repository owner (2026-12-22): field-replaceable units of switches and appliances (fans, PSUs, rail kits, power cords, laser sources) and the UFM software manuals. The replacement parts already recorded for CS7500/CS8500 stay.

The file is intended for quick technical lookup and comparison.

### `data/nvidia-interconnects.json`

Normalized machine-readable source dataset used to build the catalog.

It contains structured information such as:

- product family and model
- interface speed and protocol
- connector and port configuration
- throughput
- optical medium and wavelength
- supported reach
- cable-side interface layout
- NVIDIA part numbers
- compatibility information
- source URLs
- product status

The dataset also preserves selected inconsistencies found in NVIDIA source documentation instead of silently normalizing conflicting values.

## Data model

The JSON dataset is versioned using the `schema_version` field.

Current schema highlights include normalized transceiver attributes for:

```text
interface_count
interface_speed
interface_type
medium_SM_MM
reach
part_numbers
```

Since schema v11, network adapters are one record per ordering SKU (legacy OPN / NVIDIA SKU) with `form_factor`, `host_interface` and `protocols`. Switch, DPU, SuperNIC, photonics and UFM records carry `sku_lifecycle` (NVIDIA OPN → lifecycle).

Products are primarily identified by:

```text
scope + model
```

Formatting and ordering changes are not intended to be treated as product changes.

## Product status

Every record has a `status`. Current statuses: `MP`, `active`, `pre_release`, `engineering_sample`, `prototype`, `planned`, `documented` (no lifecycle published). Retired statuses: `end_of_life`, `end_of_support`, `legacy`, `no_longer_for_sale`.

`network_equipment.md` and `network_equipment.xlsx` list all products with a Status column. The hardware report page hides retired products in every view until "Show EoL / retired" is switched on (`?retired=1`).

## Source of truth

The canonical dataset in this repository is:

[`data/nvidia-interconnects.json`](data/nvidia-interconnects.json)

The Markdown catalog is derived from that dataset:

[`network_equipment.md`](network_equipment.md)

When updating the repository, changes should normally be made to the normalized dataset first and then reflected in the generated catalog.

## Primary upstream sources

The dataset is built from public NVIDIA networking documentation, including:

- NVIDIA Ethernet Switching
- NVIDIA InfiniBand Switching
- NVIDIA LinkX Interconnect documentation
- NVIDIA Silicon Photonics
- NVIDIA BlueField DPU documentation
- NVIDIA Ethernet SuperNIC documentation

Exact source URLs are stored in the JSON dataset and referenced from the generated Markdown catalog.

## Typical use cases

This repository can be used for:

- quick comparison of NVIDIA networking hardware
- AI factory and HPC fabric design work
- Ethernet vs. InfiniBand equipment selection
- LinkX transceiver and cable compatibility analysis
- automation and inventory tooling
- detecting portfolio and specification changes over time
- feeding structured product data into scripts, dashboards, or documentation pipelines

## Update principles

When refreshing the dataset:

1. Prefer NVIDIA primary documentation.
2. Preserve model identity across formatting changes.
3. Do not treat record ordering as a semantic change.
4. Keep conflicting upstream specifications visible in notes when they cannot be resolved reliably.
5. Update the snapshot metadata.
6. Regenerate `network_equipment.md` from the normalized JSON source.

## Disclaimer

This is an independent technical reference and is not an official NVIDIA repository.

Product specifications can change. For procurement, deployment, or compatibility decisions, verify the relevant NVIDIA product documentation and ordering information.
