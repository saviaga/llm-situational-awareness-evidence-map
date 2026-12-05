# Established vs emerging vs open

[README](../README.md) · ← [Papers by question](02-papers-by-question.md) · [Open problems](04-open-problems.md) →

Claim-level labels describe the *claim*, not the prestige of a single paper. "Best evidence" lists the sources treated as the primary support.

| Claim | Confidence | Best evidence |
| :---- | :---- | :---- |
| Models have above-chance ability to tell evaluation from deployment prompts | Well supported | [Laine et al., 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/7537726385a4a6f94321e3adf8bd827e-Abstract-Datasets_and_Benchmarks_Track.html) (NeurIPS 2024 Datasets and Benchmarks); consistent with [Needham et al., 2025](https://arxiv.org/abs/2505.23836) (preprint) and [Nguyen et al., 2025](https://arxiv.org/abs/2507.01786) (workshop) |
| Models can be prompted or trained to sandbag on capability evaluations | Well supported | [van der Weij et al., 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/b5e5753b0a0e440a6d8dc7e143617cec-Abstract-Conference.html) (ICLR 2025) |
| Models sometimes say unprompted that a contrived scenario is a test | Emerging | [Anthropic, 2025](https://assets.claude.com/963373e433e489a87a10c823c52a0a013e9172dd.pdf); [Schoen et al., 2025](https://arxiv.org/abs/2509.15541) (system card and lab report) |
| Behavior can depend on belief about training (alignment faking) and models can scheme in context | Emerging | [Greenblatt et al., 2024](https://arxiv.org/abs/2412.14093), [Meinke et al., 2024](https://arxiv.org/abs/2412.04984) (lab reports); [Phuong et al., 2026](https://doi.org/10.1609/iaseai.v2i1.43050) (IASEAI 2026) |
| Test awareness changes safety-relevant behavior, direction varying by model | Emerging | [Abdelnabi & Salem, 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/cf42f133f355e0e07a8957b508b26a1b-Abstract-Conference.html) (NeurIPS 2025 Spotlight) |
| Steering can suppress awareness in a trained model organism | Emerging | [Hua et al., 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/9334fd3a5170dbfe74eae4755f6c5f89-Abstract-Conference.html) (ICLR 2026) |
| Exact size of detection ability (for example AUC 0.83) | Emerging | [Needham et al., 2025](https://arxiv.org/abs/2505.23836); [Heidari et al., 2026](https://arxiv.org/abs/2608.21766) (preprints) |
| Safety claims should be audited for recognized evaluation | Emerging | [Vishwarupe et al., 2026](https://doi.org/10.1609/aies.v9i4.43338) (AIES 2026), framework paper |
| Models can identify what an evaluation is testing for | Open question | [Needham et al., 2025](https://arxiv.org/abs/2505.23836), side test in a preprint |
| Recognition rarely changes behavior; perceived evaluation type sets direction | Open question | [Li et al., 2026](https://arxiv.org/abs/2605.23055) (workshop; acceptance author-reported) |
| Capability-flavored awareness predicts more compliance than safety-flavored | Open question | [Zhuang & Aranguri, 2026](https://arxiv.org/abs/2608.27340) (non-archival workshop) |
| Test cues change refusals in other languages | Open question | [Garg et al., 2026](https://arxiv.org/abs/2610.22333) (preprint) |
| Out-of-context reasoning as an early sign of situational awareness | Open question | [Berglund et al., 2023](https://arxiv.org/abs/2309.00667) (preprint) |
| Evaluators can reliably remove or correct for awareness in real frontier models | Open question | No settled evidence |

One-sentence summary of the current picture: models can often tell they are being evaluated; there is early evidence from one peer-reviewed study and several lab reports that this can change their behavior; and how big the effect is, how general it is, and which purposes of a test matter most are still open.

[README](../README.md) · ← [Papers by question](02-papers-by-question.md) · [Open problems](04-open-problems.md) →
