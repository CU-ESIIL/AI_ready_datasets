# Are Embeddings Worth It?

## 1 | The question

### What experiments with environmental observations and 278,865 wildfires reveal about learned representations

**Research synthesis | Evidence retained through 30 November 2026**

Scientific observations can be used directly, reduced to familiar quantities such as area and growth rate, or converted into learned numerical representations. The last option is increasingly common in AI. But what does it actually add?

An **embedding** is a list of numbers produced by a trained model to represent an observation. Another model can use those numbers to make predictions, or a search system can use them to find similar observations. The hope is that training makes useful patterns easier to recognize. The price is an additional step that takes computation, can hide scientific meaning and may lose detail.

We investigated that tradeoff through controlled experiments, first with generated environmental images and artificial fire histories, then with properties calculated from recorded wildfire observations. We asked whether embeddings preserved known quantities, found useful matches, improved predictions or saved enough repeated computation to justify their preparation.

![Figure 1](figures/01-pathways.png)

*Figure 1. An embedding is one possible route from observations to an answer. A scientist can also calculate directly from the observations or use an interpretable summary. This conceptual diagram shows the alternatives compared in the experiments; it does not show measured effects. Sources: S1, S4, S8.*

The clearest result was that **learning to reproduce an answer already available from a simple calculation added cost and error**. Some prediction and search tasks showed benefits, but those benefits depended on which alternatives the embedding was compared against.

**The question is not whether an embedding can be produced. It is whether using one makes an important scientific task better enough to justify the extra work.**

<!-- pagebreak -->

## 2 | What would count as an improvement?

A representation should be judged against the best reasonable way to answer the same question. Beating an unsuitable model is weak evidence: an embedding might beat a straight-line predictor while losing to a simple scientific summary or a direct neural model.

We therefore compared six approaches. **Original observations and exact calculations** supplied reference answers. **Interpretable summaries**, such as observed total area, tested how far simple quantities could go. **Principal component analysis (PCA)** combined measurements into fewer coordinates without neural training. **Learned embeddings** tested whether training produced more useful coordinates. **Direct prediction models** tested whether an intermediate embedding was needed. **Stored results**, or caches, tested whether repeated work could be avoided.

The investigation developed in stages, with different kinds of evidence:

**Milestones 1-3: test the experimental setup.** Artificial fire histories made correct answers known in advance. Simulated agents tested whether the software selected allowed operations, respected budgets and declined unanswerable questions. Their success did not measure real AI reasoning.

**Milestones 4-5: test learning and reuse.** Artificial histories allowed predictions from an early portion of a fire's record, followed by tests on new tasks. We also compared recalculating an embedding with storing it or storing the final answer.

**Milestones 6-7: examine the real records.** Source review and a census established what was present in the wildfire dataset and which questions those observations could support.

**Milestone 8: test representations of observed properties.** The real-data experiment began with ten calculated properties per fire. It did not train directly on fire shapes or complete daily histories. That distinction determines what its results can tell us.

*Evidence key. S0: generated environmental-image experiments. S1-S3: synthetic benchmark and simulated-agent reports. S4: synthetic prediction and caching. S5: synthetic task transfer and search. S6: source-review preparation. S7: real wildfire census. S8: observed-property experiments. Exact files, numerical definitions and input hashes are in source_manifest.md; these evidence labels recur in the captions.*

<!-- pagebreak -->

## 3 | Short records change the scientific question

Before asking whether a model learns from fire histories, we need to know how much history is actually recorded. The Fire VASE dataset used here contains records grouped under individual fire identifiers, with dated observations of area increments. A census counted **278,865 fire IDs and 627,033 daily observations**.

Most fires had very little recorded history: **75.02% had only one or two observations**. An experiment requiring long sequences would therefore describe a selected minority of the dataset, not the typical recorded fire.

![Figure 2](figures/02-population.png)

*Figure 2. Most fires have only one or two recorded observations. Each bar counts fire IDs, not days of physical fire activity. These are complete counts of the retained source records, so sampling error bars are not needed. They do not establish whether the source captured every day of a fire. Sources: S7 census; S8 population checks.*

A single observation can tell us its recorded value. It cannot reveal how that value varied over time. Two records separated by a gap do not establish what happened on the missing days. The analysis kept these distinctions: missing dates were not treated as zero growth, and quantities that could not be calculated were left undefined.

This finding changed the study design. Questions about recorded quantities and information preservation included all fires wherever the required observations existed. Prediction of later observations was treated separately, using only records that actually supplied an early input and a subsequent outcome.

To test learning, entire fires were assigned to separate training, model-selection and test groups. No fire contributed records to both training and testing.

**The main lesson is about scientific scope: the available observations determine which questions a representation can answer. A short observed record does not establish a short physical fire lifetime.**

<!-- pagebreak -->

## 4 | Can we recover a quantity we already know?

The first real-data test asked a deliberately simple question: after replacing familiar scientific quantities with an embedding, how accurately could we get those quantities back?

We calculated ten properties for each fire wherever the record allowed it. These described recorded amount, count, first and last values, variation, allocation, consecutive-day change, local peaks and elapsed time. Indicators identified which properties were defined. The models received these summaries, **not the original fire polygons or full observation histories**.

We trained representations to retain count, several properties, or the input summaries themselves. Small prediction models then tried to recover the properties from those coordinates. The chart shows recovery of one quantity: the sum of recorded area increments, called observed total.

![Figure 3](figures/03-recovery.png)

*Figure 3. Recovering a known quantity from learned coordinates introduces error. Points show average squared reconstruction error for 41,991 test fires; farther left is better. Errors use a standardized logarithmic scale, allowing model comparisons but not interpretation as square kilometers. The exact calculation has zero error and cannot appear on this logarithmic axis. "Ridge" names the simple linear recovery model; 16 is the number of learned coordinates. Sources: S8 recovery and reference checks.*

Direct calculation supplied the reference answer exactly under the study's definition. Learned representations recovered it approximately, with accuracy depending on what they were trained to retain. PCA, a linear method of combining variables, could reconstruct the summaries essentially exactly when enough components were kept. Neither result restores details already removed when the histories became summaries.

An identifier that lets a system reopen the original record provides another recovery route. That is useful access, but the recovered information comes from the source lookup, not from the embedding.

**For a quantity already supplied by a cheap, validated calculation, learning an approximate replacement needs an additional benefit. This experiment found no such benefit for the tested property queries.**

<!-- pagebreak -->

## 5 | Similar according to which scientific question?

Suppose a researcher wants fires with similar recorded total area. Sorting by the difference in that quantity answers the question directly. Searching for nearby embeddings asks something else: which fires look close across the mixture of information represented by those coordinates?

We tested whether those two searches returned scientifically relevant matches under a stated, limited definition. Here, a match was relevant if its observed total was close enough to fall within the reference search's ten-neighbor cutoff. This tested similarity in a measured property, not ecological similarity between fires.

![Figure 4](figures/04-retrieval.png)

*Figure 4. Searching coordinates and searching a requested property return different matches. A score of 1 means all ten returned neighbors met the property-based relevance rule; 0.85 means about 8.5 out of ten, averaged across searches. The experiment used 4,096 test queries and a training search pool of 194,980 fires, with weighting for observed-history length. Error bars describe sampled-query uncertainty for the coordinate searches with fitted models fixed. Sources: S8 search results and uncertainty.*

Searching the property directly scored **1.000**. Searching PCA coordinates scored **0.857** even though those coordinates retained enough information to reconstruct the summaries. Training a model to extract the requested property from PCA restored the search score to **1.000**. The learned representations also changed which neighbors were returned.

The explanation is that **retaining information and choosing a useful distance are separate requirements**. Two fires may be close in total area but differ in other properties. A distance that includes those other properties need not rank them together. Being able to recover the input values does not guarantee the matches a scientist wants.

A synthetic experiment likewise found that learned distances helped match future patterns, until the direct-data alternative received training for that search task. Better matching therefore depends on the relevance definition and on which methods receive task-specific training.

<!-- pagebreak -->

## 6 | A small prediction gain needs a strong comparison

Prediction is a more demanding test than reproducing a known property: the answer is a later observation that the model has not seen. Here an embedding could help by organizing past information into patterns that a predictor can use more easily.

In artificial fire histories, a learned representation predicted the next observation about as well as a linear model using the observed history directly. When we reused that representation for three different prediction questions, it performed worse than the direct-data models. Learning something useful for one task did not guarantee usefulness for another.

![Figure 5](figures/05-prediction.png)

*Figure 5. Prediction benefits depend on the comparison. Left: retrospective prediction of the next daily increment from a one-observation input, evaluated on 11,539 real fires. Lower average squared error is better; the logarithmic outcome scale prevents reading these values as area errors. Right: three synthetic tasks, evaluated on 64 fires. Values above zero mean the reused embedding performed worse than the direct-data model. Intervals are descriptive 95% paired-fire intervals with fitted models fixed. Different task losses must not be pooled. Sources: S4, S5, S8.*

The real-data comparison showed a small benefit. A learned representation reduced prediction error from **0.18553 to 0.18204**, about **1.9%**, compared with a linear model using the original summary properties. But a direct neural model reached **0.18253**, and another nonlinear direct model reached **0.18218**. Much of the apparent advantage over a linear model was therefore also available without an embedding stage.

The comparison has limits. The embedding had additional training on complete histories of training fires. Resampling the test fires supported the small advantage over the linear model, but this did not measure how results would vary if we retrained the models. Nor did it settle whether the embedding was better than the stronger direct models.

**These are limited retrospective prediction gains, not demonstrated operational forecast skill. A useful embedding must earn its advantage against a capable direct model, not only a simple linear one.**

<!-- pagebreak -->

## 7 | Saving work is different from learning better

Even when an embedding does not improve an answer, storing it might save time. The relevant question is what work will be repeated. Will the user ask many different questions about the same fire, or request the identical prediction again and again?

We compared three reuse strategies: calculate the representation each time, store the representation and run the prediction model when needed, or store the final answer. This separated the value of learning a representation from the value of keeping an already computed result.

![Figure 6](figures/06-cost.png)

*Figure 6. Stored results avoid different amounts of repeated computation. Left: local timings from the synthetic prediction experiment; storing the final answer avoids both encoding and prediction. Right: a separate observed-data experiment answers a common set of property questions for 4,096 fires at once. The dots show batch serving time; annotations show measured preparation components. These panels measure different workloads and cannot be combined into one cost estimate. They are warm local timings, not network response times. Sources: S4 caching; S8 timing results.*

In the synthetic experiment, storing embeddings made repeated prediction faster than recalculating them. Storing complete predictions was faster still when the request did not change. In the observed-property experiment, prepared exact summaries answered the questions cheaply and without learned approximation. One answer-cache implementation was slower than accessing those summaries, illustrating how implementation affects timing.

This is not yet a complete economic comparison. Preparation, fitting and storage count toward the total, while physical disk activity, real source changes and maintenance remain incompletely measured. Curves extending to large numbers of requests calculate scenarios from measured components; they are not executed service workloads.

**Choose what to store based on what will be reused. Embeddings can avoid repeated encoding, but simple summaries or complete answers may avoid more work for the questions actually being asked.**

<!-- pagebreak -->

## 8 | What have we actually learned?

The experiments show where embeddings helped, where simpler alternatives won and which questions remain open. They support choosing a method for a specific task, rather than a general verdict on embeddings.

![Figure 7](figures/07-evidence.png)

*Figure 7. The conclusion changes with the task. This summary distinguishes measured disadvantages, conditional benefits and questions not tested. It is a guide to the evidence, not a numerical ranking across studies. Sources: S0, S4, S5, S8. Simulated-agent results establish software behavior, not real AI capability.*

**For known quantities, the simpler route won.** When the requested answer was already supplied by a validated calculation, converting it into learned coordinates introduced approximation and computation. The negative result identifies work that does not need additional machine learning.

**For prediction and search, the comparison mattered.** Learned representations sometimes improved a particular model or search distance. Stronger direct models and task-specific training often narrowed or reversed that advantage. Successful reconstruction also did not guarantee useful nearest neighbors.

**For repeated computation, caching mattered.** Storing intermediate features saved encoding work. Storing an unchanged final answer could save more. This is a workload decision as well as a modeling decision.

These findings do not demonstrate better ecological inference, operational wildfire forecasting, improved real AI-agent performance or benefits from combining multiple observation types. The real experiment encoded calculated properties; it did not learn from native fire shapes or complete sequences. Variation from retraining and tests in new regions or years remains unresolved.

**An embedding should solve a problem that the simpler alternative does not solve as well. Producing coordinates, reconstructing inputs or obtaining a small gain over a weak comparison is not sufficient evidence of scientific value.**

<!-- pagebreak -->

## 9 | Decide what the scientific task needs

A scientist considering embeddings can start with the question rather than the model. What answer is needed, how accurate must it be and what observations support it? The experiments suggest the following sequence of comparisons.

![Figure 8](figures/08-decision.png)

*Figure 8. Move to a more complex representation only when the evidence supports it. First test direct calculations, then inexpensive summaries, then a learned approach against strong direct models. This is a proposed decision aid based on these experiments, not a universally validated rule. Scientific review and source-use requirements still apply. Sources: S4, S5, S8.*

If a checked calculation answers the question exactly, begin there. If the observations are too complex to use cheaply, ask whether familiar summaries retain what the task needs. A representation becomes interesting when it improves an important outcome beyond those alternatives.

The direct-model comparison is essential. A neural predictor using the original inputs may match an embedding-based predictor. In that case the embedding has not yet demonstrated an additional modeling benefit. It could still offer reuse across several tasks, but that benefit needs its own measurement.

Then make a separate storage decision. If the same model will be used repeatedly, stored features may help. If the same final answer will be requested repeatedly, cache that answer as a competitor. When observations or models change, include the work needed to update the stored results.

**Use original observations for effective direct calculations. Use interpretable summaries when they are sufficient. Use learned representations when they demonstrate an additional benefit worth their costs.** If the available representation cannot answer a question, make the need for source access or abstention explicit.

<!-- pagebreak -->

## 10 | Test information the summaries leave out

The real-data experiment began after wildfire observations had already been reduced to ten properties. That was a clear test of whether embeddings help reuse known quantities. It leaves open a more promising question: can learning help with complex observations whose useful patterns are missing from those summaries?

Evolving fire shapes provide a concrete example. Two fires can have the same area, perimeter and growth rate yet differ in spatial arrangement. Those differences might matter for a later outcome, but neither their relevance nor an embedding's advantage should be assumed.

### Define the scientific outcome first

Choose a meaningful target with scientists before comparing models. It might concern later observed geometry or a carefully defined retrospective description. Specify what each input actually measures, when it was available, whether its use is permitted and how success will be judged. A dataset assembled after an event cannot automatically support claims about real-time forecasting.

### Give the alternatives the same opportunity

Compare interpretable geometric descriptors, direct models of the original shapes or sequences, and models using learned representations. Give them comparable observations and training information. This asks whether an embedding adds value beyond both scientific feature design and a capable direct model.

### Test beyond familiar fires

Keep every record from a fire in the same data split. Reserve separate data for model selection, repeat training and test appropriate geographic and temporal differences. Keep future observations out of the inputs. Decide in advance how large a benefit would be useful, then measure the full work of training, answering questions, storing results and updating them.

This is a proposed next experiment, not a claim that geometric embeddings will win or an approval to begin source-data work. Its value is that it could reveal a benefit the present scalar-property test was not designed to detect.

**The goal is to make scientific observations more useful. A learned representation earns its place when it helps scientists answer an important question better than original observations, interpretable summaries and strong direct models, at a cost worth paying.**

*Evidence and reproducibility: source_manifest.md maps the report to retained results. The editable narrative is this Markdown file. scripts/build_embedding_utility_report.py regenerates the figures and PDF without fitting models or reading source-observation rows.*
