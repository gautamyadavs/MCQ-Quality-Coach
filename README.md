# MCQ Quality Coach

> A platform-agnostic Agent Skill (`SKILL.md`) for generating, auditing, revising, and equating multiple-choice questions against learning objectives, psychometric guardrails, and the **20 item-writing flaw criteria**.

Works across any Agent Skills-compatible environment — **Gemini** (Google Antigravity, Gemini CLI), **Claude** (Claude.ai, Claude Code), **ChatGPT & Codex**, **Cursor / IDE agents**, and custom **Python / LLM pipelines**.

Built for learning engineers, curriculum designers, assessment researchers, and enablement teams scaling expert-designed assessments without sacrificing construct validity or psychometric rigor.

---

## What it does

Give it a learning objective, an existing item, or a set of parallel forms (`Form A..D`), and it runs a structured assessment-engineering workflow:

- **Target & Bloom's alignment:** Identifies the exact construct, skill, or decision rule being measured and selects direct vs. scenario-based stems.
- **Deterministic pre-checks (`scripts/validate.py`):** Catches **12 mechanical IWFs** via zero-dependency Python rules (length cues, stem-to-key word repeats, NOTA/AOTA, K-type combinations, negation, grammatical/article cues, numerical order, absolutes, and vague qualifiers) plus cross-form retake cues across parallel slots.
- **Adversarial test-wiseness pass:** Attempts to game the draft item as a partial-knowledge learner looking for surface patterns.
- **Full 20-IWF semantic + structural audit:** Audits all 19 classical SAQUET / Tarrant criteria **plus Criterion `#20` (Pre-course common-sense or reading-only solvability)** to prevent AI-generated Pre-Test ceiling effects.
- **Iterative revision & parallel-form equating:** Revises flagged or minor-risk items, ranks distractor strength across parallel forms, and enforces Pre/Post misconception symmetry.
- **LMS-ready deliverables:** Outputs the final item, answer key, instructor-facing misconception rationales, concise learner-facing corrective feedback, misconception tags, and pre-deployment quality status.

---

## Why a hybrid + construct-validity approach

1. **Deterministic rules + LLM judgment beats LLM-only review:** In the SAQUET study (Moore & Chen, 2023), combining deterministic rule checks with LLM semantic evaluation caught **91%** of classical item-writing flaws vs. **79%** for LLM-only evaluation. `scripts/validate.py` handles the 12 pattern-checkable flaws deterministically so the model focuses on the 8 semantic criteria (`#1, #2, #5, #7, #8, #13, #18, #20`).
2. **Passing the 19 classical flaws is necessary, not sufficient:** AI-generated scenario items routinely pass `#1–#19` (clean grammar, balanced length, realistic context) while collapsing specialized constructs into everyday reading comprehension or common sense — producing `85–95%` Pre-Test ceiling effects. Criterion **`#20`** and [`references/mcq-evidence-audit.md`](references/mcq-evidence-audit.md) explicitly guard against this failure mode.

---

## How to author well-defined MCQs (core framework)

Beyond surface formatting rules, well-defined MCQs follow five assessment-design principles encoded in [`SKILL.md`](SKILL.md), [`references/19-iwf-rubric.md`](references/19-iwf-rubric.md), and [`references/mcq-evidence-audit.md`](references/mcq-evidence-audit.md):

### 1. Prevent pre-course common-sense ceilings (`IWF #20`)
- **Untrained-novice test:** Ask whether an intelligent adult with **zero training in the target learning objective** could identify the key (or eliminate the distractors) using elementary pre-course facts, reading order, or ruling out obviously unacceptable actions.
- **Contrasting domain-legal strategies:** For higher-order modeling, `IF-THEN` production rules, or method selection, design scenarios where multiple choices look domain-legal in casual speech so choosing the key requires applying the target construct (for example, operationalizing pre-execution task cues rather than circular lookahead outcomes).
- **Generalizable models & distinct upstream subgoals:** Any prescriptive procedure or model proposed in a stem must generalize across the task class (never an ad-hoc toy rule tailored only to the stem's numbers). When testing relative-difficulty predictions across matched items, ensure the harder item adds a distinct upstream cognitive subgoal (`A -> B -> C` vs. starting at `B -> C`) rather than merely repeating an elementary step (`IWF #18`).
- **Naturalistic diagnostic & protocol stimuli:** Do not pre-print a numbered `Step 1 / Step 2 / Step 3` checklist right above a short transcript when learners are supposed to apply the model themselves (which turns analysis into literal checklist matching). Keep case quotes naturalistic without planted *"smoking-gun"* confessions, and use substantive peer steps/diagnoses as options rather than formulaic *"delete Step 1 from the model"* meta-verdicts.

### 2. Engineer target-construct distractors (`IWF #2`, `#8`)
- Ground **3-option defaults** (`1` key + `2` strong distractors; `4+` only when every distractor stays plausible and parallel) in authentic misconceptions, partial understandings, or suboptimal decision rules in the **same conceptual register** as the key.
- Eliminate generic *"careless slips / lack of effort"* excuses for systematic multi-learner errors, off-stem shifts that answer a different learning objective than asked, and subject-shifting throwaways (*"the learner understands the topic"*).
- Avoid directional comparison pairs across distractors (for example, two distractors predicting `Task A < Task B` while only the key predicts `Task A > Task B`), which allow test-wise elimination of the pair (`IWF #8`).

### 3. Write accessible adult prose (`IWF #12`, ESL / ADHD fairness)
- **Complete professional prose for transfer:** Write natural professional sentences so reading authentic domain representations transfers to practice; do not reduce adult items to telegraphic fragment cheat-sheets.
- **Keep shared numbers in the stem once:** Avoid bloated 25–30-word options that repeat every quantity from the stem; state shared figures once in the stem and keep options focused on the conceptual contrast (~12–20 words).
- **No synonym drift or synthetic jargon:** Never mutate plain stem nouns into jarring synonyms in the key solely to dodge `IWF #12` word-overlap checks — instead, hold shared nouns in the stem or share natural terms across distractors too. Avoid coined academic/CS compound noun phrases (*"iterative display-inspection loop"*) when plain professional English (*"trying multiple charts through trial and error"*) states the concept directly.
- **Remove construct-irrelevant reading traps:** Avoid unannounced mid-sentence unit or scope switches (such as stating a *one-way* distance and quietly asking for *round-trip* cost) and use self-explanatory artifact names (*"weight-tier chart"*, *"shipping-fee table"*) rather than opaque arbitrary labels (*"territory matrix"*, *"protocol directory"*).

### 4. Equate parallel forms holistically (`Form A..D` item banks)
When authoring or scaling parallel items for the same knowledge component across Pre-Test and Post-Test forms:
- Run `python scripts/validate.py --parallel-slot form_a.json form_b.json ...` to verify `0` deterministic flags, balanced option length ratios (`~0.95x–1.05x`), and `0` cross-form key-only cue words.
- Rank all distractors across the slot from strongest to weakest and replace any weak, stem-contradicted, or self-sabotaging option.
- Match misconception tiers symmetrically across Pre and Post forms so difficulty cannot drift, vary stem openings/domains, balance answer-key letters, and eliminate recurring grammatical opening outliers across forms.

### 5. Separate instructor rationales from LMS learner feedback
- **Instructor rationales:** Explain *why* the key measures the target construct and tie each distractor to the specific misconception that makes it attractive to novices.
- **Learner-facing feedback:** Keep corrective, supportive, and concise for LMS delivery — `"Correct. [why it fits]"` (20–35 words) and `"Not quite. [what reasoning the choice reflects]. The correct answer is \"[exact key text]\" because [core reason]."` (30–50 words; 55-word hard cap).

---

## The 20 item-writing flaw criteria

| # | Criterion | Primary check |
|---|-----------|---------------|
| 1 | Ambiguous or unclear wording | LLM semantic |
| 2 | Implausible or off-register distractors | LLM semantic |
| 3 | "None of the above" | `validate.py` |
| 4 | Correct answer noticeably longest or most detailed | `validate.py` |
| 5 | Gratuitous information in the stem | LLM semantic |
| 6 | True/false-style independent options | `validate.py` |
| 7 | Convergence cues across options | LLM semantic |
| 8 | Logical or directional clues between options | LLM semantic |
| 9 | "All of the above" | `validate.py` |
| 10 | Incomplete or fill-in-the-blank stem | `validate.py` |
| 11 | Absolute terms (`always`, `never`, `all`, `none`) | `validate.py` |
| 12 | Word repeats from stem to key (or jarring synonym drift) | `validate.py` + LLM |
| 13 | Unfocused stem (fails the cover-the-options test) | LLM semantic |
| 14 | Combination / K-type options (`A and B only`) | `validate.py` |
| 15 | Grammatical cues or non-parallel option structure | `validate.py` + LLM |
| 16 | Numerical options out of sequential order | `validate.py` |
| 17 | Vague qualifiers (`often`, `usually`, `mostly`) | `validate.py` |
| 18 | More than one defensible answer | LLM semantic |
| 19 | Negative wording (`NOT`, `EXCEPT`, `LEAST`) | `validate.py` |
| 20 | Pre-course common-sense or reading-only solvability (AI-MCQ ceiling) | LLM semantic |

Full definitions, flawed/improved examples, and Pass / Minor risk / Flagged thresholds are in [`references/19-iwf-rubric.md`](references/19-iwf-rubric.md) and [`references/before-after-examples.md`](references/before-after-examples.md).

---

## Install (platform-agnostic Agent Skill)

Every platform uses the exact same [`SKILL.md`](SKILL.md) specification, [`references/`](references/) guides, and [`scripts/validate.py`](scripts/validate.py) validator.

### 1. Coding Agents & CLI Environments (Antigravity, Gemini CLI, Claude Code, Codex, Cursor)

Clone the repository and copy the folder into your agent's `skills` directory (global or workspace-scoped):

```bash
git clone https://github.com/gautamyadavs/MCQ-Quality-Coach.git mcq-quality-coach

# Google Antigravity / Gemini CLI
mkdir -p ~/.gemini/config/skills
cp -R mcq-quality-coach ~/.gemini/config/skills/

# Claude Code
mkdir -p ~/.claude/skills
cp -R mcq-quality-coach ~/.claude/skills/

# Codex CLI & open-standard .agents hosts
mkdir -p ~/.agents/skills
cp -R mcq-quality-coach ~/.agents/skills/
```

*(For workspace-only scope, copy `mcq-quality-coach` into `.gemini/skills/`, `.claude/skills/`, or `.agents/skills/` inside your project root.)*

Once installed, ask naturally:
> *"Generate a scenario-based MCQ for this learning objective: [your LO]"*
> *"Audit and equate these four parallel-form items across Form A to Form D."*

### 2. Web & Desktop Chat Apps with Agent Skills (Claude.ai, ChatGPT Skills, etc.)

1. Download **`mcq-quality-coach.zip`** from the [latest GitHub Release](https://github.com/gautamyadavs/MCQ-Quality-Coach/releases), or build it locally with `mcq-quality-coach/` at the zip root:

   ```bash
   git clone https://github.com/gautamyadavs/MCQ-Quality-Coach.git mcq-quality-coach
   zip -r mcq-quality-coach.zip mcq-quality-coach -x "mcq-quality-coach/.git/*" "*/.DS_Store"
   ```

2. Ensure **Code Execution** is enabled in your chat app so the agent can execute `scripts/validate.py`.
3. Open **Skills → Upload skill** in your platform settings and select `mcq-quality-coach.zip`.

### 3. Programmatic / SDK Pipelines (Gemini, Anthropic, OpenAI)

Load [`SKILL.md`](SKILL.md) and the reference docs as system instructions in your SDK of choice and run `scripts/validate.py` in your tool/pre-check loop. Example with the `google-genai` Python SDK:

```python
from pathlib import Path
from google import genai
from google.genai import types

skill_context = "\n\n".join([
    Path("SKILL.md").read_text(),
    Path("references/19-iwf-rubric.md").read_text(),
    Path("references/mcq-evidence-audit.md").read_text(),
])

client = genai.Client()
response = client.models.generate_content(
    model="gemini-2.5-pro",
    contents="Generate an MCQ for this learning objective: ...",
    config=types.GenerateContentConfig(system_instruction=skill_context),
)
print(response.text)
```

---

## Running `validate.py` standalone (Python 3.10+, zero dependencies)

### Single item check

```bash
echo '{
  "stem": "Which mechanism best explains why spaced practice supports long-term retention?",
  "options": [
    "Repeated active recall at expanding intervals builds durable retrieval pathways",
    "Repeated rereading right after class consolidates text into sensory storage",
    "Rapid massed review before testing prevents initial encoding decay"
  ],
  "correct_index": 0
}' | python3 scripts/validate.py --stdin
```

### Parallel-form slot check (`Form A..D`)

```bash
python3 scripts/validate.py --parallel-slot form_a.json form_b.json form_c.json form_d.json
```

In `--parallel-slot` mode, `validate.py` runs all 12 deterministic IWF checks on each form and audits the slot for cross-form retake cues (`cross_form_key_only_words` appearing in `>= 2` keys and `0` distractors, answer-key letter distribution, option length ratios, and recurring grammatical opening outliers).

---

## What's in the repo

```text
mcq-quality-coach/
├── SKILL.md                         # Platform-agnostic Agent Skill behavior & workflow spec
├── README.md                        # Authoring guide, 20-IWF overview, and installation instructions
├── LICENSE                          # MIT License
├── agents/
│   └── openai.yaml                  # Optional host display metadata & invocation policy
├── assets/
│   ├── icon.svg                     # Skill icon
│   └── output-schema.json           # Draft-07 JSON Schema for structured LMS / batch output
├── references/
│   ├── 19-iwf-rubric.md             # Full 20-IWF rubric (19 classical IWFs + #20 ceiling flaw)
│   ├── mcq-evidence-audit.md        # Psychometric guardrails, accessibility, & parallel-form equating
│   ├── blooms-targeting.md          # LO verb -> Bloom's level & stem-style targeting guide
│   └── before-after-examples.md     # 12 worked bad -> revised MCQ pairs (including #20 & prose traps)
└── scripts/
    └── validate.py                  # Zero-dependency deterministic IWF & parallel-slot validator
```

---

## Evidence stance and psychometric guardrails

MCQ Quality Coach uses the 20-IWF rubric as a **pre-deployment design and quality-screening framework**, not as empirical psychometric validation:

- **Not a replacement for SME review:** High-stakes, specialized, or fast-changing topics are marked `"Requires SME verification"` regardless of audit score.
- **Not empirical validation without learner data:** True item difficulty, discrimination, distractor functioning, reliability, and differential item functioning require post-deployment learner-response data. Interpret `"Ready"` as *ready for human review or pilot deployment*.

See [`references/mcq-evidence-audit.md`](references/mcq-evidence-audit.md) for pre-deployment vs. post-deployment evidence tiers.

---

## License

[MIT](LICENSE) — free to use, adapt, and redistribute.

## Acknowledgments

- Tarrant et al. (2006) & Downing (2005) — foundational item-writing flaw taxonomy and empirical validity research.
- Moore & Chen (2023) — SAQUET hybrid deterministic + LLM item-usability evaluation framework.

## Citation

```text
Yadav, G. (2026). MCQ Quality Coach: A platform-agnostic Agent Skill for
well-defined MCQ authoring, 20-criterion item-writing flaw detection, and
parallel-form equating. GitHub. https://github.com/gautamyadavs/MCQ-Quality-Coach
```
