# Source manifest: Are Embeddings Worth It?

Evidence cutoff: 30 November 2026. This report reads retained aggregate results only. It does not fit models, read native observation rows or change historical results. Report synthesis does not authenticate science approval, grant source rights or authorize redistribution.

## Reproduce

```sh
python scripts/build_embedding_utility_report.py
pdftoppm -scale-to 1600 -png reports/embedding_utility/are_embeddings_worth_it.pdf /tmp/embedding-report-page
```

Python dependencies: matplotlib, numpy, reportlab, pypdf and Pillow. The layout uses macOS Arial/Georgia fonts; change the explicit font paths for another host. PDF, SVG and 300 dpi PNG figure formats are emitted. The editable Markdown is the narrative source of truth.

## Source key and retained inputs

### S0

- [first-benchmarks.md](results/first-benchmarks.md) — SHA-256 `aa241fea39c23381e6bc4192ab4ff281823a72316536bb0c9fdb5330e55f3eb5`
- [mosaiks-embeddings.md](../../docs/mosaiks-embeddings.md) — SHA-256 `f722bcdfcef49188b361306335a9531611e52b852348162b50e7c5fd740ee2b1`
- [embedding-utility.md](../../docs/analysis/embedding-utility.md) — SHA-256 `d61684520ec1d3edafdca8396257a0b6637348262e0df54597a10d3dfd32838b`
- [scores.csv](results/first-benchmarks-v1/scores.csv) — SHA-256 `9faafca98b59be16fbcd0b22ce05cbf2d3c8ecaf97a6d0aca5f54e31d26f60ff`

### S1

- [report.md](fire_vase/results/milestone-1-v1/report.md) — SHA-256 `5df9282f357b89037e5a1a2852309db7b1cc5799e25c038297697af49661868c`

### S2

- [report.md](fire_vase/results/milestone-2-v2/report.md) — SHA-256 `789e666ac41fbf6f3e936b0e4b3599d7c690e8dcbaa02c37cece4ef69a18bf8c`

### S3

- [report.md](fire_vase/results/milestone-3-v1/report.md) — SHA-256 `eec4dd4519acdff7e1bfce11d2af60372e7577d7e762f765ad0832ec62ea532a`

### S4

- [evaluation.json](fire_vase/results/milestone-4-learning-v1/evaluation.json) — SHA-256 `688caa50da13a1d701a0ff3454188c3b25706d16108442766d6a41e42d5bc318`
- [materialization.json](fire_vase/results/milestone-4-learning-v1/materialization.json) — SHA-256 `be4bb21383493143bb3199ea1a9c2b24f93e055d85cbea483675adc1c4c38865`
- [learned-protocol-m4-v1.md](fire_vase/learned-protocol-m4-v1.md) — SHA-256 `91d64ae9e335213873195408af0e62513fe9a3b73fe29d713b16a910e8a80995`

### S5

- [evaluation.json](fire_vase/results/milestone-5-transfer-v1/evaluation.json) — SHA-256 `78cfb7cb498e3b33c1ea9609bd10e2baa827f4c0890916ede6184c1ce8a1e666`
- [retrieval.json](fire_vase/results/milestone-5-transfer-v1/retrieval.json) — SHA-256 `baeac48c728cfa0e3a335c749ef69410ed63ae32a4fbf784a2bbd6eba2e885b2`
- [transfer-protocol-m5-v1.md](fire_vase/transfer-protocol-m5-v1.md) — SHA-256 `27efb34795edd06cf4a4579f294dd6d23ae9540f0cb892c8ec22244c31371322`

### S6

- [unsupported-claims.md](fire_vase/milestone-6/unsupported-claims.md) — SHA-256 `385520482eb6cb225137e471033544cf6ebee5262f3e9eb36fcd78b2f42c9899`
- [unsupported-claims.md](fire_vase/milestone-7/unsupported-claims.md) — SHA-256 `d592a805fe11801fc591cd05f6ea9ca03b1e75b980fd7f01c4aa309770edff58`

### S7

- [census.json](fire_vase/milestone-7-3-execution/census.json) — SHA-256 `dc2aa06b69a39748246dc11ce0fef6d7487cc25a9e57eb0c3bb35e21a1d6b87e`
- [population-summary.json](fire_vase/milestone-7-3-execution/population-summary.json) — SHA-256 `024e6e64f30c2439806f14b51425cc21ab18ffd91d637189c630d025d7d59e11`

### S8

- [feature-construction.json](fire_vase/milestone-8/feature-construction.json) — SHA-256 `f5e93cd01d123a5abd510533b52841215b6e9f51f85ddb8829528c9b1af0d98b`
- [training-complete.json](fire_vase/milestone-8/training-complete.json) — SHA-256 `65cce127de6a253be9147d102ec4cad652ea67c7ff949f9124c4859bc4861297`
- [methods.md](fire_vase/milestone-8/methods.md) — SHA-256 `85b10c4dcce2f6aca79be5ea9f0ac976f3bd7b4e7b1aec5cbd12cd3a7f9ceefc`
- [information-preservation.csv](fire_vase/milestone-8/information-preservation.csv) — SHA-256 `126415820076fe6342b12bdd43880d8443f3b73cc2876b1c1b2124897768ffff`
- [pca-inverse-recovery.csv](fire_vase/milestone-8/pca-inverse-recovery.csv) — SHA-256 `e92a3148693fe19ca7712760046802b1baf0ea0704ed73d32fc99d2faac982dc`
- [independent-reference-validation.json](fire_vase/milestone-8/independent-reference-validation.json) — SHA-256 `63a564ca623799d893d4bf80557fbd499277220ac3aa067d220f5e036f607a86`
- [retrieval-population-weighted.csv](fire_vase/milestone-8/retrieval-population-weighted.csv) — SHA-256 `ae5f50e8f40afb0a53f74095c45a66501694f8d2e8021a1939b1e6d80eb0c381`
- [retrieval-uncertainty.csv](fire_vase/milestone-8/retrieval-uncertainty.csv) — SHA-256 `2fcd2dc77bd07e0a16b3adcfb9813eecfcdf66cd986f69afa892a108b3382949`
- [secondary-prediction.csv](fire_vase/milestone-8/secondary-prediction.csv) — SHA-256 `1a3fa25a84d23f1ee68cc47643b19af8c46f8cdf472a0fe3277a66179e90cedd`
- [secondary-prediction-paired.csv](fire_vase/milestone-8/secondary-prediction-paired.csv) — SHA-256 `dfa972da1b816a83cf3c2912c1d7cd73ac46abb2f91f5b54f85caa9e574b7e4f`
- [property-eligibility.csv](fire_vase/milestone-8/property-eligibility.csv) — SHA-256 `06cda60a4e466b85753a9abf272268550572921b2caf2174aceab2962213237f`
- [lifecycle-workload.csv](fire_vase/milestone-8/lifecycle-workload.csv) — SHA-256 `35f307739f8dc58829b584cf20f147dcd93eb30f691368582f2f85f1550d208f`
- [lifecycle-reuse-scenarios.csv](fire_vase/milestone-8/lifecycle-reuse-scenarios.csv) — SHA-256 `7269be96a946dcab96403547ac8ff44ef0c200a198d02cae460d4957600a08e6`
- [lifecycle-scope.json](fire_vase/milestone-8/lifecycle-scope.json) — SHA-256 `301661957f0222b3c01f20d9d2b3fb12996ac6204fa443110865fcb243b39de2`
- [probe-correction.json](fire_vase/milestone-8/probe-correction.json) — SHA-256 `d348799bc33a86be0ec3e8a5f0e4b9eab94a0e28b13e92b667da199e4584ecf3`
- [unsupported-claims.md](fire_vase/milestone-8/unsupported-claims.md) — SHA-256 `1e57fbcf269910bd0f76dcf31a4172803b3ccf01051e6fcb6b44bb492be1de12`
- [paired-statistical-comparisons.csv](fire_vase/milestone-8/paired-statistical-comparisons.csv) — SHA-256 `b7811aaaf67439071c3d9658ebb8fb179662ee804f1fe3e73e70d3c7ce7bd9a0`

## Figure audit

All figures are generated by [the report builder](../../scripts/build_embedding_utility_report.py); none is a new experiment. Conceptual figures have no numerical axes.

### 01-pathways

[PNG](figures/01-pathways.png) · [PDF](figures/01-pathways.pdf) · [SVG](figures/01-pathways.svg)

Sources: S1, S4, S8. Selector/derivation: Conceptual synthesis; no quantitative values.

### 02-population

[PNG](figures/02-population.png) · [PDF](figures/02-population.pdf) · [SVG](figures/02-population.svg)

Sources: S7, S8. Selector/derivation: S7 population-summary history counts; S8 feature-construction totals; census counts.native.

### 03-recovery

[PNG](figures/03-recovery.png) · [PDF](figures/03-recovery.pdf) · [SVG](figures/03-recovery.svg)

Sources: S8. Selector/derivation: information-preservation: property=log_observed_total, fraction=1.0, stratum=all, probe=linear_ridge; selected methods; native reference independently validated.

### 04-retrieval

[PNG](figures/04-retrieval.png) · [PDF](figures/04-retrieval.pdf) · [SVG](figures/04-retrieval.svg)

Sources: S8. Selector/derivation: retrieval-population-weighted property=log_observed_total; exact_property_index, coordinates, supervised_linear_ridge; full-training rows; coordinate query intervals from retrieval-uncertainty.

### 05-prediction

[PNG](figures/05-prediction.png) · [PDF](figures/05-prediction.pdf) · [SVG](figures/05-prediction.svg)

Sources: S4, S5, S8. Selector/derivation: S8 secondary-prediction depth=1,horizon=1,parent_history_stratum=all; S5 frozen_A B/C/D paired_vs_raw, sign-reversed intervals; independent units per task.

### 06-cost

[PNG](figures/06-cost.png) · [PDF](figures/06-cost.pdf) · [SVG](figures/06-cost.svg)

Sources: S4, S8. Selector/derivation: S4 materialization median_ns/1000; S8 lifecycle-workload batch_serving_seconds*1000 and measured_fixed_component_seconds; different workloads never pooled.

### 07-evidence

[PNG](figures/07-evidence.png) · [PDF](figures/07-evidence.pdf) · [SVG](figures/07-evidence.svg)

Sources: S0, S4, S5, S8. Selector/derivation: Qualitative evidence synthesis; no numerical score or cross-study meta-analysis.

### 08-decision

[PNG](figures/08-decision.png) · [PDF](figures/08-decision.pdf) · [SVG](figures/08-decision.svg)

Sources: S4, S5, S8. Selector/derivation: Evidence-informed proposed framework, not independently validated.

## Quantitative claim audit

Exact selected values and CSV row keys are retained in [report_verified_values.json](report_verified_values.json). This audit covers the text, figures and supporting verification values; not every audited value is printed in the report. Display values are rounded only after selection.

| Report claim | Source / selector | Experiment or evaluation script |
| --- | --- | --- |
| Population and 75.02% short histories; split sizes (p3) | C1-C2; S7 counts.native and history histogram; S8 feature/training totals | src/dataset_prototype/embedding_study/population_profile.py; scripts/run_fire_vase_milestone8.py |
| Ten properties, support bits, 75 fits (p4) | C12; S8 methods and training-complete; 3 objectives x 5 dimensions x 5 fractions | src/dataset_prototype/embedding_study/observed_state.py; scripts/run_fire_vase_milestone8.py |
| Recovery MSE and numerical PCA inverse (p4) | C3-C4; full-training, all-strata, log_observed_total, linear_ridge; inverse has no fitted labels | scripts/evaluate_fire_vase_milestone8.py; scripts/extend_fire_vase_milestone8.py |
| Observed-total P@10, 4096 queries, gallery (p5) | C5; full-gallery population-weighted table; S8 methods; interval conditional on queries/gallery/models | scripts/evaluate_fire_vase_milestone8.py; scripts/statistics_fire_vase_milestone8.py |
| Synthetic next-day MSE and sample size (p6) | C6; S4 evaluation test.mse_log1p, n=256 dependent prefixes, 64 fires | src/dataset_prototype/embedding_study/learned_experiment.py |
| Three synthetic transfer tasks and intervals (p6) | C8; S5 frozen_A versus raw; sign-reverse retained raw-minus-method intervals for plotting | src/dataset_prototype/embedding_study/transfer_runner.py |
| Synthetic retrieval ordering (p5, qualitative) | S5 retrieval.json direct representations versus E_supervised_head_distance, raw versus frozen_A; same-fire excluded | src/dataset_prototype/embedding_study/transfer_runner.py |
| Observed 1.9% improvement, errors, interval, sample sizes (p6) | C7; depth=1,horizon=1,parent_history_stratum=all; interval self_supervised16-linear; relative=(raw-learned)/raw | scripts/predict_fire_vase_milestone8.py; scripts/statistics_fire_vase_milestone8.py |
| Six prediction cohorts (p6) | S8 secondary-prediction: depths 1/2 x horizons 1/3/7; selected figure shows one example only | scripts/predict_fire_vase_milestone8.py |
| Synthetic cache medians and 31 repetitions (p7) | C9; S4 materialization median_ns, repeats; divide by 1000 for microseconds | src/dataset_prototype/embedding_study/learned_experiment.py |
| Observed 4096 fires / 31023 answers, fixed and batch timing (p7) | C10; S8 lifecycle-workload; seconds to milliseconds; common B sidecar; no physical I/O | scripts/lifecycle_fire_vase_milestone8.py |
| 17.85 / 22.31 MB numeric storage (p7) | C11; decimal MB = bytes/1e6; float32 learned versus float64 state, excludes common lineage/source | scripts/lifecycle_fire_vase_milestone8.py |
| Primary native cost/error dominance; modeled reuse (pp1,7,8) | S8 lifecycle-workload and lifecycle-reuse-scenarios; same request bundle; timing is warm local arithmetic | scripts/lifecycle_fire_vase_milestone8.py |
| Full-rank PCA and metrics (p5) | S8 methods; run script uses orthonormal covariance eigenvectors; multidimensional distance differs from scalar property distance | scripts/run_fire_vase_milestone8.py |
| Generated raster baseline ordering (p2) | S0 first-benchmarks; derived diagnostics, not ecological labels | reports/embedding_utility/run_first_benchmarks.py |

## Interpretation and correction notes

- The current secondary-prediction CSV gives depth-one raw nonlinear MSE **0.18218174883115382**. Older manuscript results prose gives approximately 0.18596. This report uses the current CSV; historical files are unchanged.
- The paired table uses `self_supervised16-linear`, while the prediction table uses `self_supervised-16-linear`; the builder selects the exact respective keys.
- PCA rank-13 inverse MSE is numerical roundtrip error. The PCA + ridge value in Figure 3 is a separate fitted-head estimate. Neither restores information discarded before state construction.
- Full-rank orthogonal PCA does not itself distort retained standardized Euclidean geometry. The scalar native relevance rubric differs from the multivariate metric.
- No error bars were invented. Timing medians have no retained intervals. Synthetic transfer intervals and observed prediction intervals are conditional on fitted models. The report does not infer significance or equivalence from them.
- Figure 4 shows the retained coordinate intervals; head uncertainty bars are unavailable, not zero.
- M8 complete-answer caching is a Python dictionary gather, whereas cached-native state is a vectorized gather. Their measured ordering is implementation-specific. M4 and M8 caching timings are separate workloads.
- All 10 pages are synthesis of repository experiments. No native wildfire imagery/geometry or independently licensed media is reproduced; new aggregate plots and conceptual diagrams are repository-authored. Underlying data rights and publication scope remain separate.

## Layout validation

Ten pages required and checked by pypdf. Each page has a programmatically checked content boundary above the footer. Page render inspection is recorded in report_validation.json.
