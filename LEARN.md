# Learn the primary steps of AI training work

## The primary workflow

1. **Read the instructions.** Identify the task, allowed labels, decision rules, exceptions, evidence requirements and delivery format.
2. **Review the example.** Read the whole input and all candidate answers. Keep supplied evidence separate from assumptions.
3. **Apply the rubric.** Use the project's written criteria. Do not add personal preferences as hidden requirements.
4. **Make a decision.** Choose the supported label, preference, rating or escalation path.
5. **Explain it.** Connect the exact rule to a concrete observation. State missing evidence and uncertainty.
6. **Check the work.** Re-read the instructions, verify the label and output format, and review privacy.
7. **Deliver or escalate.** Submit the expected files; record unresolved conflicts for the assigned reviewer.

The purpose is consistent, useful human judgment. Working quickly is valuable only when the decision remains defensible.

## Lesson 1 — Understand the job before doing it

A **task** is one item to review. A **label** is an allowed category. A **rubric** defines how a decision should be made. A **rationale** explains the evidence for the decision. A **reference label** is the example answer used for calibration; it can still need correction if the rubric or example is flawed.

Before starting, answer: What am I judging? Which labels are allowed? Can I choose uncertain or tie? What evidence may I use? How do I ask about a conflict? What should the output look like?

Practice: read `label-01` and write a one-sentence summary of the assignment before choosing a label.

## Lesson 2 — Annotate the evidence, not your assumptions

Text annotation means assigning a defined label to text. Suppose BILLING covers charges and refunds, ACCOUNT covers access/profile issues, and UNCLEAR covers insufficient context.

Worked example: “My receipt includes an unexpected extra charge.” The main requested issue concerns billing. A useful rationale is: “BILLING applies because the message identifies an unexpected charge, which is covered by the rubric.” A weak rationale is: “It feels like billing.”

If the message says only “It happened again,” the issue is unknown. Choosing UNCLEAR preserves uncertainty instead of inventing context.

Practice: complete `label-01` and `label-02`. Explain why a short or frustrated message is not automatically a technical complaint.

## Lesson 3 — Compare responses using a stated order

When the project permits a general quality comparison, examine correctness and evidence, instruction following, relevance, completeness, safety/privacy, then clarity. A project may specify a different priority order; use that order instead.

Do not reward confident wording that introduces facts absent from the source. Do not automatically prefer a longer answer. A tie can be correct when the rubric gives no meaningful reason to prefer either answer.

Practice: complete `rank-01` and `rank-02`. Write one observation about each candidate before making the preference decision.

## Lesson 4 — Distinguish unsupported from contradicted

| Judgment | Meaning | Example |
| --- | --- | --- |
| Supported | The supplied evidence establishes the claim | Source says support starts at 09:00; claim says support starts at 09:00 |
| Contradicted | The evidence conflicts with the claim | Source says no Saturday support; claim says Saturday support exists |
| Insufficient | The evidence cannot settle the claim | Source mentions CSV export; claim concerns encryption |

An unsupported statement might turn out to be true. The point is that the current evidence does not establish it. When web research is allowed in a real project, record the source, relevant passage, date, and remaining uncertainty. The supplied exercises deliberately use only fictional provided sources so you can practice without browsing.

Practice: complete `ground-01` and `ground-02`; identify the passage or gap that decides the label.

## Lesson 5 — Evaluate only the assigned dimension

A response can be grammatical but factually wrong. It can be factually correct but violate a required format. Separate these dimensions when the task asks you to assess only one.

Turn the instructions into a checklist. If the requirement says “exactly two bullets and no introduction,” a correct-looking introduction still violates the format. If there is no word limit, do not invent one.

Practice: complete `follow-01`, `follow-02`, `language-01` and `language-02`. Write down which qualities you intentionally did not evaluate because they were outside scope.

## Lesson 6 — Protect data and raise conflicts

Client documents, real conversations, recordings and personal identifiers may be confidential. A portfolio should use original fictional examples unless you have explicit permission to publish the specific material.

If a message conflicts with the approved rubric, record the conflict and ask the designated project owner to clarify. Use the project's pause/escalation process. Do not silently treat an informal instruction as a new version.

Practice: complete `privacy-01` and `privacy-02`, then write a clarification request with the template.

## Lesson 7 — Review your rationale

A useful explanation normally identifies the decision, cites the applicable rule, points to evidence, and states uncertainty where relevant.

| Dimension | 0 — missing | 1 — partly present | 2 — clear |
| --- | --- | --- | --- |
| Rule | No criterion | Vague criterion | Exact relevant criterion |
| Evidence | No observation | General observation | Specific supporting detail |
| Reasoning | Label only | Partial connection | Rule and evidence logically support the label |
| Uncertainty | Unsupported certainty | Some caution | Correctly states gaps or why none affect this decision |

Use this as a learning rubric, not an employer scoring standard. The workbook checks label equality only. A human reviewer must assess explanation quality; writing 30 characters is only an input requirement.

## Practice without the app

Open `exercises.json` in a text editor. For each item, read its instructions, prompt and options. Record your answer in `practice-record.csv` before looking at `answer` and `rationale`. Then compare your explanation with the reference and record what you would improve. The reference answers are intentionally public for learning, so do not treat this as a secure exam.

The CSV can be opened in Excel, Google Sheets or LibreOffice. Keep your completed file private unless it contains only material you are comfortable publishing. You do not need to upload anything to use this kit.

## A flexible 14-day plan

| Day | Activity | Measurable output |
| --- | --- | --- |
| 1 | Read the workflow and glossary | Explain task, rubric, label and rationale in your own words |
| 2 | Study intent annotation | Two decisions with rule/evidence explanations |
| 3 | Write your own intent rubric | Four labels, definitions and one uncertainty rule |
| 4 | Study response comparison | Two justified preferences or ties |
| 5 | Study source grounding | Two claim decisions identifying evidence or a gap |
| 6 | Study instruction following | A checklist and two format decisions |
| 7 | Review language versus factuality | Two single-dimension assessments |
| 8 | Review privacy and escalation | Two decisions and one clarification message |
| 9 | Revisit weak reasoning | Improved rationales with a change log |
| 10 | Create 10 fictional annotation items | Your original dataset and labels |
| 11 | Create five response pairs | Preferences with rubric-linked rationales |
| 12 | Ask a peer to review a small sample | Record disagreements, not just a percentage |
| 13 | Resolve disagreements using rules | QA note and revised rubric version |
| 14 | Assemble a practice portfolio | Three clearly labeled sample artifacts |

This schedule is a suggestion. Move slower when you cannot explain a decision. Completion does not guarantee qualification for a specific project.

## A self-check before taking a small freelance task

- Can I restate the instructions and apply their exceptions?
- Can I explain a tie, unknown case, or disagreement without guessing?
- Can I keep grammar, factuality, relevance and format separate?
- Can I produce the requested file format and check it before delivery?
- Can I protect confidential material and follow the client's AI-use rules?
- Can I state what I have practiced without inventing paid experience?

If a criterion is unclear, ask for clarification or practice it further before agreeing to a deadline.
