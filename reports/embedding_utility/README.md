# Embedding utility study

Status: **WORKING experiments; broader utility UNDER ANALYSIS**. Synthesis updated
30 November 2026. The [Milestone8 real scientific-state experiment](fire_vase/milestone-8/README.md)
and earlier synthetic studies have executed. Real-agent utility and independent
ecological validation remain untested. The original framework below motivates the
study; it is not a claim that all experiments remain planned.

The ten-page scientific synthesis, [Are Embeddings Worth It?](are_embeddings_worth_it.pdf),
connects synthetic diagnostics and observed-state results with strong baselines,
uncertainty and a proposed geometry experiment. [Editable narrative](are_embeddings_worth_it.md) ·
[Claim/figure source manifest](source_manifest.md). Regenerate figures and PDF with
`python scripts/build_embedding_utility_report.py`; this reads retained aggregate
outputs only and does not rerun experiments.

[Connected research narrative](../../docs/research-story.md) ·
[Current measured findings](../../docs/analysis/fire-vase-utility.md).

**Core question: is a materialized embedding layer worth it when agents can already
work with source data through tools?** Agent effectiveness is a testable premise.
Compare the same agent with direct-data access, embedding consumers and both,
against deterministic references, accounting for correctness and the full lifecycle.

Start with the [agent-versus-embedding framework](protocol/agent-versus-embedding.md).
The [earlier raster comparison plan](protocol/study-plan.md) is a supporting
experiment, not the full study. MOSAIKS is a first case; broader modalities require
separate evidence. No finite study establishes universal usefulness.

This analysis is separate from pipeline design, historical validation reports and
science tracks. It changes no operation, source integration or scientific gate.

- [protocol/](protocol/study-plan.md): questions and draft analysis plan.
- [cases/](cases/TEMPLATE.md): unapproved task definitions and scientific decisions.
- [results/](results/README.md): generated diagnostic results and compact run evidence.

[Website overview](../../docs/analysis/embedding-utility.md).
Future reusable code belongs in `src/dataset_prototype/`, tests in `tests/`, tiny
synthetic fixtures in `data/fixtures/`. Transient runs belong in ignored
`run/embedding_utility/<run-id>/`. Never persist raw/harmonized raster datasets.
The offline `run_first_benchmarks.py` runner uses existing MOSAIKS and synthetic inputs.
No downloads or model inference occur.

[Benchmark mathematics and graph guide](protocol/benchmark-math.md) ·
[First generated findings](results/first-benchmarks.md).

## Primary proposed scientific case: Fire VASE

The [Fire VASE implementation plan](fire_vase/README.md) develops the user proposal
into metadata × representation × agent comparisons using a pinned upstream audit.
The original proposal, reference assessment and inert pilot inventory are retained.
No new fire-data ingestion, integration, agent inference or neural training has run.
The generated MOSAIKS benchmarks remain supporting harness diagnostics.
