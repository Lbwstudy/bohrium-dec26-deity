# 实验方案可行性审查 — Domain Rules (`challenge-2e2c5820`)

## 1. 4-State Resource Readiness
| State | Meaning | Blocking? |
|---|---|---|
| `available` | On-hand & within calibration | No |
| `outsourceable` | External core/vendor available | Conditional (lead time) |
| `needs_procurement` | Must purchase before run | Conditional (budget + lead time) |
| `unavailable` | Neither on-hand nor procurable | Yes (`FAIL`) |

## 2. Ethics & Safety Routing
- `human` / `personal_data` -> IRB / Ethics Committee approval required.
- `animal` -> IACUC approval required.
- `biohazard` / `hazardous_chemical` -> EHS / Biosafety level sign-off required.
