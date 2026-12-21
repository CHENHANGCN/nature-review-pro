# Nature Review Pro · From a first review to a checked revision

[User guide](../../USAGE.md) · [v1.0.0 ZIP](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0.zip) · [Offline guide](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0-guide.html)

[简体中文](zh-CN.md) · [繁體中文](zh-TW.md) · **English** · [日本語](ja.md) · [한국어](ko.md) · [Español](es.md) · [Français](fr.md) · [Deutsch](de.md) · [Português (Brasil)](pt-BR.md)

Try one sentence before sharing a manuscript. Sections 1 and 2 cover setup and materials. If you already have a decision letter, start with section 6. Each prompt works on its own with the corresponding attachments.


[01 First run](#install) · [02 Materials](#prepare) · [03 Full review](#review) · [04 Targeted checks](#checks) · [05 Read the report](#report) · [06 Replies and revisions](#response) · [07 Report scripts](#scripts) · [08 Troubleshooting](#help)

<details>
<summary>Prompt index · 01–12</summary>

- [01 Try a one-sentence abstract](#p01)
- [02 Original research](#p02)
- [03 Narrative review](#p03)
- [04 Systematic review or meta-analysis](#p04)
- [05 Denominators, percentages and units](#p05)
- [06 Figure and caption](#p06)
- [07 Claims and citations](#p07)
- [08 One reader’s perspective](#p08)
- [09 Apply only approved changes](#p09)
- [10 Write point-by-point replies](#p10)
- [11 Verify each commitment](#p11)
- [12 Separate the external letter from author notes](#p12)

</details>

<a name="install"></a>

## 01　Install and run a first check

1. Download the [v1.0.0 ZIP](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0.zip). Extract the entire `nature-review-pro` folder into one of the locations in the [Codex skills guide](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills). Choose a personal or a project installation.
   - Windows　`%USERPROFILE%\.agents\skills\nature-review-pro\SKILL.md`
   - macOS / Linux　`~/.agents/skills/nature-review-pro/SKILL.md`
   - Project directory　`.agents/skills/nature-review-pro/SKILL.md`
2. Open the folder. You should see `SKILL.md` alongside `agents`, `references` and `scripts`. If Codex already finds a copy in `~/.codex/skills` or `$CODEX_HOME/skills`, keep that copy and skip the second installation.
3. In a new conversation, type `$nature-review-pro`. If it is missing, check for a nested folder with the same name and restart Codex. This first exercise needs no files or Python commands.

<a name="p01"></a>

### 01　Try a one-sentence abstract

```text
$nature-review-pro Review this fictional example in chat only. Students chose whether
to attend a workshop. Of the attendees, 42/60 submitted an assignment on time,
compared with 30/60 nonattendees. The abstract says “The workshop increased on-time
submission by 20%.” Check the arithmetic and the causal claim. Suggest one replacement
sentence.
```

**What to look for**　The rates are 70% and 50%. The absolute gap is 20 percentage points. Relative to the 50% baseline, the difference is 40%. Motivation could influence both attendance and timely submission. The two proportions alone cannot identify a workshop effect.

> In this self-selected sample, 42 of 60 attendees (70%) and 30 of 60 nonattendees (50%) submitted on time, a difference of 20 percentage points.

<a name="prepare"></a>

## 02　Choose a task and prepare the files

| Goal | What to supply | What to expect |
| --- | --- | --- |
| Check a passage | Passage and the relevant table or figure with its caption | A scoped judgment and proposed wording |
| Review a paper | One manuscript version, figures, tables, supplements and any journal requirements | Mock reviews, checks and a revision plan |
| Draft a response | Numbered letter, original paper and any edits | Point-by-point replies and questions for the authors |
| Check revisions | Letter, original, revision and any response | Status and evidence location for each comment |

Name the version and date. Keep earlier comments separate during a fresh independent review. Use de-identified materials only in an approved workspace. Keep manuscripts, review letters and personal data out of public repositories and issues. A mock review cannot predict an editorial decision.

Specify the language for discussion and keep replacements in the manuscript language. The v1.0.0 exporter offers two sets of fixed report labels, English (`en`) and Chinese (`zh`). Choose one for file output.

<a name="review"></a>

## 03　Match a full review to the paper

The default perspectives cover evidence and statistics, originality and alternative explanations, and writing and figures. Each reads the same version. The assessments are finalized before the lead checks the evidence. Agreement requires at least two reviewers to raise the same concern independently in isolated contexts. A shared context must be disclosed. A single observation can still be decisive.

<a name="p02"></a>

### 02　Original research

```text
$nature-review-pro Run a full pre-submission mock review of the attached study.
Identify the design, independent unit of analysis and primary outcome. Check that the
main comparison supports the conclusion. Name the contribution worth preserving and
the gap that most affects interpretation. Leave the original intact. Produce an
English Word and Markdown report with edits in the manuscript language.
```

<a name="p03"></a>

### 03　Narrative review

```text
$nature-review-pro Find one passage that explains why studies disagree and one that
simply lists studies. Look for direct evidence and a counterexample to the central
argument. State the search limits if either is missing. Propose a new paragraph
outline that preserves negative findings.
```

<a name="p04"></a>

### 04　Systematic review or meta-analysis

```text
$nature-review-pro Compare the protocol, screening diagram, included-study table and
forest plot. Check record counts, overlapping cohorts, effect direction and the
interpretation of heterogeneity. Separate what can be recalculated from what needs
more data or reanalysis. Specify which models you could actually reproduce.
```

<a name="checks"></a>

## 04　Request a focused check

<a name="p05"></a>

### 05　Denominators, percentages and units

```text
$nature-review-pro Trace the key numbers through the abstract, results and Table 1.
Show the reported value, numerator, denominator, calculation, rounding and unit.
Distinguish participants from observations. Look for missing data and different
follow-up times before calling a changed denominator an error.
```

<a name="p06"></a>

### 06　Figure and caption

```text
$nature-review-pro Read Figure 2 and its caption in isolation first. Describe what a
reader can infer. Then compare the methods and main text against the axes, units,
groups, time zero, error bars and arrows. Separate redraws from caption edits and
draft a revised caption.
```

<a name="p07"></a>

### 07　Claims and citations

```text
$nature-review-pro Select the three citations most likely to change the conclusion.
Check population, comparison, outcome and qualifications using supplied full texts
first. If searching is permitted, use only public identifiers or nonsensitive terms.
State whether you saw the full text, abstract or bibliographic record. Give the
strongest wording supported by each source.
```

<a name="p08"></a>

### 08　One reader’s perspective

```text
$nature-review-pro Read only the title, abstract and conclusion as an
interdisciplinary reader. Identify the sentence most open to misinterpretation,
explain how it could change the central claim and suggest a minimal edit. Reply in
chat from this perspective alone.
```

<a name="report"></a>

## 05　Turn the report into edits

Read the assessment and first action, then follow the identifiers. In the [sample review](../examples/review-report.md), `R1-M1` is the first reviewer’s major concern. A lowercase `m` marks a minor point. `A1` records the calculation and `A2` confirms the wording problem. Task `T1` links `R1-M1` and `A2` to a single edit.

| Label | How to act |
| --- | --- |
| `P0` | Resolve a barrier to the central claim or narrow the claim. |
| `P1` | Correct a material interpretation. One sentence can suffice. |
| `P2` | Fix a local wording, labeling or layout issue. |
| `checked / confirmed` | The record agrees with the source, or a problem has been substantiated, respectively. |
| `uncertain / missing` | The evidence is ambiguous or material is unavailable. Record why. |

`pending` is open and `drafted` means wording is ready to consider. State what remains for `check`, `partial` and `deferred`. A `verified` task needs evidence in the revised file. A `retained` passage needs a reason for keeping it.

<a name="p09"></a>

### 09　Apply only approved changes

```text
$nature-review-pro Freeze the review and apply only the agreed task T1 to a new copy.
Preserve the original. Check the abstract, body, conclusion and figures for
consistency. List the location, old text and new text. Keep anything needing new data
or an author decision open.
```

<a name="response"></a>

## 06　Reply to reviewers and check the revision

Practise prompt 10 with the [fictional letter](../examples/comments.md) and [original](../examples/original.md). Add the [revision](../examples/revised.md) for prompt 11. Keep real correspondence separate and preserve the editor, reviewer, round and numbering.

<a name="p10"></a>

### 10　Write point-by-point replies

```text
$nature-review-pro Draft a response in the language of the supplied letter. Follow its
order and numbering. Answer each part of compound comments. Separate verified changes
from planned actions, citing locations or missing evidence. List questions for the
authors separately. Never invent page numbers, lines or results.
```

<a name="p11"></a>

### 11　Verify each commitment

```text
$nature-review-pro Compare the letter, original and revision. Mark each concern
resolved, partly resolved, unresolved or awaiting confirmation. Quote remaining
conflicts and give locations. Check whether changes to the abstract reached the
conclusion and captions. If the original is unavailable, assess only what the current
version covers.
```

Compare the [draft response](../examples/response-report.md) with the [revision check](../examples/recheck-report.md). `C1.1` is verified because the abstract now gives the counts. `C1.2` is partial because the conclusion still says “increased”.

<a name="p12"></a>

### 12　Separate the external letter from author notes

```text
$nature-review-pro Prepare a short cover note and point-by-point draft in the language
of the letter. Describe only supported changes and explain disagreements. Put internal
priorities, the task table and outstanding questions in a separate author note. Flag
anything that still prevents sending. Leave the draft unsigned and unsent.
```

<a name="scripts"></a>

## 07　Optional exercise with the report scripts

Most authors can stay in chat. To reproduce the examples, unpack the [main branch source](https://github.com/CHENHANGCN/nature-review-pro/archive/refs/heads/main.zip) and run the commands from the repository root. The teaching files in `docs/examples` are separate from the skill ZIP. Use Python 3.9+ and substitute `python3` if needed. The first three commands use the standard library. The last two need `python-docx`.

```shell
python -B scripts/report.py docs/examples/review.json --check
python -B scripts/report.py docs/examples/review.json --md-only --out ../nrp-practice/review.md
python -B scripts/report.py docs/examples/response.json --check
python -B scripts/report.py docs/examples/response.json --out ../nrp-practice/response.docx
python -B scripts/report.py docs/examples/recheck.json --revised docs/examples/revised.md --out ../nrp-practice/recheck.docx
```

The first command validates a review, the second writes Markdown and the third validates a response. Each of the last two writes a Word document and matching Markdown. Pass the revision you actually checked to `--revised`. The script checks record structure and file presence and size. It cannot evaluate the text. These examples embed `reviews`, so omit `--review`. Keep live cases outside the public repository.

<a name="help"></a>

## 08　Troubleshooting and final checks

- **No Word file.** Run `python -m pip install python-docx` in the same environment or use `--md-only` with a `.md` destination.
- **Output already exists.** Choose a fresh name and check both the `.md` and `.docx` paths. Existing files are protected.
- **`No disposition`.** Check `tasks[].refs`. Link every reviewer issue, letter item and confirmed problem to a decision.
- **Only an abstract or an unreadable image.** Limit the scope and request the original image, table or source. Missing material alone says little about study quality.
- **Before sending.** Reopen the final files, check numbers, references, figures, page breaks and edit locations. Verify every completion claim. Remove internal notes and leave the sending decision to the authors.

---

[Contents](#install) · [SKILL.md](../../SKILL.md) · [reviewer.md](../../references/reviewer.md) · [adjudication.md](../../references/adjudication.md) · [response.md](../../references/response.md) · [output.md](../../references/output.md)
