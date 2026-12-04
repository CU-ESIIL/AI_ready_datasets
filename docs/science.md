---
hide:
  - navigation
---
# Shared observations, independent science

Food security and water security motivate distinct questions. They can reuse immutable
source observations and reviewed core transformations without sharing every interpretation.
Track-specific rules produce new products carrying track provenance.

![Immutable sources feed reviewed core recipes and canonical observations, then independent food, water and undefined third-track configurations.](assets/figures/tracks.svg)

*Shared resources do not imply shared scientific assumptions. The third track is disabled.
[Figure source](https://github.com/CU-ESIIL/AI_ready_datasets/blob/main/scripts/generate_figures.py).*

## Food security

The current configuration exercises track isolation over small generated examples.
It is a place to specify reviewed variables, support and assumptions for future food
security research. It does not predict yield, nutrition or food-system resilience.

## Water security

The water configuration uses the same core pipeline and separate product identity.
Future questions need explicit measurements and validation appropriate to water systems.
No validated water-security outcome is supplied by this prototype.

## A deliberately open third track

The third configuration remains disabled. Scientists must define its question and
rules before any domain assumptions enter the system.

## What would count as scientific verification?

A dataset must retain its scientific definitions and units, pass integrity and leakage
checks, and support held-out tasks against meaningful baselines. A texture statistic
derived from an input raster can verify an encoder’s numeric utility; it cannot
independently validate environmental meaning. The next scientific milestone requires
independent reference labels and a scientist-defined evaluation protocol.

[Track configuration and independence tests](tracks.md) · [MOSAIKS verification](mosaiks-embeddings.md)

## Semantics serves synthesis science

A question about vegetation change may span individual traits, community membership,
ecosystem context, climate, disturbance, field methods and satellite acquisitions.
A leaf measurement and reflectance are different quantities; a reviewed relationship
may support analysis without declaring them equivalent. The scientific goal is to
connect evidence across time, space and biological organization while making those
assumptions visible.

The [canonical benchmark observations](semantics/ontology-benchmarking.md#canonical-observations-proposed-tests)
move from a site temperature to multi-source annual change. They are proposed
semantic stress tests, not completed synthesis results. [Candidate dataset pairs](semantics/dataset-benchmarking.md#pairs-reveal-what-individual-datasets-cannot)
show where support, methods and taxonomic interpretation will need review.

## A separate empirical question: what makes a representation useful?

The Fire VASE work asks whether learned coordinates improve on native observations
and interpretable scientific summaries. It is a separate analysis, not a newly
enabled science track. Early synthetic experiments tested learning and transfer;
a later native census showed why the primary evaluation needed short histories:
75.02% of recorded fires have only one or two observations. Record count describes
observed support, not physical lifetime.

The executed Milestone8 study includes 278,865 fires and encodes ten observed
properties plus support masks. Exact native scalar answers dominated learned
methods on measured primary cost and error. Full-rank PCA could reconstruct the
numerical state while changing retrieval neighborhoods: preserving values and
preserving a useful distance are different goals. A small secondary next-day
prediction gain was similar to a direct neural control.

These results support task-specific evaluation. They do not establish ecological
analogy, operational forecast skill or a general verdict on native sequence and
polygon encoders, which this study did not test. The next scientific step is to
define an independent target whose meaning and practical benefit are reviewed
before training, with strong native baselines and appropriate support.

[Measured study](analysis/fire-vase-utility.md) ·
[Full research narrative and next steps](research-story.md)
