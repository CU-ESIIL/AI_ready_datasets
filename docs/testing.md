# Testing

The [management workbench](management-workbench.md) adds offline registry,
governance, bundle-integrity, export and recovery tests in `tests/test_management.py`.
HTTP handlers are tested in memory without socket connections. Browser checks
exercise a separate loopback server. Metadata probes do not claim global throughput.

Run `python -m pytest -q` from the checkout. Tests use project-authored synthetic
fixtures; no internet, MESA credentials, OpenClaw, or commercial LLM access is
required. Tests block socket connections to enforce this boundary. CI installs
dependencies, then runs tests and a strict MkDocs build. The expanded offline suite includes native-boundary and model-transport tests;
live verification is separate from CI and is described in the real-data guide.

Discovery tests cover spatial/temporal/modality/variable filtering, metadata,
source versions, rights, deterministic ordering, duplicate/conflicting sources,
missing/unavailable resources, checksum integrity, immutable contracts, and
unavailable external interfaces.

Harmonization tests cover exact and unknown meaning, abstention, positive and
negative conversions, variable mapping, missing values/filtering, validation,
recipe schema, QA approval/rejection, low confidence, novel/disputed mappings,
rights review, bound human decisions, core/track separation, original values,
daily coverage/overlap, spatial matching, joins, CRS bounds and lineage.

Representation tests cover batch and generator inputs, known fixture vectors,
dimensions, missing values, malformed inputs, encoder identities/versions,
preprocessing, multiple encoders, source lineage and JSON-LD export.

Integration/track tests cross all three contracts for both food and water,
assert modality-specific products, parent core lineage, licensing and nonempty
artifacts, verify shared cache identity, compare repeat-run bytes, preserve other
track outputs/configuration, exercise CLI/schema export, and add a synthetic third
track through configuration only.

Remaining gaps: authenticated NEON normalization, live MESA and full OpenClaw working-group scheduling, large input
streaming, authenticated reviewer identity, scientific uncertainty propagation,
real raster preprocessing/cloud masks, and scientifically validated domain models.
No test claims ecological validity or predictive performance from synthetic values.

Real-boundary tests mock HTTP and raster readers explicitly. They check native
STAC preservation, instantaneous timestamps, DN/calibration separation, cloud
rejection, checksummed snapshots, unsafe raster locations, NEON token handling
and file bounds, model JSON-schema requests, model identity/transcripts, malformed
and truncated outputs, missing-model failures, identifier protection, mandatory
human review, and model QA veto/staleness. They do not claim live integration
merely because a transport was mocked.

OpenClaw adapter tests run without Docker or provider credentials. They verify
version-matched policy configuration, credential-file parsing without shell
execution, loopback routing, actual `/tools/invoke` envelope/model qualification,
provider/model substitution failures, no-fallback errors, normalized-response
provenance and policy-drift rejection. Live runtime testing is separate from CI.

## Metadata consensus and direct streaming

The [streaming harmonization module](streaming-harmonization.md) adds metadata-only specialist
dialogue, digest-bound unanimous review, documented Sentinel-2 scale/offset
calibration, and bounded window-to-encoder execution without raw or harmonized
data files. The existing fixture/snapshot commands retain their historical
materialization behavior. Current streamed vectors are reference numeric features;
model consensus still requires an actual human decision before execution.

## MOSAIKS over harmonized outputs

The [MOSAIKS module](mosaiks-embeddings.md) consumes bounded harmonized raster tiles,
freezes train-only empirical convolution filters, writes dense feature datasets
with scientific lineage, and verifies held-out ridge-model consumption against
baselines. It does not encode raw source assets. Generated diagnostics exercise
the complete mechanism; independent scientific validation and real-data review
remain separate requirements.

## Scoped review and documentation checks

`tests/test_review.py` checks citation ownership, stale scientific recipe bindings,
missing evidence versus failure, duplicate findings, unknown QA references, and
same-recipe role calls. An offline fake transport exercises checkpointed failures;
it is explicitly a test fixture and never a live fallback. Generated DN values also
verify that documented negative reflectance survives calibration unchanged.

Regenerate source-derived reference and figures before checking documentation:

```sh
python scripts/generate_figures.py
python scripts/generate_reference.py
mkdocs build --strict
python scripts/check_site.py site
```

The site checker validates local HTML links, fragments, images and generated assets.
Browser checks additionally inspect desktop/mobile layout, navigation, focus and
reduced-motion behavior. No linter or type-checker configuration currently exists;
these checks do not imply that one was run.

## Semantic discovery and diagnostic benchmark

`test_semantic_discovery.py` covers complete/partial/invalid evidence, serialization,
source/model distinctions, multiple semantic systems, immutable original metadata,
stale bindings, candidate retrieval bases, explicit resolver failures and the
Module 1/Module 2 authority boundary. Generated Sentinel metadata verifies B08,
scale/offset, stored DN versus calibrated unit, native CRS and instantaneous support
without reading pixels or approving a recipe.

`test_semantic_benchmark.py` checks inventory breadth, typed coverage and assessment
records, deterministic diagnostics, bounds, namespace-reference limits, source
identities, genuine Parquet round trips and file hashes, including zero-row schemas.
Rankings and portfolio suggestions are never tests of biological equivalence.

```sh
python scripts/generate_semantics.py
python scripts/generate_reference.py
python scripts/generate_figures.py
pytest -q
mkdocs build --strict
python scripts/check_site.py site
```

## Model trust tests

`tests/test_operation_registry.py` exercises all ten registered dispatches with
generated in-memory inputs, output/lineage assertions and invalid parameters. It
also covers arbitrary code/languages, invented operations/constants, malformed JSON,
scientifically incompatible parameters, stale source/implementation identity,
unknown ontology candidates, safe abstention, mandatory human review, no-model
execution, fixture-model orchestration and timeout behavior without fallback.
The full suite passes 175 tests at this hardening checkpoint. Historical audit test
counts remain historical. [Audit](development/model-trust-audit.md).

## CubeDynamics integration tests

The core suite remains independent of the optional package. A dedicated Python 3.12
CI job installs `.[dev,cubedynamics]` and runs the entire suite offline. Tests use the
actual CubeDynamics API with generated xarray/Dask cubes, quality masks, metadata,
multiband inputs and delayed chunk counters. They check lazy planning, bounded
materialization, complete-interval means, resolution/support separation, changed
review/source identities, incompatible units/CRS, closed model choices, inference-free
execution and the generated window-to-MOSAIKS bridge. No provider data is downloaded.
[Capability audit](development/cubedynamics-audit.md).

## Embedding utility analysis

`tests/test_embedding_utility.py` checks strict cost break-even (including no-win
and invalid-cost cases), an independent affine prediction oracle, shape/nonfinite
rejection and generated-input determinism. Existing MOSAIKS tests cover trained
filter identities, held-out exclusion and scientific input gates. The separate
analysis runner is documented in the [study overview](analysis/embedding-utility.md);
its generated statistics are not independent scientific validation or agent scores.

The Fire VASE milestone adds `tests/test_fire_vase_benchmark.py`: scientific schema
negatives, independent rational/SVD keys, normalization information loss, metadata
isolation, artifact integrity and replay. Explicit `FIRE_VASE_ROOT` and
`FIRE_VASE_PYTHON` enable tests against the real pinned operation implementation;
absence skips those external-code tests with a reason, never substitutes a mock.
The new sparse-checkout CI job supplies that code pin. See the
[benchmark guide](analysis/fire-vase-benchmark.md) for full reproduction.

`tests/test_fire_vase_agents.py` covers prompt/gold isolation, representation/source
authorization, action/argument validation, provider abstraction, malformed-output
recovery, step/tool/token/byte/global budgets, receipt validation, temporal and
approximation diagnostics, full mock-matrix replay and report regeneration. The
pinned-source CI job includes these tests; this is configured CI, not a claim of a
new remote CI run. No real model calls occur in the offline suite.

`tests/test_fire_vase_pilot.py` independently checks M3 cohort/template separation,
deterministic fixture identity, temporal gaps/zero/baseline support, rational allocation,
exhaustive pulse prominence, closed queries, training-only PCA, all operation/view
references, metadata/gold isolation, source authorization, malformed recovery,
disabled real access, cache/routing accounting, matrix replay and report regeneration.
Pinned-worker cases use the same explicit environment variables as the earlier
[Fire VASE study](analysis/fire-vase-benchmark.md); no downloads or network in tests.

`tests/test_fire_vase_learning.py` verifies prefix/target separation, independent
canonical future observations, fire splits, training-only preprocessing, invalid
support/availability/values, finite-difference neural gradients, deterministic training,
checkpoint shapes, stale-cache rejection, perturbation contracts, capacity/config
bounds, independently known metrics and complete tiny-run replay. It needs NumPy,
not an inference service, source archive or neural framework. Full suite: 326 passed,
two skipped with the explicit pinned-worker environment.

`tests/test_fire_vase_transfer.py` adds independent three-day outcome references,
finite-difference mixed MSE/BCE gradients for scalar/vector/shared heads, logistic
and regression baselines, same-fire retrieval exclusions/tied ranks, fire-paired
aggregation, closed configuration, exact frozen-A replay against M4 and full tiny
cross-task execution with checkpoint/source immutability and output hashes. Full
suite: 339 passed, two skipped with the explicit pinned-worker environment.

`tests/test_fire_vase_real_review.py` validates the M6 draft review packet, human/agent
separation, scientific jurisdiction statuses, digest invalidation, current container
identity preconditions, sample bounds, generated calendar/event support, missing versus
zero, native-quality survival and unknown availability. A test disables file opening
to prove pure validation does not access sources. These cases are integration
preconditions, not empirical FIRED validation or new synthetic benchmark results.

## Full-lake Fire VASE checks

`tests/test_fire_vase_full_lake.py` checks denied-before-open access, exact plan/scope
review, generated byte verification and Parquet evidence survival, stale identities,
missing/zero and sequence support, finite-difference neural gradients at five
dimensions, partial-task labels, incremental PCA/SVD, splits and scoped frontiers.
Retained generated dry validation is software evidence, not real-fire benchmarking.

Milestone 7.2 runs `scripts/analyze_fire_vase_historical_population.py` against only
existing aggregate reports. Built-in checks reconcile histogram fire/row totals,
calendar-pair accounting, native/cache row differences, regional/year partitions
and two independent formulas for dependent prediction-window counts. This is
historical report arithmetic, not fresh observation validation.

## Real population profiler

`tests/test_fire_vase_population_profile.py` covers exact maximal runs, missing/zero,
invalid values and dates, duplicate-date exclusion, independently enumerated legal
windows, a generated end-to-end reconciliation source fixture, stage restart and
Arrow all-null later batches. Actual current-source validation separately checks
source identities, independent unique-fire/key counts, two window-count methods,
source/cache numeric hashes, full replay identity and whole-fire split isolation.
Only the tests use generated data; internal census figures use real observations.

## Short-history benchmark

`tests/test_fire_vase_short_history.py` verifies one/two-value exact preservation,
retained original dates/order/gaps, normalization scale collisions, unknown
one-point development/physical extinction, observed zero versus undefined shape,
and rejection of invalid values/duplicate dates. Actual native audit counts are
independently reconciled against the frozen census, with no model fitting or
source-value persistence. Indexed fallback is an access diagnostic, not agent skill.

## Fire VASE Milestone8 verification

`tests/test_fire_vase_utility_learning.py` checks scientific support/undefined
values, original property calculations, gradients, training-only preprocessing,
future-prefix isolation, eligible-subset ridge intercepts, NA-safe fallback
grading and bit-identical serving encoding. The full repository suite passed
410 tests with two skips. `scripts/validate_fire_vase_milestone8.py` separately
validates real artifact/cohort/checkpoint integrity and rehashes selected source
containers. Neither test status nor checksums establish independent ecological
validity. [Experiment scope](analysis/fire-vase-utility.md).

## Research synthesis verification — 30 November 2026

The narrative reconciliation changed documentation and navigation only. A fresh
Python 3.14 environment with the declared dev/embeddings/validation extras ran the
full repository suite: **398 passed, 14 skipped**. Skipped tests are not counted
as passed optional integration coverage. Figure and reference regeneration produced
no changes. Strict MkDocs built successfully into a temporary directory; the site
checker verified all **77 HTML pages** for local links, fragments, media and image
alt attributes. These checks verify software/documentation consistency, not new
scientific findings, model performance or source authorization.
