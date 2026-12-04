# AI-ready biological and environmental datasets

Finding data is only the first discovery problem. The second is discovering what
the data mean. Scientific variety contains information: community definitions and
source distinctions must survive synthesis.

A research prototype for human-governed dataset creation: discover observations,
preserve source metadata and semantic evidence, review scientific harmonization
recipes, then stream approved harmonized outputs
into machine representations with source and decision lineage.

**AI chooses among tested scientific operations. It does not invent the analysis.**

VERDE interprets, selects, parameterizes, compares and proposes within a versioned
JSON backbone. A closed operation registry owns the scientific computation.
Schema/scientific validation and human review govern execution; approved recipes
run with the model off. [Model trust boundary](docs/architecture/model-trust.md).

![Three independently callable stages: discovery and access, harmonization and review, representation. Human review precedes source streaming.](docs/assets/figures/system.svg)

[Research website](https://cu-esiil.github.io/AI_ready_datasets/) ·
[Documentation](docs/documentation/index.md) · [Current status](docs/PROTOTYPE_STATUS.md) ·
[Architecture audit](docs/architecture/current-state.md)

## Embedding utility analysis

The [research synthesis](docs/research-story.md) connects the architecture, semantic
validation, review failures, local operations and representation experiments.

The [analysis subproject](reports/embedding_utility/README.md) now includes synthetic
benchmarks and an executed real Fire VASE scientific-state experiment covering
278,865 fires. Exact native scalar caches dominated the measured primary workload;
a small secondary predictive benefit was similar to a direct neural control.
This evaluates ten observed properties plus support masks, not a native sequence
or polygon encoder. Real-agent utility and independent ecological validity remain
open. [Measured findings](docs/analysis/fire-vase-utility.md).

## Run offline

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev,embeddings]'
prototype run --all-tracks --output run/offline
prototype mosaiks-demo --output run/mosaiks-example
prototype operation-demo --output run/operation-trust-example
prototype management-demo --output run/amber-workbench --metadata-records 10000
pytest -q
mkdocs build --strict
prototype workbench --registry run/amber-workbench/registry --port 8787
```

Fixtures and MOSAIKS demonstration inputs are explicitly generated. No source data
or models are downloaded by these commands. MOSAIKS consumes harmonized rasters,
fits empirical filters on bounded training-only references, and produces numeric
shards, compact lineage, separate labels and held-out diagnostics with baselines.
Derived texture diagnostics do not establish ecological validity or native LLM understanding.

## Work with the modules

The [local data management workbench](docs/management-workbench.md) connects
existing MOSAIKS outputs to an immutable SQLite artifact/lineage index,
content-addressed files, portable JSONL registries, cohort feedback, resource
plans and actual snapshot/restore tests. Open `http://127.0.0.1:8787/` to inspect
the demo. Scale probes measure generated metadata indexing, not global raster
throughput. Three scientific products and remote partner services remain planned.

Package code lives in `src/dataset_prototype/`; offline tests in `tests/`;
small synthetic fixtures in `data/fixtures/`; scientific track configuration in
`tracks/`; website and technical documentation in `docs/`.

- [Discovery & access](docs/discovery.md): scientific requests → source metadata and explicit access plans.
- [Harmonization & review](docs/review/index.md): evidence → frozen recipes, scoped findings, deterministic QA and human decisions.
- [Representation](docs/mosaiks-embeddings.md): reviewed harmonized raster streams → MOSAIKS vectors and verification.

The orchestrator composes typed, independently callable modules. Food and water
tracks share immutable source/core resources while retaining separate assumptions
and product identities. The third track remains disabled.

Discovery now records **data + metadata + semantic evidence** using typed source
annotations and concept candidates. Module 2 owns mapping and harmonization. The
project composes community semantic resources rather than replacing them with a
universal ontology. See the [Semantics resource](docs/semantics/index.md) and
[ontology research framework](docs/semantics/ontology-benchmarking.md),
[dataset benchmarking](docs/semantics/dataset-benchmarking.md) and
[working metadata diagnostics](docs/semantics/benchmark.md).
Automatic ontology composition and evidence-reviewed dataset potential/diversity
remain planned research, separate from implemented evidence preservation.

## Live integration status

Sentinel STAC metadata and bounded COG access are implemented. Historical tiny real
pixel reads and real model proposals exist; rejected Sentinel reviews have **not**
produced an approved real MOSAIKS dataset. New real-data paths stream bounded
windows without persisting raw or harmonized rasters, including tests.

The isolated OpenClaw 2026.5.18 / Verde adapter provides JSON-only specialist
inference with no model tools or fallback. `review-metadata` adds evidence-bound
semantic, calibration, support, rights, integrity and quality reviews plus QA synthesis.
Review eligibility never bypasses existing consensus, veto or human gates.
NEON metadata and authenticated-access boundaries exist; normalized observation
processing remains pending. MESA is an explicit unavailable adapter, not a live integration.

[Live setup](docs/openclaw-verde.md) · [Streaming](docs/streaming-harmonization.md) ·
[Sentinel case study](docs/development/sentinel-review-refactor.md) · [Sources and rights](docs/data-sources.md)

## Maintain the documentation

```sh
python scripts/generate_figures.py
python scripts/generate_reference.py
python scripts/generate_semantics.py
mkdocs build --strict
```

Markdown is the source of truth; generated SVG figures and JSON Schemas live beside
it. Preserve Material and the existing Pages workflow. See [AGENTS.md](AGENTS.md)
for scientific, streaming and source-rights governance and [design decisions](docs/development/decisions.md)
for the reasoning behind the implementation.

## External environmental execution backend

[CubeDynamics](https://github.com/CU-ESIIL/cubedynamics) is an external ESIIL dependency,
accessed through seven registered capabilities rather than model-written Python.
Install `.[dev,cubedynamics]` under Python 3.12 and run
`prototype cubedynamics-demo --output run/cubedynamics-example` for generated lazy
windows → harmonization → real CubeDynamics → MOSAIKS. Core semantic review remains
independent of this optional package. [Integration and limits](docs/cubedynamics.md).

## Visual state report

The [38-page pipeline state report](output/pdf/AI_ready_pipeline_state_report.pdf)
explains the scientific story with 34 reproducible figures.
[Editable sources, evidence and rebuild instructions](reports/pipeline_state/README.md)
preserve the distinction between historical real observations, generated execution
and planned validation.

## Scientific validation experiments — 22 October 2026

The [validation findings](docs/validation/index.md) now separate measured graph
structure and live model behavior from provisional semantic assessments and blocked
scientific workflows. The pass includes 25 observation specifications, 18 scoped
candidate records, 153 pairs, three real vocabulary graphs and 100 live inert Verde
calls. No real scientific release or human approval is claimed.

[Scientific validation PDF](output/pdf/AI_ready_scientific_validation_report.pdf) ·
[Reproducible evidence and methods](reports/scientific_validation/README.md) ·
[Sentinel expert package](docs/validation/sentinel-real-case.md) ·
[NEON–Sentinel missing-data/method gates](docs/validation/neon-sentinel.md).

## Data management design

The [year-by-year infrastructure budget](docs/resource-budget.md) separates TACC primary storage, versioned backups, inference allowances and unawarded compute requests.

The [data-location and management report](output/pdf/AI_ready_data_management_report.pdf)
maps provider storage, bounded in-memory processing, local artifacts, model records
and release bundles. [Editable sources and the data inventory](reports/data_management/README.md)
separate current implementation from proposed backup, retention and preservation commitments.

The [Fire VASE controlled-agent extension](docs/analysis/fire-vase-agents.md) provides
fixed/adaptive representation regimes, isolated metadata views, typed proposals,
evidence-backed deterministic execution and a complete explicit mock matrix.
Mock results are protocol checks; real-model evidence remains pending.

The [expanded Fire VASE pilot](docs/analysis/fire-vase-pilot.md) adds 120 frozen
model-unseen synthetic questions, optimized/cached direct rivals and cost-aware
selection diagnostics. Numerical operations are independently cross-checked; agent
results remain MOCKED and real-model/metadata evidence is pending.

The [learned-representation study](docs/analysis/fire-vase-learning.md) now runs a
small prefix-only temporal predictor against raw, interpretable, PCA and capacity
baselines, with independent held-out synthetic observations and stored/on-demand/cache
accounting. Real-agent inference and real-fire scientific validity remain pending.

The [cross-task transfer study](docs/analysis/fire-vase-transfer.md) freezes the
original encoder and compares new task heads, joint and task-specific training,
future-outcome retrieval, information probes and heterogeneous reuse. Results remain
synthetic; raw-data alternatives stay strong and tradeoffs depend on the task.

The [real-source review milestone](docs/analysis/fire-vase-real-data.md) identifies
the packaged local Fire VASE data lake and prepares an exact-source, bounded audit
packet with scientific/rights preconditions. No observation rows or real models are
run before the required human review; no GitHub data upload is needed.

### Full-lake representation study

Milestone 7 provides metadata indexing, gated streaming and offline numerical kernels;
real-fire training and utility results remain pending scientific/rights review and
completion of the full evaluation runner. See [full-lake status](docs/analysis/fire-vase-full-lake.md).

Milestone 7.2 records investigator intent and reanalyzes existing upstream aggregate
reports. Fresh observation profiling remains gated; historical counts are explicitly
separate from current-lake results. See the [partial assessment](reports/embedding_utility/fire_vase/milestone-7-2/report.md).

### Real Fire VASE population census executed

The native/cached population census now runs under direct investigator authorization.
It produces measured local-run eligibility, native/cache reconciliation and internal
selection/feasibility reports; no neural models were trained. See the
[census implementation and scope](docs/analysis/fire-vase-population.md). Historical
M7/M7.2 blocked statuses remain preserved as dated evidence, not current execution status.

The Fire VASE benchmark now makes the **full observed population** primary,
including one/two-observation fires; long-history prediction is a selected-cohort
extension. See [the current scope](docs/analysis/fire-vase-full-population.md).

### Executed Fire VASE utility experiment

[Milestone8](docs/analysis/fire-vase-utility.md) evaluates all 278,865 native fires
with 75 primary learned encoders. For declared scalar scientific-state queries,
exact native caches beat learned approximation on measured cost and error. A small
secondary prefix-prediction benefit remains task-specific. This is observed-state
encoding, not a full raw-sequence or polygon encoder. [Evidence and reproduction](reports/embedding_utility/fire_vase/milestone-8/README.md).
