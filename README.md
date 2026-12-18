# Bohrium AI Product Challenge (Dec 2026) — Deity Portfolio

Deterministic, source-grounded, and auditable scientific AI Skills built for the **Bohrium AI Product Challenge — Dec 2026** (`acct_deity`).

## Architecture & Verification
- **3-Phase Pipeline**: `scripts/intake.py` -> domain solver (`scripts/*.py`) -> `scripts/verify_and_package.py`
- **Anti-Stub & Grounding**: Zero fabricated data, zero silent imputation, strict `case_id` & `output_contract` preservation.
- **Local Verification**: `31/31` (Batch 2–6 E2E) + `10/10` (Batch 1 E2E) + `5/5` (T1 E2E) + `67/67` (`verify_all_submissions.py`).

## Submittable Skills (45 Ready & Verified)

| Package | Skill | Official Challenge ID | Core Script | Status |
|-|-|-|-|-|
| `d01_multi_db_search` | 多数据库联合检索技能包 (`d01_multi_db_search`) | `official-bound` | `federated_merge.py` | E2E + 67/67 PASS |
| `d02_latest_lit_tracking` | 最新文献发现与追踪技能包 (`d02_latest_lit_tracking` / `challenge-1e85736f`) | `challenge-1e85736f` | `track_incremental.py` | E2E + 67/67 PASS |
| `d03_exp_protocol_design` | 实验方案生成与优化技能包 (`d03_exp_protocol_design` / `challenge-cf1995b5`) | `challenge-cf1995b5` | `design_protocol.py` | E2E + 67/67 PASS |
| `d04_exp_feasibility_eval` | 实验方案可行性评估技能包 (`d04_exp_feasibility_eval`) | `official-bound` | `review_feasibility.py` | E2E + 67/67 PASS |
| `d05_lit_screen_rank` | 文献筛选与智能排序技能包 (`d05_lit_screen_rank`) | `official-bound` | `screen_rank.py` | E2E + 67/67 PASS |
| `d06_formula_math_reasoning` | 公式解析与数学推理技能包 (`d06_formula_math_reasoning` / `challenge-7c37626c`) | `challenge-7c37626c` | `parse_verify_math.py` | E2E + 67/67 PASS |
| `d07_paper_repro_verify` | 论文数值方法运行与验算技能包 (`d07_paper_repro_verify` / `challenge-da62e8d4`) | `challenge-da62e8d4` | `repro_verify.py` | E2E + 67/67 PASS |
| `d08_exp_param_optim` | 实验参数约束优化技能包 (`d08_exp_param_optim`) | `official-bound` | `optimize_params.py` | E2E + 67/67 PASS |
| `d11_data_cleaning` | 科研数据清洗与处理技能包 (`d11_data_cleaning` / `challenge-a0e888fa`) | `challenge-a0e888fa` | `clean_sci_tables.py` | E2E + 67/67 PASS |
| `d12_stat_analysis` | 统计分析与结果解读技能包 (`d12_stat_analysis` / `challenge-c0e1e220`) | `challenge-c0e1e220` | `run_stat_analysis.py` | E2E + 67/67 PASS |
| `d13_data_viz` | 科研数据可视化技能包 (`d13_data_viz` / `challenge-9562cc8d`) | `challenge-9562cc8d` | `build_sci_viz.py` | E2E + 67/67 PASS |
| `d14_multistep_data_agent` | 科研多步骤数据分析智能体技能包 (`d14_multistep_data_agent` / `agent-6aefb2fd`) | `agent-6aefb2fd` | `multistep_pipeline.py` | E2E + 67/67 PASS |
| `d15_exp_anomaly_interp` | 实验结果解读与异常排查技能包 (`d15_exp_anomaly_interp` / `challenge-8354c69a`) | `challenge-8354c69a` | `interpret_anomalies.py` | E2E + 67/67 PASS |
| `d16_lit_data_standardize` | 文献抽取数据标准化技能包 (`d16_lit_data_standardize` / `challenge-f4bca185`) | `challenge-f4bca185` | `standardize_paper_data.py` | E2E + 67/67 PASS |
| `d17_search_coverage_audit` | 检索覆盖率与遗漏分析技能包 (`d17_search_coverage_audit` / `challenge-0467f5db`) | `challenge-0467f5db` | `audit_search_coverage.py` | E2E + 67/67 PASS |
| `d18_patent_tech_search` | 专利与技术文献检索技能包 (`d18_patent_tech_search` / `challenge-ad3e9357`) | `challenge-ad3e9357` | `search_patents.py` | E2E + 67/67 PASS |
| `d19_lit_quality_eval` | 文献研究质量评价技能包 (`d19_lit_quality_eval` / `challenge-bace1c46`) | `challenge-bace1c46` | `eval_lit_quality.py` | E2E + 67/67 PASS |
| `d20_multidoc_compare` | 多文档比较与整合技能包 (`d20_multidoc_compare` / `challenge-95061011`) | `challenge-95061011` | `compare_multidoc.py` | E2E + 67/67 PASS |
| `d21_systematic_review` | 系统性文献综述技能包 (`d21_systematic_review` / `challenge-51977f9b`) | `challenge-51977f9b` | `run_systematic_review.py` | E2E + 67/67 PASS |
| `d22_deep_research_synth` | 深度研究 Agent技能包 (`d22_deep_research_synth` / `agent-f8fb8bda`) | `agent-f8fb8bda` | `synthesize_evidence.py` | E2E + 67/67 PASS |
| `d23_topic_novelty_eval` | 科研选题与创新性评估技能包 (`d23_topic_novelty_eval` / `challenge-041f89c5`) | `challenge-041f89c5` | `assess_novelty.py` | E2E + 67/67 PASS |
| `d24_frontier_trend_analysis` | 研究前沿与趋势分析技能包 (`d24_frontier_trend_analysis` / `challenge-073af7d3`) | `challenge-073af7d3` | `analyze_frontiers.py` | E2E + 67/67 PASS |
| `d25_file_ingest_version` | 科研资料库与文件管理技能包 (`d25_file_ingest_version` / `challenge-2bfd9194`) | `challenge-2bfd9194` | `ingest_version_archive.py` | E2E + 67/67 PASS |
| `d26_classify_name_dedup` | 科研材料分类命名去重技能包 (`d26_classify_name_dedup` / `challenge-666fefb0`) | `challenge-666fefb0` | `classify_dedup_files.py` | E2E + 67/67 PASS |
| `d27_annotation_organize` | 文献批注整理与检索技能包 (`d27_annotation_organize` / `challenge-c050aaed`) | `challenge-c050aaed` | `organize_annotations.py` | E2E + 67/67 PASS |
| `d28_source_linked_qa` | 科研资料库溯源问答技能包 (`d28_source_linked_qa` / `challenge-80dd5ddc`) | `challenge-80dd5ddc` | `answer_source_linked.py` | E2E + 67/67 PASS |
| `d29_nanopublications` | Nanopublications技能包 (`d29_nanopublications` / `product-arena-09-0e8befd4`) | `product-arena-09-0e8befd4` | `build_nanopub_trig.py` | E2E + 67/67 PASS |
| `d30_lit_knowledge_graph` | 文献知识图谱构建技能包 (`d30_lit_knowledge_graph` / `product-arena-10-760d1a0b`) | `product-arena-10-760d1a0b` | `build_lit_kg.py` | E2E + 67/67 PASS |
| `d31_sci_figure_interp` | 科研图表解读技能包 (`d31_sci_figure_interp` / `challenge-f35e4ca5`) | `challenge-f35e4ca5` | `interpret_sci_figures.py` | E2E + 67/67 PASS |
| `d32_argument_consistency` | 论文论证与章节一致性审查技能包 (`d32_argument_consistency` / `challenge-16d4414d`) | `challenge-16d4414d` | `audit_argument_consistency.py` | E2E + 67/67 PASS |
| `d33_method_stat_review` | 研究方法与统计审查技能包 (`d33_method_stat_review` / `challenge-9e7302fd`) | `challenge-9e7302fd` | `review_methods_stats.py` | E2E + 67/67 PASS |
| `d34_citation_fact_audit` | 论文引用与事实核验技能包 (`d34_citation_fact_audit` / `challenge-cbe96f01`) | `challenge-cbe96f01` | `audit_citations_facts.py` | E2E + 67/67 PASS |
| `d35_academic_compliance` | 学术规范与合规检查技能包 (`d35_academic_compliance` / `challenge-de9f0708`) | `challenge-de9f0708` | `audit_compliance.py` | E2E + 67/67 PASS |
| `d36_paper_writing_from_mat` | 基于研究材料撰写论文技能包 (`d36_paper_writing_from_mat` / `challenge-308a6fdc`) | `challenge-308a6fdc` | `draft_paper_from_materials.py` | E2E + 67/67 PASS |
| `d37_remove_defensive_hedge` | 去除冗余防御性表达技能包 (`d37_remove_defensive_hedge` / `challenge-44dab433`) | `challenge-44dab433` | `prune_defensive_hedges.py` | E2E + 67/67 PASS |
| `d38_discussion_hedge_prevent` | 讨论起草中的防御性表达预防技能包 (`d38_discussion_hedge_prevent` / `challenge-b54a152b`) | `challenge-b54a152b` | `draft_clean_discussion.py` | E2E + 67/67 PASS |
| `d39_bilingual_terminology` | 专业领域中英术语库建设技能包 (`d39_bilingual_terminology` / `challenge-4ca18f1d`) | `challenge-4ca18f1d` | `build_termbase.py` | E2E + 67/67 PASS |
| `d40_ai_context_judge` | 语境判别：AI 特征是否构成编辑问题技能包 (`d40_ai_context_judge` / `ai-53cb5f80`) | `official-bound` | `judge_ai_context.py` | E2E + 67/67 PASS |
| `d41_ai_faithful_rewrite` | 保真改写：AI 特征如何改得更好技能包 (`d41_ai_faithful_rewrite` / `ai-e194e609`) | `official-bound` | `rewrite_faithful.py` | E2E + 67/67 PASS |
| `d42_writing_boundary_switch` | 科研写作边界识别与任务切换技能包 (`d42_writing_boundary_switch` / `challenge-7817b701`) | `challenge-7817b701` | `route_writing_boundary.py` | E2E + 67/67 PASS |
| `d43_series_style_unify` | 系列图的素材与风格统一技能包 (`d43_series_style_unify` / `challenge-c6011c12`) | `challenge-c6011c12` | `unify_series_style.py` | E2E + 67/67 PASS |
| `d44_diagram_arrow_layout` | 关系图的箭头校正与版面重排技能包 (`d44_diagram_arrow_layout` / `challenge-1233bebf`) | `challenge-1233bebf` | `fix_diagram_arrows.py` | E2E + 67/67 PASS |
| `d45_local_edit_version_guard` | 局部修改与连续版本保护技能包 (`d45_local_edit_version_guard` / `challenge-0000dcf9`) | `challenge-0000dcf9` | `apply_local_svg_edit.py` | E2E + 67/67 PASS |
| `d46_fig_text_bilingual_fix` | 文字修正与中英双语排版技能包 (`d46_fig_text_bilingual_fix` / `challenge-f2630d48`) | `challenge-f2630d48` | `fix_bilingual_fig_text.py` | E2E + 67/67 PASS |
| `d47_curve_digitize_redraw` | 曲线图片的数据恢复与可编辑重绘技能包 (`d47_curve_digitize_redraw` / `challenge-c429b75d`) | `challenge-c429b75d` | `digitize.py` | E2E + 67/67 PASS |

## Archived Skills (2 — 5/5 Quota Reached)

| Package | Skill | Official Challenge ID | Core Script | Status |
|-|-|-|-|-|
| `d09_pdf_doc_parse` | 科研 PDF 文档解析技能包 | `official-bound` | `parse_pdf_doc.py` | E2E + 67/67 PASS |
| `d10_lit_translation` | 文献翻译技能包 | `official-bound` | `translate_audit.py` | E2E + 67/67 PASS |
