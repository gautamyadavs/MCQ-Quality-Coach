# MCQ Evidence Audit and Psychometric Guardrails

Use this reference when explaining why MCQ guidelines exist, when auditing the evidence basis for an item-writing rule, or when the user asks about validity, reliability, difficulty, discrimination, fairness, or post-deployment item analysis.

## Evidence stance

Treat the 20 item-writing flaw (IWF) rubric (19 classical IWFs plus Criterion #20 for pre-course common-sense/reading ceilings) as a pre-deployment quality screening framework, not as psychometric validation. IWF criteria help detect design flaws that can cue guessing, add construct-irrelevant cognitive load, reduce clarity, or weaken alignment. They do not prove that an item is valid, reliable, appropriately difficult, or discriminating. Psychometric validation requires learner-response data, and specialized or high-stakes content still requires SME review.

Before deployment, use design-based evidence to improve item quality. After deployment, use learner-response data to evaluate empirical difficulty, discrimination, distractor functioning, reliability, fairness, and whether the item should be revised or retired.

## How to support psychometric goals before deployment

| Goal | Pre-deployment design checks | What still requires learner-response data |
|---|---|---|
| Validity | State the assessment target. Check alignment to the learning objective, content accuracy, cognitive demand, exactly one defensible answer, and whether the item measures the intended construct rather than test-wiseness, wording recognition, or unnecessary reading burden. | Evidence that scores support the intended interpretation and use across learners, contexts, and groups. |
| Reliability or precision | Use item sets for important constructs. Remove ambiguity, irrelevant cues, unnecessary complexity, and construct-irrelevant variance. | Internal consistency, standard error of measurement, decision consistency, or generalizability evidence. |
| Appropriate difficulty | Estimate difficulty from reasoning steps, prerequisite knowledge, scenario complexity, option similarity, and distractor plausibility. Label this as estimated. | Empirical difficulty such as proportion correct or IRT difficulty parameters. |
| Discrimination | Require the intended understanding. Use plausible distractors. Avoid surface cues, ambiguity, and multiple defensible answers. | Item-total correlation, point-biserial correlation, upper-lower group discrimination, or IRT discrimination parameters. |
| Fairness | Check reading load, cultural assumptions, accessibility, and construct-irrelevant barriers. | Subgroup performance, differential item functioning, accommodation effects, and accessibility outcomes. |
| Distractor quality | Make each distractor a plausible misconception, partial understanding, or suboptimal decision rule. | Distractor selection rates and patterns, including whether high-performing learners are attracted to a distractor. |
| Revision or retirement | Flag likely design flaws through IWF audit and provide a revision. | Decide using item statistics, learner response patterns, SME review, and intended use. |

## Evidence tiers for MCQ guidelines

Use these tiers to avoid overclaiming.

### Evidence-backed screening rules

These have stronger empirical or psychometric support as item-quality screening concerns:

- Use the 19-IWF rubric as pre-deployment screening.
- Avoid the correct answer being longest or most detailed.
- Avoid all of the above.
- Avoid more than one defensible answer.
- Avoid negative wording unless explicitly justified.
- Avoid grammatical cues and convergence cues.
- Do not claim psychometric validation without learner-response data.

### Rubric-backed expert guidelines

These are supported by item-writing rubrics, expert consensus, and plausible validity or cognitive-load rationale. Keep them as default quality rules, but allow justified exceptions:

- Avoid ambiguous wording.
- Use plausible distractors.
- Avoid none of the above.
- Avoid gratuitous scenario detail.
- Avoid true/false-style options when the goal is single-best-answer selection.
- Avoid fill-in-the-blank stems.
- Avoid distinctive word repeats from the stem to the correct answer.
- Avoid unfocused stems.
- Avoid K-type or combination options.
- Flag absolute terms and vague qualifiers when they cue the answer or introduce subjective interpretation.

### Readability and workflow defaults

These are practical defaults for quality and efficiency, not direct psychometric claims:

- Default to 3 answer choices total: 1 correct answer and 2 plausible distractors.
- Prefer fewer strong distractors over more weak distractors.
- Cap revision cycles at 2 before recommending manual rewrite.
- Use operational quality labels such as Ready, Needs Minor Revision, and Needs Major Revision.
- Arrange numerical or chronological options in logical order unless there is a clear pedagogical reason not to. Treat sequence issues as readability or fairness concerns, not automatic major flaws.

## Pre-deployment construct, accessibility, and parallel-form guardrails

### 1. Construct discrimination vs. pre-course common sense (Pre-Test ceiling check)
An item can pass all 19 surface IWFs and still fail **construct discrimination** if an intelligent learner with zero training in the target LO/KC can answer it correctly via pre-course facts or everyday reading comprehension:
- **Untrained-novice check:** Ask whether an untrained adult could solve the item simply by recalling elementary school facts (e.g., *"sort before picking a median"*, *"convert hours to minutes"*), ordering obvious everyday steps, or eliminating illegal arithmetic.
- **Contrasting-case / two-legal-strategy design:** For higher-order modeling, production-rule (`IF-THEN`), or method-selection constructs, use scenarios where multiple strategies are domain-legal (or all options sound plausible in casual speech), so choosing the key requires applying the target construct (e.g., operationalizing pre-execution task cues rather than circular/lookahead outcome statements or over-general/over-narrow scope). Ensure any proposed prescriptive model or procedure in a stem is genuinely generalizable across the task class (never an ad-hoc toy rule tailored only to the stem's numbers, such as *"rewrite every fraction over 100"*). When testing relative-difficulty predictions of a task model across matched items, ensure one item requires a distinct additional cognitive subgoal (`A -> B -> C` vs. starting at intermediate state `B -> C`) rather than merely repeating a mastered elementary step more times, which can make "equal difficulty" partially defensible (`IWF #18`).
- **Stimulus scaffolding & substantive options for diagnostic / protocol-analysis items:**
  - *Do not print a step-by-step model cheat-sheet in the stem* when the LO expects learners to hold or derive the analytical model themselves (unless mapping onto a novel external diagram is the target construct); pre-printing `Step 1 / Step 2 / Step 3` turns model application into literal checklist matching (`IWF #20`).
  - *Keep transcripts and case artifacts naturalistic:* never plant artificial confessions explaining *why* a step was skipped (e.g., *"our last worksheet did X"*), and avoid stuffing formal textbook terms into a novice's mouth that make performed-step distractors trivially eliminable.
  - *Use substantive peer steps/diagnoses as options* (e.g., 1 genuinely omitted step vs. valid steps actually performed in informal language + plausible over-formalization misconceptions) rather than formulaic meta-verdicts (*"full model supported"* / *"delete Step 2 from the model"*).

### 2. Adult prose register and cognitive accessibility (ESL / ADHD fairness)
- **Professional prose for transfer:** For adult, university, and professional learners, write complete, natural professional sentences so reading authentic domain representations transfers to real-world practice; never trivialize items into telegraphic fragment cheat-sheets.
- **Eliminate construct-irrelevant traps:**
  - Avoid unannounced mid-sentence unit/scope switches unrelated to the LO (e.g., stating a *one-way* distance and quietly asking for *round-trip* cost at the end).
  - Avoid bloated 25–30-word options that repeat every stem number across all choices; state shared quantities once in the stem and keep options focused on the conceptual contrast (~12–20 words).
  - Do not mutate plain stem nouns into unfamiliar synonyms in the key to game `IWF #12`; share natural terms across distractors instead. Never coin synthetic academic/CS compound noun phrases in options (such as *"iterative display-inspection loop"* or *"additive-rate heuristic"*) when plain professional English (*"trying multiple charts through trial and error"* or *"adding the two percentages"*) states the concept directly.
  - Outside universally pre-known formal domains like basic mathematics, use self-explanatory artifact names (e.g., *"weight-tier chart"* and *"shipping-fee table"*) rather than opaque arbitrary labels (*"carrier chart"*, *"protocol table"*, *"territory directory"*) that turn reasoning into a working-memory reading riddle.

### 3. Parallel-form holistic equating (`Form A..D` item sets)
When converging parallel items for one KC slot across Pre-Test and Post-Test forms:
- Verify `0` `scripts/validate.py` flags (via `python scripts/validate.py --parallel-slot <form_a.json> <form_b.json> ...`), `0` cross-form key-only cue words, and balanced option length ratios across all forms.
- Rank all distractors in the slot from strongest to weakest; replace any distractor that is pre-course-trivial, contradicted on sight by a surface digit or self-sabotaging trailing clause (e.g., adding *"while keeping formal steps for bare numbers"* directly below a high-accuracy bare-number row), or shifts subject/LO out of the stem's task register (see `IWF #2`).
- Enforce symmetric misconception tiers across Pre-Test and Post-Test forms so difficulty cannot drift between Pre and Post.
- Eliminate cross-form retake cues: vary stem openings/domains, balance answer-key letters, avoid meta-words or clause connectors (e.g., `", while "`) unique to keys across forms, avoid recurring numeric-rank patterns across forms (e.g., the smallest record count always being the key), and avoid recurring grammatical outlier patterns (such as 2 noun-clause options vs. 1 gerund-opener distractor on every form).

## Pre-deployment review checklist

Before marking an item Ready, check:

1. The assessment target is explicit.
2. The item aligns with the learning objective and intended Bloom's level.
3. The correct answer is factually correct.
4. Exactly one answer is defensible under a reasonable reading of the stem.
5. Distractors are plausible and misconception-based.
6. The item avoids construct-irrelevant reading burden and surface cues.
7. Estimated difficulty is appropriate for the target audience and use case.
8. The item is likely to discriminate because it requires the intended understanding.
9. Fairness and accessibility concerns are checked.
10. Final status avoids claiming validation unless response data support it.

## Post-deployment item analysis guidance

When learner-response data are available, recommend checking:

- Proportion correct or IRT difficulty.
- Item-total correlation, point-biserial correlation, upper-lower discrimination, or IRT discrimination.
- Distractor selection rates, especially nonfunctioning distractors and distractors selected by high-performing learners.
- Reliability or precision for the item set or assessment.
- Subgroup patterns, accessibility concerns, and differential functioning where appropriate.
- Whether the item should be kept, revised, replaced, or retired.

## Status wording

Use "Ready" to mean ready for pilot or human review. Do not use "validated" unless the user provides response data and requests a psychometric analysis that supports the claim.
