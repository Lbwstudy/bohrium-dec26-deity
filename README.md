# Bohrium AI Product Challenge (Dec 2026) — Deity Harbor Skill Portfolio

[![Harbor Compliant](https://img.shields.io/badge/Harbor-10%2F10_Verified-brightgreen)](#verification)
[![UTF-8 Text Only](https://img.shields.io/badge/Package-UTF--8_Text_Only-blue)](#architecture)

A curated portfolio of **10 reproducible, source-grounded Harbor Skills** built for the **Bohrium AI Product Challenge (2026-12)**, organized into three research engineering suites.

## 1. Experiment Design & Constraint Suite
| Skill Directory | Challenge | Core Capabilities |
|---|---|---|
| [`d04_exp_feasibility_eval`](./d04_exp_feasibility_eval) | 实验方案资源与风险可行性审查 (`challenge-2e2c5820`) | 7-constraint audit, 4-state resource readiness, independent cost/time arithmetic, ethics/safety routing, strict `MISSING_INFO` separation |
| [`d08_exp_param_optim`](./d08_exp_param_optim) | 实验参数的约束优化 (`challenge-ec02b694`) | Finite-domain & coupled-constraint solver, Pareto frontier ranking, minimum-relaxation conflict repair |
| [`d03_exp_protocol_design`](./d03_exp_protocol_design) | 实验方案生成与优化 (`challenge-cf1995b5`) | 6-element schedulable protocol generation across 3 versioned candidate plans |

## 2. Federated Literature Intelligence Suite
| Skill Directory | Challenge | Core Capabilities |
|---|---|---|
| [`d01_multi_db_search`](./d01_multi_db_search) | 多数据库联合检索 (`challenge-5c918ff0`) | Crossref/EuropePMC/PubMed/OpenAlex normalization, 2-stage dedup + DOI-conflict arbitration, field-level provenance |
| [`d05_lit_screen_rank`](./d05_lit_screen_rank) | 文献筛选与智能排序 (`challenge-2dd1f64c`) | All-record 3-tier screening (`included`/`borderline`/`excluded`), reviewer-conflict adjudication, deterministic tie-breaking |
| [`d02_latest_lit_tracking`](./d02_latest_lit_tracking) | 最新文献发现与追踪 (`challenge-1e85736f`) | Time-window snapshot diffing, preprint-to-journal version linking, idempotent alerting |

## 3. Scientific Reading & Verification Suite
| Skill Directory | Challenge | Core Capabilities |
|---|---|---|
| [`d06_formula_math_reasoning`](./d06_formula_math_reasoning) | 论文公式解析、推导与复算 (`challenge-7c37626c`) | LaTeX equation extraction, brace-balance audit, safe AST arithmetic verification |
| [`d07_paper_repro_verify`](./d07_paper_repro_verify) | 论文数值方法的运行与验算 (`challenge-da62e8d4`) | Isolated subprocess execution, runtime env capture, pre-specified tolerance verification |
| [`d09_pdf_doc_parse`](./d09_pdf_doc_parse) | 科研 PDF 文档解析 (`product-arena-08-3027d350`) | Page/section/table-anchored document parsing with honest scanned-PDF fallback |
| [`d10_lit_translation`](./d10_lit_translation) | 文献翻译 (`product-arena-01-5a9928c1`) | Paragraph-aligned bilingual translation with numeric/formula/citation fidelity audit |

## Architecture
Every Skill follows a deterministic **3-Phase Harbor Execution Pipeline**:
1. **Phase 1 (`scripts/intake.py`)**: Inspects `/input/case.json`, `/input/task.md`, `output_contract`, and all input artifacts.
2. **Phase 2 (`scripts/<domain_core>.py`)**: Executes deterministic domain logic, writes auditable JSON/artifact outputs to `/app/output/`.
3. **Phase 3 (`scripts/verify_and_package.py`)**: Validates `case_id`, all `output_contract` fields, and referenced artifact existence.

## Verification
All 10 packages in this repository are verified locally with end-to-end synthetic fixtures and `verify_all_submissions.py` (UTF-8 text only, zero secrets, zero `__pycache__`).
