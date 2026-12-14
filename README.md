# AI Training Freelance Starter Kit — Learn and Practice for Beginners

A free, beginner-friendly introduction to **AI training work, data annotation, AI response evaluation, preference ranking, evidence checking, and quality assurance**. Learn the primary steps, practice on original fictional examples, and build an honest sample portfolio.

**No coding, paid AI tools, API key, employer account, or previous machine-learning knowledge required.** This project teaches human work that can contribute to AI datasets and evaluation. It does not train a model, certify workers, provide employer assessment answers, or guarantee freelance income.

Maintained by [Mohammad M Haque](https://github.com/MH1983-web). Independent educational project; no affiliation with employers or hiring platforms.

## Start here: your first 20 minutes

1. Read [the primary workflow](LEARN.md#the-primary-workflow).
2. Download this repository: **Code → Download ZIP**, then extract it.
3. Double-click **practice.html** to open the interactive workbook in Chrome, Edge, Firefox or Safari. The generated HTML contains the whole app and exercise data; it needs no server or internet connection.
4. Read each task's instructions, choose a label, and explain your decision in your own words.
5. Compare with the reference feedback, complete the self-review, and continue.
6. Click **Export my practice** before closing the tab. Save your own results privately.

**GitHub displays HTML source rather than running it. Download and open the file locally.** Do not paste client work into the workbook. Progress is kept only in the open tab's memory; reloading or closing resets it. The exported JSON is your record; this version does not import saved progress.

Exports distinguish attempted tasks from completed tasks. A task counts as completed only after its self-review checkbox is ticked; this records your self-review, not an independent quality assessment.

If you prefer a spreadsheet or JavaScript is disabled, use [exercises.json](exercises.json), [practice-record.csv](practice-record.csv), and the [manual practice method](LEARN.md#practice-without-the-app).

## What you will learn

| Skill | Beginner question | Practice included |
| --- | --- | --- |
| Read instructions | What am I actually being asked to judge? | Exact requirements and scope |
| Data annotation | Which defined label fits the evidence? | Intent labels and unclear cases |
| Response comparison | Which answer better meets the rubric? | A/B preference and legitimate ties |
| Evidence checking | Is a claim supported, contradicted, or unknown? | Source-grounded judgments |
| Instruction following | Did the output satisfy the stated constraints? | Formatting and scope checks |
| Privacy and escalation | What should I keep private or ask about? | Public portfolio and conflicting instructions |
| Language quality | What specific language error is present? | Grammar versus factuality |
| Quality assurance | Can another reviewer understand my decision? | Written rationales and self-review |

The workbook includes **12 original exercises across six practice categories**, with reference labels and explanations. It compares labels automatically. It does **not** grade the quality of written reasoning; use the rationale rubric and ask a reviewer to assess it. A perfect label-match score on this small, visible-answer practice set does not establish job readiness.

## Follow the learning path

- [LEARN.md](LEARN.md): primary workflow, short lessons, vocabulary, worked example and 14-day plan.
- [practice.html](practice.html): offline interactive practice; download first.
- [exercises.json](exercises.json): original tasks and reference explanations, readable without the app.
- [TEMPLATES.md](TEMPLATES.md): annotation rubric, decision record, clarification request, QA checklist and delivery note.
- [FREELANCE.md](FREELANCE.md): choose a beginner service, prepare a scoped offer, estimate effort, and assemble an honest practice portfolio.
- [practice-record.csv](practice-record.csv): blank spreadsheet-friendly record.

## What “AI training work” means here

People can write, label, compare, review, or correct examples that help teams develop and evaluate AI systems. Typical tasks include classifying messages, comparing generated responses against instructions, identifying unsupported claims, and checking conversation quality. The specific labels and permitted tools are defined by each project; never replace a client's rubric with this repository's practice rules.

This is a human-feedback and data-quality learning kit. Model engineering—collecting a licensed training corpus, implementing optimization, fine-tuning, serving a model, or measuring production performance—is a separate learning path.

## Build a small portfolio

Create three sample artifacts using your own fictional material:

1. **Annotation sample:** label 10 original messages with a written rubric and uncertainty handling.
2. **Response evaluation sample:** compare five response pairs and justify each preference or tie.
3. **QA case study:** document two labeling disagreements, the rule used to resolve them, and the final change log.

Clearly label them **self-directed practice using synthetic data**. State your actual role and any AI assistance. Do not claim employer experience, model improvements, or client results that you have not measured. Use the [portfolio outline](FREELANCE.md#portfolio-outline) and templates.

## Safe and honest practice

- Use original fictional examples or data you have permission to use.
- Keep private client instructions, recordings, assessment questions, logs, personal information, credentials and pay details out of public commits.
- Follow each platform/client's rules about AI assistance. Do not use the practice reference labels to misrepresent independent assessment performance.
- Ask for clarification when instructions conflict; do not guess a policy update.
- Do not promise accuracy, earnings, job placement, certification, or employer endorsement based on this practice set.

Your private repositories are independent of this project. This repository needs no account tokens, private repo imports, deployment hooks, or client credentials.

## Discover this project on GitHub

Repository name: `ai-training-freelance-starter-kit`.

Relevant topics: `ai-training`, `data-annotation`, `llm-evaluation`, `human-feedback`, `rlhf`, `freelancing`, `beginners`, `annotation-guidelines`, `quality-assurance`, `portfolio`.

Suggested GitHub search: `ai-training freelance beginners` or `user:MH1983-web ai-training`. A descriptive name, README and topics help discovery; search indexing, rankings and visibility timing are controlled by GitHub and are not guaranteed.

## Optional contributor tools

End users only need the generated HTML. Contributors can use Python 3.11+ to rebuild and validate:

```bash
python3 build_practice.py
python3 validate.py
```

Keep the generated HTML synchronized after editing the dataset, template or script. Contribute original practice cases with explicit rules, a defensible reference label, explanation, and ambiguity handling. Never submit real hiring tests or confidential client material. The included examples are deliberately small and focused; they are not a benchmark of professional performance.

## Primary learning references

- [Label Studio documentation](https://labelstud.io/guide/): labeling concepts, project setup, and data import/export. Optional next step; installing it is not required here.
- [Hugging Face: Illustrating RLHF](https://huggingface.co/blog/rlhf): background on how human feedback can participate in a model-development workflow. This foundational article is not a current jobs guide.
- [GitHub repository topics](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics): how project topics support discovery.

References are learning resources, not endorsements or copied exercises. Code and original practice content are offered under the [MIT license](LICENSE).

## Explore related public projects

Choose by the task you want to practise. Each project documents its own prerequisites, evidence and limitations.

| Project | What you can do |
|---|---|
| [Learn Kali tools](https://github.com/MH1983-web/kali-linux-hands-on-labs) | 18 tool guides, 8 local labs and repeatable checks |
| [Analyse saved security evidence](https://github.com/MH1983-web/aidid-security-research-toolkit) | Offline Python SOC analysis and synthetic practice |
| [Practise Linux recovery](https://github.com/MH1983-web/aidid-linux-recovery-verifier) | Selected-file recovery, rollback and scoped verification |
| [Clean CSV files privately](https://github.com/MH1983-web/csv-rescue) | A free browser app that works locally |
| [Study post-quantum cryptography](https://github.com/MH1983-web/pqc-tls-learning-lab) | A roadmap and experiment design; no invented measurements |
| [Fix Kali VM connectivity](https://github.com/MH1983-web/-kali-network-recovery-example-) | A Windows-host and VirtualBox diagnosis guide |
| [Plan a VirtualBox lab](https://github.com/MH1983-web/virtualbox-network-playbook) | Networking choices, snapshots and verification |

Found this useful? Star or share the project, and open an issue if a beginner step is unclear. Include the exact step, expected result and actual result using fictional data. Never post credentials, customer material or private repository content.
