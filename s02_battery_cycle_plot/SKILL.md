---
name: battery-cycle-plotting-skill
description: Parse electrochemical battery test CSV records and JSON specifications to compute specific capacity, retention, and Coulombic efficiency, and generate publication-ready editable SVG cycling figures while handling missing cycles honestly.
---

# Battery Charge–Discharge & Cycling Performance Skill (`battery-cycle-plotting-skill`)

Convert raw battery test CSV logs and a JSON specification into a clean two-panel editable SVG (`figure.svg`) + 300 DPI preview (`figure.png`) + `result.json`.

## Usage
```bash
python3 plot_cycles.py <数据.csv> <要求.json> <输出目录>
```
*(Also runnable as `python3 scripts/plot_cycles.py <数据.csv> <要求.json> <输出目录>`.)*

## Key Rules
1. **Step Classification**: Detect charge vs discharge from step/state column (`chg`/`charge`/`充电` vs `dchg`/`discharge`/`放电`, skipping `rest`) or current sign (`I > 0` vs `I < 0`).
2. **Unit & Mass Normalization**: Convert active mass (`mg`/`ug`/`g`) to `g` and capacity (`Ah`/`mAh`) to `mAh g⁻¹` (never double-divide if input is already `mAh/g`).
3. **Config-Exact Metrics**: Compute capacity retention strictly relative to `retention_base_cycle` and CE strictly per `ce_definition` (`discharge/charge` or `charge/discharge`).
4. **Honest Missing Data**: Break lines at missing cycles (`NaN`); never fabricate or interpolate missing measurements.

## Boundaries
- Supports standard CSV logs and config JSONs; does not parse proprietary binary cycler formats.
