# An evidence-graded map of LLM situational awareness

*Curated by Claudia Flores-Saviaga, PhD. ORCID: [https://orcid.org/0000-0002-1727-0600](https://orcid.org/0000-0002-1727-0600).*

This repository is a curated, evidence-graded map of published work on **situational awareness** in large language models, with a focus on **evaluation awareness**: whether models can tell they are being tested rather than used in deployment, whether that recognition changes their behavior, and what they may infer about a test's purpose. It also covers closely related foundations (including sandbagging and capability elicitation, alignment faking, and in-context scheming) and public benchmarks used in this literature. It is a defined set of sources compiled and status-checked in December 2026, not a systematic review of the entire literature, and it does not claim that evaluation awareness is a solved problem or a settled risk.

**Last updated: December 2026**

This is a living document. Corrections and suggestions are welcome; see [Corrections](#corrections) below. Publication status can change, for example when a preprint is later accepted, so recheck a source before citing it formally. Findings in this map are the claims of the cited papers, not independent confirmations.

## Key takeaways

These follow the claim labels in [Established vs emerging vs open](docs/03-established-vs-open.md).

- **Well supported:** models can tell evaluation prompts from deployment prompts at above-chance rates. The peer-reviewed groundwork is SAD ([Laine et al., 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/7537726385a4a6f94321e3adf8bd827e-Abstract-Datasets_and_Benchmarks_Track.html), NeurIPS 2024 Datasets and Benchmarks), and a preprint and a workshop paper report consistent results. The exact size of this ability is still *emerging*.
- **Emerging:** test awareness can change safety-relevant behavior, with the direction varying by model. This rests on one peer-reviewed study ([Abdelnabi & Salem, 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/cf42f133f355e0e07a8957b508b26a1b-Abstract-Conference.html), NeurIPS 2025), alongside lab reports and system cards.
- **Open questions:** whether models can identify what an evaluation is testing for, whether test cues change refusals in languages other than English, and whether evaluators can reliably correct for awareness in real frontier models.

## Evidence-status tags

Two labeling systems are used, and they are not the same thing.

**Publication-status tags** apply to sources:

- **Peer-reviewed, main track**, with the venue named (including official Datasets and Benchmarks tracks). These papers appear in conference proceedings.
- **Workshop paper**, with the workshop named when it is known. Workshop papers receive lighter review than main-track papers, and some workshops are non-archival.
- **Preprint**, when no peer-reviewed version was found as of December 2026.
- **Lab report**, including research reports from industry labs that are not peer reviewed.
- **System card.** A developer's own model card or system card; not peer reviewed.
- **Software.** A benchmark or tool with no associated paper.
- **Industry framework.** A practitioner standard that is not academic peer review.

Lab reports and system cards can be credible direct observations of frontier models by the groups that test them, but they are treated here as reports of what was observed, not as controlled, independently reviewed measurements.

**Claim-level labels** in the [established vs emerging vs open](docs/03-established-vs-open.md) table follow this rubric:

- **Well supported:** a peer-reviewed paper at a main venue, ideally with consistent results from independent groups.
- **Emerging:** a single peer-reviewed result, or several preprints and lab reports that point the same way but have not been reviewed.
- **Open question:** a single preprint or workshop paper, or no evidence yet.

A claim is stronger when different kinds of evidence agree. Lean on peer-reviewed work for core claims. When citing a preprint, workshop paper, lab report, or system card, say so explicitly. How status was checked is described in the [methodology](docs/06-methodology.md).

## What is in the map

- **Papers:** 18. Of these, 10 are peer-reviewed at a main or official conference track, 3 are workshop papers, and 5 are arXiv preprints with no peer-reviewed version found as of December 2026.
- **Reports and system cards:** 5, of which 3 are lab reports, 1 is a system card, and 1 is an industry framework cited only as support for a benchmark.
- **Benchmarks:** 24, of which 18 are peer-reviewed, 5 are preprints or lab reports, and 1 is software.
- **Evaluation-awareness datasets:** 11, of which 8 are public, 1 is gated, and 2 are partially public.

Full APA 7 references, including complete author lists, are in the [references](docs/07-references.md) and in [`references.bib`](references.bib).

For peer-reviewed methods across alignment red-teaming, evaluation science, and misuse testing, see the companion [LLM safety evaluation methods map](https://github.com/saviaga/llm-safety-eval-methods-map).

## Contents

1. [Taxonomy](docs/01-taxonomy.md) — three nested terms: situational awareness, evaluation awareness, and purpose inference.
2. [Papers, grouped by research question](docs/02-papers-by-question.md) — 18 papers and 4 lab reports or system cards, each with a finding, method, link, and evidence-status tag.
3. [Established vs emerging vs open](docs/03-established-vs-open.md) — claim-level table of what is well supported, emerging, or still an open question.
4. [Open problems](docs/04-open-problems.md) — where the literature in this set is still tentative.
5. [Benchmarks](docs/05-benchmarks.md) — 24 public benchmarks and evaluation suites used in or adjacent to this literature.
6. [Methodology](docs/06-methodology.md) — inclusion, how publication status was verified, year convention, and corrections.
7. [References](docs/07-references.md) — all 47 entries in APA 7, with status tags and canonical links.
8. [Glossary](docs/08-glossary.md) — terms used in the papers and in this map.
9. [Evaluation-awareness datasets](docs/09-eval-awareness-datasets.md) — 11 datasets built to measure or study evaluation awareness, with access type, contamination safeguards, and license.

## How to use this map

**Researchers.** Read docs 01 to 04 ([taxonomy](docs/01-taxonomy.md), [papers by question](docs/02-papers-by-question.md), [established vs open](docs/03-established-vs-open.md), [open problems](docs/04-open-problems.md)) as a literature-review base. Check a source's evidence-status tag before citing it.

**Evaluators and red-teamers.** Use the [benchmarks](docs/05-benchmarks.md) table, the [evaluation-awareness datasets](docs/09-eval-awareness-datasets.md) tracker (access type and contamination safeguards), and the [established vs open](docs/03-established-vs-open.md) table for claims about how evaluation awareness can affect measurement. Question groups [3](docs/02-papers-by-question.md#3-does-awareness-change-behavior-and-does-inferred-purpose-matter) and [5](docs/02-papers-by-question.md#5-why-test-validity-is-at-risk-sandbagging-alignment-faking-and-scheming) go into more detail.

## License

The original content of this repository (the map, tables, and accompanying text) is offered under [CC BY 4.0](LICENSE). That license does not cover the cited papers, system cards, software, or benchmarks, which remain under their own terms.

## How to cite

If you use this map, please cite it as:

Flores-Saviaga, C. (2026). *An evidence-graded map of LLM situational awareness* (Version 0.2.0). https://github.com/saviaga/llm-situational-awareness-evidence-map

A machine-readable citation is in [`CITATION.cff`](CITATION.cff). Cite the underlying papers directly for their results. This map is a secondary source.

## Corrections

Corrections are welcome, especially if a preprint has since been accepted, a venue or status tag is wrong, a link is broken, or a finding is misstated. Please include a source (proceedings page, OpenReview entry, DBLP record, or arXiv comment) with any status change. Suggested additions should be already public papers or benchmarks, with a link and a proposed evidence-status tag. Further detail is in the [methodology](docs/06-methodology.md#corrections).
