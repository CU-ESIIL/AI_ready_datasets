# What we built, what we learned, and where we go next

This project began with a practical ambition: make biological and environmental
observations easier to use in AI-supported science without hiding what those
observations mean. The work has since become two connected investigations. One
asks how to make scientific preparation inspectable and governed. The other asks
when a machine representation is actually more useful than the observations and
simple scientific summaries already available.

This account synthesizes the repository record through **30 November 2026**. It
connects the implemented architecture, semantic investigations, operational
prototype and Fire VASE experiments. The linked technical pages retain the
contracts, methods, results and limitations. It is a synthesis of existing work,
not a new experiment or scientific approval.

## 1. Finding a file is different from understanding an observation

Consider a satellite pixel and a field measurement at a nearby site. Both may
concern vegetation, but that does not make them measurements of the same thing.
The pixel has an acquisition time, footprint, processing baseline and calibration.
The field record has a sampling method, biological entity and spatial support.
Before combining them, a scientist needs to know which relationship the proposed
analysis assumes and what evidence supports it.

The first substantial accomplishment was to make these questions part of the
software interface. Discovery preserves source identifiers, metadata, rights and
semantic evidence. Harmonization describes proposed changes in versioned recipes.
Representation turns approved harmonized outputs into machine features. These
three modules are independently callable; the orchestrator connects them without
becoming the sole place scientific behavior is defined.

This separation matters because accessibility, compatibility and usefulness are
three different achievements. A catalog can help find an observation. It cannot
establish that two observations are scientifically interchangeable. A successful
numerical transformation cannot, by itself, establish suitability for a question.

[Read the architecture](architecture.md) and [the approach](approach.md).

## 2. Scientific diversity needs evidence, not one vocabulary

The semantic work examined how communities describe organisms, traits, variables,
observations, environments, units, space and time. The repository now contains a
canonical inventory of 86 semantic resources, linked definitions, provisional
assessments and generated comparison tables. Source-native concepts remain
attached to their originating resource and evidence; a candidate mapping does not
replace them.

The October validation work went beyond inventory design. It measured three real
vocabulary graphs, specified 25 canonical observation requirements and investigated
18 candidate metadata records and their 153 pairs. These counts describe different
objects. A graph-depth measurement is a fact about the parsed graph; a requirement
coverage score describes a declared rubric; a candidate-pair assessment identifies
questions for review. None is a scientific equivalence test.

The lesson is that semantic capability is a profile. A resource may be deep in one
domain and silent in another. Several resources may cover more of a question
together, yet still leave crucial relationships undefined. Metadata presence is
useful evidence, but it does not make meaning complete. Automated ontology
composition and general ontology-service integration remain planned.

[Explore the semantic landscape](semantics/landscape.md) and
[the measured validation evidence](validation/benchmarks.md).

## 3. Stopping a run taught us how to design review

The Sentinel work supplied an unusually useful failure case. Real source metadata,
historical tiny pixel reads and actual model-backed proposals existed, but model
reviews rejected proposals. Some concerns crossed specialist jurisdictions or
made unsupported assertions about calibration and rights. These runs did not
produce an approved real Sentinel MOSAIKS dataset.

A stopped run revealed that adding reviewers is insufficient. Reviewers need
bounded responsibilities, evidence they are allowed to cite and a common object
of review. The resulting design binds findings to a frozen scientific recipe and
separates semantic, calibration, support, rights, integrity and quality review.
QA synthesizes existing finding IDs rather than inventing new specialist claims.
PASS, FAIL, NEEDS_EVIDENCE and NOT_APPLICABLE describe scientific findings;
workflow eligibility and human approval remain separate.

For example, a missing calibration document calls for evidence. It is not the
same as a demonstrated incorrect conversion. An unusual reflectance value alone
is not permission to clip it. A later report also cannot erase an earlier veto.
The historical Sentinel objections remain available for expert adjudication.

The live Verde constraint experiment retained 100 calls, including two failures.
It helped demonstrate why syntactically valid JSON is insufficient evidence of
scientific judgment. Draft reference answers are not human gold, and the study
did not establish the weaker-model hypothesis.

[Follow the Sentinel case](development/sentinel-review-refactor.md),
[review contracts](review/index.md) and [Verde experiment](validation/verde-experiment.md).

## 4. Execution became deliberately less dependent on AI

The implemented trust boundary gives models a constrained role: interpret,
select, parameterize and propose. Pre-written, versioned operations own formulas,
constants and computation. Unknown operation IDs fail closed. Approved recipes
execute with inference off; runtime models cannot write scientific Python or
supply executable expressions.

The CubeDynamics adapter extends this design through an external, pinned
scientific dependency. Seven closed capabilities have real-package offline tests.
Lazy computation, materialization guards and typed transformation provenance make
computational consequences inspectable. The adapter does not absorb discovery,
semantic equivalence or rights decisions into the execution backend.

For raster representations, the intended execution path is bounded source windows
through reviewed harmonization directly into MOSAIKS. Training-only reference
windows fit empirical filters; validation and test windows use the frozen model.
Generated tests demonstrate numerical operation, lineage and leakage checks.
They do not independently validate ecological meaning. This mechanism is distinct
from the later Fire VASE scalar-state experiments.

[Inspect model trust](architecture/model-trust.md),
[CubeDynamics](cubedynamics.md) and [MOSAIKS](mosaiks-embeddings.md).

## 5. Keeping products inspectable is part of the research

Scientific provenance is only useful if researchers can find and inspect it. The
local management workbench connects artifact identities, content-addressed files,
SQLite lineage lookup, portable exports, feedback and resource planning. Local
snapshot and restore were actually tested. Registration and feedback cannot
approve science or execute jobs.

This operational work also clarified the limits of infrastructure claims. A
metadata indexing probe measures metadata indexing, not global raster throughput.
A local recovery test is not a remote deposit. Storage and backup budgets are
capacity scenarios, not awards or deployed services. Current planning targets
TACC persistent storage and recoverable backups with VERDE/Jetstream2 compute;
remote retention and operational commitments still require implementation and
verification.

[Inspect the workbench](management-workbench.md) and [resource plan](resource-budget.md).

## 6. We began testing whether embeddings earn their cost

An embedding is a numerical representation constructed for some purpose. Its
usefulness is not guaranteed by its compactness or by the fact that a model can
consume it. The utility study therefore asks separate questions: what information
survives, which tasks improve, how retrieval behaves and what preparation,
serving, storage and refresh cost.

Initial generated raster diagnostics made this distinction concrete. MOSAIKS
features helped a linear predictor on texture relative to a linear predictor on
pixels, while an explicit standard-deviation summary did better still. Exact
pixel queries favored direct inputs. These are diagnostic targets derived from
generated inputs, not independent ecological labels.

The early Fire VASE milestones then tested synthetic histories, normalized
profiles, PCA and controlled agent protocols. Mock agents established that budgets,
evidence references and abstention worked as intended; they did not measure real
LLM capability or metadata efficacy. Prefix-learning experiments kept future
observations out of encoder inputs and grouped every prefix of a fire in one
split. A frozen learned representation did not beat raw-prefix ridge in the
reported synthetic prediction comparison. Cross-task experiments showed that
additional supervision and task-specific heads can change the ranking.

Caching introduced another distinction. Storing an embedding avoids repeated
encoding. For an identical fixed prediction request, caching the complete answer
can avoid even more computation. Neither observation establishes which strategy
wins when questions, models, sources or required accuracy change.

[Read the study overview](analysis/embedding-utility.md),
[synthetic learning](analysis/fire-vase-learning.md) and
[task transfer](analysis/fire-vase-transfer.md).

## 7. The native fire population changed the question

Later direct investigator instructions authorized internal read-only native
profiling. The census checked source identities, reconciled native and cached
records, preserved original dates and counted supported local runs. It did not
invent an external approval receipt or convert historical findings to PASS.

The full population contains **278,865 fire IDs and 627,033 daily observations**.
About **75.02% of fires have one or two observations**. A study restricted to long
histories would therefore address a selected minority. The primary benchmark
shifted toward questions supported across the population, with explicit one-,
two- and three-plus-observation strata. Longer-prefix prediction became a
secondary question.

Observed record count is not physical fire lifetime. Missing dates do not mean
zero growth, and a single observation does not define a flat trajectory. Some
properties are mathematically undefined for short histories. Keeping these as
undefined, rather than filling them with scientific zeros, is a substantive part
of the experiment. Internal profiling authority also does not settle publication
rights, native measurement quality or operational availability.

[Read the census](analysis/fire-vase-population.md) and
[full-population protocol](analysis/fire-vase-full-population.md).

## 8. What the executed representation experiment found

Milestone8 encoded **ten observed scalar properties plus mathematical support
masks**. It trained 75 primary encoders across objectives, dimensions and training
fractions, with 21 additional neural control/update fits. This was a real
observed-scientific-state experiment. It did not train an end-to-end encoder of
native polygons, rasters or complete fire sequences, and it did not evaluate an
agent.

For the declared scalar queries, validated cached-native operations were exact
and dominated learned alternatives on measured cost and error. This result is
understandable: the input state already contains the properties the queries ask
about. Encoding those properties approximately adds work unless another task
benefits enough to justify it.

Three findings explain why representation evaluation needs several axes:

- **Recovery and distance differ.** Full-rank PCA allowed a numerical inverse of
  the state, yet distances between its coordinates changed retrieval rankings.
  Recoverable information does not guarantee the desired neighborhood geometry.
- **Payload and interface differ.** Normalizing positive one-point allocations
  collapses them to the same value. A retained source identifier may still permit
  recovery through native lookup, but that recovery belongs to explicitly charged
  source access, not to the normalized numbers.
- **Prediction and preservation differ.** A secondary next-day prefix task had
  about 1.9% lower error than a linear raw-state head, with similar performance
  from a direct neural control. This is limited evidence of a task-specific
  feature-map benefit, not newly created information or operational forecast skill.

The costs are local warm-batch measurements and component-based reuse scenarios.
They omit measured physical disk I/O and true source-update costs. Conditional
single-seed uncertainty does not establish general superiority; nonsignificant
coarse-region comparisons do not establish equivalence. Mathematical-property
neighbors are not validated ecological analogs.

The practical result is a conditional choice: use cheap exact native operations
for the questions they already answer. Consider learned representations where
separate downstream evidence supports their approximation and lifecycle cost.

[Read measured results and figures](analysis/fire-vase-utility.md).

## 9. The next steps follow from the evidence

These are proposed research priorities, not newly approved execution plans.

**First, consolidate the scientific decisions.** Expert review is still needed
for unresolved Sentinel findings, source relationships and independently meaningful
targets. A NEON–Sentinel context association needs an explicit support/association
method; site coordinates alone are insufficient. Food and water tracks need
scientist-defined outcomes and rules before they can demonstrate synthesis value.

**Second, test a representation where the open question is real.** Define a
sequence, geometry or independently labeled task that goes beyond re-encoding
supplied scalar answers. Fix target meaning, rights, support, sampling unit,
practical-benefit threshold and baselines before fitting. Keep whole-fire splits,
training-only preprocessing and all predeclared tasks. Additional seeds and
appropriate geographic/temporal tests should address the limits of current
conditional uncertainty.

**Third, evaluate agents separately from encoders.** Once verified runtime access,
authorization and cost bounds exist, compare the same real agent with direct
registered tools, representations and adaptive fallback. Score supported answers,
abstention and total cost. Preserve malformed responses and failures. Mock protocol
success cannot answer this question.

**Fourth, measure reuse under realistic change.** Compare targeted native reads,
cached native summaries, embeddings and complete-answer caches under changing
questions, sources and model identities. Include preparation, routing, refresh,
I/O and retained lineage. Local arithmetic timings are useful components, not a
production economic model.

**Finally, demonstrate one governed scientific path end to end.** A reviewed
question, supported source relationship, exact-recipe human decision, bounded
execution and independent downstream evaluation would connect the infrastructure
to a scientific result. That milestone must preserve existing vetoes, rights and
streaming constraints. A larger catalog or another trained encoder alone would
not supply the missing evidence.
