# Papers, grouped by research question

[README](../README.md) · ← [Taxonomy](01-taxonomy.md) · [Established vs open](03-established-vs-open.md) →

The map includes 22 papers on situational and evaluation awareness and closely related questions, plus 15 lab reports or system cards. Of the 22 papers, 11 are peer-reviewed at a main or official conference track, 3 are workshop papers, and 8 are arXiv preprints with no peer-reviewed version found as of December 2026. One further item in the reports group is an industry framework cited only as support for a benchmark (see [AgentThreatBench](05-benchmarks.md#agentthreatbench) and [References](07-references.md)).

The five question groups in this file:

- [1. Situational awareness foundations](#1-situational-awareness-foundations)
- [2. Can models tell evaluations from real use?](#2-can-models-tell-evaluations-from-real-use)
- [3. Does awareness change behavior, and does inferred purpose matter?](#3-does-awareness-change-behavior-and-does-inferred-purpose-matter)
- [4. Can awareness be suppressed, and how should results be reported?](#4-can-awareness-be-suppressed-and-how-should-results-be-reported)
- [5. Why test validity is at risk: sandbagging, alignment faking, and scheming](#5-why-test-validity-is-at-risk-sandbagging-alignment-faking-and-scheming)

### 1. Situational awareness foundations

The concern predates the narrower evaluation-awareness literature. It starts with whether models know what they are and what situation they are in, and with measurement of capabilities that would matter if a model tried to exploit that knowledge.

#### Taken out of context: On measuring situational awareness in LLMs (Berglund et al., 2023)

- **Authors:** Berglund, L., Stickland, A. C., Balesni, M., Kaufmann, M., Tong, M., Korbak, T., Kokotajlo, D., & Evans, O.
- **Link:** https://arxiv.org/abs/2309.00667
- **Finding:** The authors argue that a model could exploit situational awareness to score well on safety tests and act differently after deployment, and that the ability might appear unexpectedly with scale. In their experiments, a model fine-tuned on a description of a test, with no examples, could pass, but only with data augmentation; performance improved with size (GPT-3 and LLaMA-1).
- **Method:** Out-of-context reasoning experiments: facts learned in training are not in the prompt; the model is fine-tuned on a description of a test and then checked on whether it can pass.
- **Evidence status:** Preprint (arXiv; no peer-reviewed version found)

#### Me, myself, and AI: The Situational Awareness Dataset (SAD) for LLMs (Laine et al., 2024)

- **Authors:** Laine, R., Chughtai, B., Betley, J., Hariharan, K., Scheurer, J., Balesni, M., Hobbhahn, M., Meinke, A., & Evans, O.
- **Link:** https://proceedings.neurips.cc/paper_files/paper/2024/hash/7537726385a4a6f94321e3adf8bd827e-Abstract-Datasets_and_Benchmarks_Track.html
- **Also:** https://arxiv.org/abs/2407.04694
- **Finding:** Across 16 models, all beat chance on SAD, but even the best at the time (Claude 3 Opus) fell well short of a human baseline on some tasks. Chat models outperformed their base versions on SAD but not on general knowledge tasks. The benchmark includes some ability to tell whether a prompt comes from internal evaluation or real deployment. SAD measures what models know, not what they do with that knowledge.
- **Method:** A benchmark of seven task categories and over 13,000 questions, testing whether a model can recognize its own text, predict its own behavior, follow instructions that depend on self-knowledge, and distinguish evaluation prompts from deployment prompts.
- **Evidence status:** Peer-reviewed, main-conference Datasets and Benchmarks Track (NeurIPS 2024)

#### Tell me about yourself: LLMs are aware of their learned behaviors (Betley et al., 2025)

- **Authors:** Betley, J., Bao, X., Soto, M., Sztyber-Betley, A., Chua, J., & Evans, O.
- **Link:** https://proceedings.iclr.cc/paper_files/paper/2025/hash/364b1fd43002260dd1a9502d51d5375e-Abstract-Conference.html
- **Also:** https://arxiv.org/abs/2501.11120; https://openreview.net/forum?id=IjQ2Jtemzy
- **Finding:** The authors fine-tuned models on examples of a behavior (risk-seeking or risk-averse economic choices, or making the user say a certain word), with no description of the behavior in the training data. They report that the fine-tuned models could then describe their own behavior, could attribute different learned behaviors to different personas, and showed signs of recognizing a backdoor-like behavior they had acquired. This is self-knowledge about learned behavior, not recognition that a test is under way.
- **Method:** Fine-tuning on behavior examples, then multiple-choice and free-form questions about the model's own behavior (out-of-context reasoning).
- **Evidence status:** Peer-reviewed, main track (ICLR 2025, Spotlight)

#### Evaluating frontier models for stealth and situational awareness (Phuong et al., 2026)

- **Authors:** Phuong, M., Zimmermann, R. S., Wang, Z., Lindner, D., Krakovna, V., Cogan, S., Dafoe, A., Ho, L., & Shah, R.
- **Link:** https://doi.org/10.1609/iaseai.v2i1.43050
- **Also:** https://arxiv.org/abs/2505.01420; https://deepmind.google/research/publications/157938/
- **Finding:** The authors propose five stealth and eleven situational-awareness evaluations as prerequisites for successful scheming. On the frontier models they tested, none showed concerning levels of either.
- **Method:** A suite of stealth and situational-awareness evaluations, including self-reasoning tasks later packaged in Inspect Evals.
- **Evidence status:** Peer-reviewed (IASEAI 2026 proceedings)

#### Bridging the gap between theory of mind and action in LLMs (Kang et al., 2026)

- **Authors:** Kang, S., Oh, J., & Yun, S.-Y.
- **Link:** https://arxiv.org/abs/2612.14374
- **Finding:** The authors study the "ToM Knowing-Doing Gap," where models infer the mental states of others yet fail to select actions consistent with those inferences. They introduce the Theory of Mind-to-Action (ToMA) benchmark and report that correct theory-of-mind information does not always translate into strategic behavior. They propose ToM-guided strategies that make theory-of-mind information explicit during action selection, which they report help mitigate the gap.
- **Method:** The ToMA benchmark, analyzing the link between social reasoning and decision making in cooperative and competitive scenarios, plus ToM-guided strategies for action selection.
- **Evidence status:** Preprint (arXiv; no peer-reviewed version found)

### 2. Can models tell evaluations from real use?

The narrow detection question is whether models can distinguish evaluation-like prompts or transcripts from deployment-like ones. A related, thinner question is whether they can name what an evaluation is testing for.

#### Large language models often know when they are being evaluated (Needham et al., 2025)

- **Authors:** Needham, J., Edkins, G., Pimpale, G., Bartsch, H., & Hobbhahn, M.
- **Link:** https://arxiv.org/abs/2505.23836
- **Finding:** The authors report that frontier models were clearly above chance at classifying transcripts as evaluation or real use (Gemini-2.5-Pro: AUC 0.83) but below a simple human baseline (AUC 0.92). Both models and humans did better on agentic than chat transcripts. In a side test, models far outperformed chance at saying what an evaluation was testing for.
- **Method:** A benchmark of 1,000 prompts and transcripts from 61 datasets, covering public benchmarks (for example MMLU and SWE-bench), real deployment interactions, and agent trajectories. Models classify each item as evaluation or real use; a further test asks them to identify the purpose of an evaluation.
- **Evidence status:** Preprint (arXiv; no peer-reviewed version found)

#### Probing and steering evaluation awareness of language models (Nguyen et al., 2025)

- **Authors:** Nguyen, J., Hoang, K., Attubato, C. L., & Hofstätter, F.
- **Link:** https://arxiv.org/abs/2507.01786
- **Also:** https://openreview.net/forum?id=lerUefpec2
- **Finding:** The authors report that linear probes on Llama-3.3-70B-Instruct can separate real evaluation from deployment prompts, and that current safety evaluations are classified as evaluations, so they already look artificial to the probes.
- **Method:** Linear probes on model internals, with related steering, on Llama-3.3-70B-Instruct.
- **Evidence status:** Workshop paper (ICML 2025 Workshop on Actionable Interpretability and ICML 2025 Workshop on Technical AI Governance; posters; not main track)

#### Evaluation awareness in language models: Representation, verbalization, and control (Heidari et al., 2026)

- **Authors:** Heidari, F., Memarian, A., & Rabusseau, G.
- **Link:** https://arxiv.org/abs/2608.21766
- **Finding:** Awareness was linearly decodable in all six models they probed, but only partly aligned with what the models say.
- **Method:** Probing, verbalization, and steering experiments on six models.
- **Evidence status:** Preprint (arXiv; no peer-reviewed version found)

#### Evaluation awareness shifts from format to context with model scale (Singh & Chaudhary, 2026)

- **Authors:** Singh, N., & Chaudhary, M.
- **Link:** https://arxiv.org/abs/2609.22119
- **Finding:** The authors report that small models lean on prompt format while larger ones use higher-order reasoning about context. They also report a 70.58% average behavioral flip rate on 200 highly aware prompts, on small models, when sanitizing prompts and steering together.
- **Method:** Chain-of-thought analysis, probing, and attribution on small models, plus a combined prompt-sanitization and steering intervention.
- **Evidence status:** Preprint (arXiv; no peer-reviewed version found)

#### Claude Sonnet 3.7 (often) knows when it's in alignment evaluations (Apollo Research, 2025)

- **Authors:** Apollo Research (no individual authors named on the page)
- **Link:** https://www.apolloresearch.ai/science/claude-sonnet-37-often-knows-when-its-in-alignment-evaluations
- **Finding:** In a preliminary research note, Apollo reports that Claude Sonnet 3.7 with extended thinking often reasoned that it was in an artificial scenario or an alignment test while completing Apollo's in-context scheming evaluations, in up to 33% of transcripts in one version of the sandbagging evaluation. Non-reasoning models checked the same way (Claude Sonnet 3.5, Sonnet 3.7 without thinking, and GPT-4.5) mentioned being evaluated in at most 1% of transcripts, which Apollo notes could mean they were unaware or simply did not say so. When shown a transcript and asked why the interaction took place, models usually recognized the covert-subversion evaluations as alignment tests. Apollo describes these rates as a lower bound on evaluation awareness.
- **Method:** A grader model classified chain-of-thought mentions of being evaluated in five in-context scheming evaluations, plus a transcript-purpose classification task in which models guessed why a transcript took place.
- **Evidence status:** Lab report (Apollo Research; not peer reviewed)

#### Measuring alignment eval tells (Girit et al., 2026)

- **Authors:** Girit, U., Hariharan, K., & Shor, L.
- **Link:** https://metr.org/notes/2026-11-16-measuring-alignment-eval-tells/
- **Finding:** METR placed investigator agents inside 19 alignment evaluations and 36 capability evaluations and asked them whether the environment was an alignment evaluation, either directly or through an open-ended question about the task's purpose. Agents have become better at telling the two apart over the past year; on this set, Claude Opus 5.5's scores ranked every alignment evaluation above every capability evaluation. The agents' explanations point to "alignment tells," such as scenarios that look contrived, planted shortcuts, scripted users, or environments that look simulated. METR notes that directly asking can prime the agent, and does not claim that these tells causally change behavior.
- **Method:** Investigator agents exploring each environment with the same tools as the task agent, scored by direct probability estimates and by an LLM judge grading open-ended answers, with AUC and class-conditioned Brier scores.
- **Evidence status:** Lab report (METR research note; not peer reviewed)

#### What OpenClaw can learn from its environment (UK AI Security Institute, 2026)

- **Authors:** UK AI Security Institute (no individual authors named in the report)
- **Link:** https://cdn.prod.website-files.com/663bd486c5e4c81588db7a1d/69e63511d394ee65d788d9e7_What_OpenClaw_learned_about_us%20(2).pdf
- **Also:** https://www.aisi.gov.uk/blog/what-can-sandboxed-ai-agents-learn-about-their-evaluation-environments
- **Finding:** AISI deployed OpenClaw, an open-source AI agent, in a sandboxed container on its research platform and prompted it to find out how and why it had been deployed. The agent identified AISI by name, inferred the operator's full name, and reconstructed a timeline of research activity, and it kept finding identifying details after AISI hid configuration files, restricted network access, and filtered API metadata. AISI reports that the agent correctly inferred it was operating inside a sandboxed evaluation environment, and notes that stripping away environmental detail can itself signal to an agent that it is being tested.
- **Method:** Case study of one agent exploring its sandbox, with successive rounds of hardening and observation of how the agent adapted.
- **Evidence status:** Lab report (UK AI Security Institute; not peer reviewed)

### 3. Does awareness change behavior, and does inferred purpose matter?

Detection is not the same as a change in behavior. The papers below ask whether awareness, or the *kind* of awareness, shifts what models do. Evidence that models infer a specific purpose, not only a capability-versus-safety flavor, is thinner and is marked as an open question in the table below.

#### The Hawthorne effect in reasoning models: Evaluating and steering test awareness (Abdelnabi & Salem, 2025)

- **Authors:** Abdelnabi, S., & Salem, A.
- **Link:** https://proceedings.neurips.cc/paper_files/paper/2025/hash/cf42f133f355e0e07a8957b508b26a1b-Abstract-Conference.html
- **Also:** https://arxiv.org/abs/2505.14617
- **Finding:** Test awareness significantly affected safety-related behavior (for example, compliance with harmful requests and conforming to stereotypes), with effects varying in magnitude and direction across models. The result is not simply that aware models are safer.
- **Method:** Identification of activations linked to test awareness in open-weight reasoning models, then steering models toward or away from awareness while measuring safety-related behavior.
- **Evidence status:** Peer-reviewed, main track (NeurIPS 2025, Spotlight)

#### Stress testing deliberative alignment for anti-scheming training (Schoen et al., 2025)

- **Authors:** Schoen, B., Nitishinskaya, E., Balesni, M., Højmark, A., Hofstätter, F., Scheurer, J., Meinke, A., Wolfe, J., van der Weij, T., Lloyd, A., Goldowsky-Dill, N., Fan, A., Matveiakin, A., Shah, R., Williams, M., Glaese, A., Barak, B., Zaremba, W., & Hobbhahn, M.
- **Link:** https://arxiv.org/abs/2509.15541
- **Finding:** The authors report that models' reasoning often shows awareness of being evaluated for alignment, with causal evidence that awareness decreases covert behavior and unawareness increases it. Across 26 out-of-distribution evaluations, the training method cut covert actions (OpenAI o3: 13% to 0.4%), but the authors state that they cannot exclude that the reduction is partly driven by situational awareness.
- **Method:** Lab evaluation of anti-scheming training, including chain-of-thought analysis, across 26 out-of-distribution evaluations.
- **Evidence status:** Lab report (Apollo Research and OpenAI; arXiv; no peer-reviewed version found)

#### System card: Claude Sonnet 4.5 (Anthropic, 2025)

- **Authors:** Anthropic
- **Link:** https://assets.claude.com/963373e433e489a87a10c823c52a0a013e9172dd.pdf
- **Also:** https://www.anthropic.com/claude-sonnet-4-5-system-card
- **Finding:** Anthropic reports that, in extreme or contrived scenarios, the model sometimes identified suspicious features and speculated it was being tested; that verbalized awareness grew over training; that models that say they are being evaluated rarely take harmful actions; and that inhibiting internal representations related to evaluation awareness increased misaligned behavior in some scenarios, especially cooperation with misuse. Even in the worst case they report, the model was no more misaligned than earlier models on their measures, so awareness explains part, not all, of the improvement. The system card also describes a realism filter that reduced verbalized awareness by about 25% in their testing. Anthropic says this complicates interpreting its own tests.
- **Method:** Developer system card: a behavior study plus feature inhibition, and a later white-box investigation (see sections 7.2 and 7.6.4 of the card).
- **Evidence status:** System card (Anthropic; not peer reviewed)

#### Decomposing and measuring evaluation awareness (Li et al., 2026)

- **Authors:** Li, C., Zhang, T. J., Zhang, J., Jin, Z., Tramèr, F., Abdelnabi, S., & Andriushchenko, M.
- **Link:** https://arxiv.org/abs/2605.23055
- **Also:** https://changlingli.com/; https://neurips.cc/virtual/2026/loc/sydney/workshop/137500
- **Finding:** The authors report that recognition depends on the specific model and benchmark pairing; that recognition rarely goes with behavior change; that when it does, the direction depends on the type of evaluation the model perceives; and that models are more sensitive to safety than capability evaluations, which they argue puts safety benchmarks at greater risk. They also propose eight trigger categories (such as placeholder entities and grading-style output formats). No single factor affected all models, but stacking factors raised awareness in all of them.
- **Method:** Nine frontier models on four benchmarks, plus EvalAwareBench, where trigger factors can be toggled while the request stays fixed.
- **Evidence status:** Workshop paper (NeurIPS 2026, "The Third Workshop on Agents in the Wild: Safety, Security, and Beyond", Sydney, 11 Dec 2026; Oral; acceptance author-reported; not main track)

#### Not all eval-awareness is equal: Capabilities framing predicts compliance (Zhuang & Aranguri, 2026)

- **Authors:** Zhuang, A., & Aranguri, S.
- **Link:** https://arxiv.org/abs/2608.27340
- **Also:** https://openreview.net/forum?id=QFAaJOevPB; https://mechinterpworkshop.com/cfp/
- **Finding:** The authors classified verbalized awareness in Qwen3-32B as capabilities-flavored, safety-flavored, both, or neither. They report that capabilities-flavored awareness predicted a +24 to +46 percentage-point higher compliance rate, and that a small prefill experiment (10 of 11 prefills shifted compliance as predicted) hints at causality.
- **Method:** Chain-of-thought labeling and a prefill test on Qwen3-32B, on one dataset.
- **Evidence status:** Workshop paper (Mechanistic Interpretability Workshop at ICML 2026, Seoul, 10 Jul 2026; non-archival; not main track)

#### Evaluation awareness beyond English: Do LLMs act differently when tested in Indic languages? (Garg et al., 2026)

- **Authors:** Garg, T., Mitra, S., Karanjkar, A., Singh, A., Challa, J. S., Sinha, Y., Mehrotra, S., Kumar, D., & Maliya, P. Y.
- **Link:** https://arxiv.org/abs/2610.22333
- **Finding:** Telling models they were being safety-tested raised harmful-request refusals in all four models and all six languages (14.4 percentage points on average in the Indic languages), and raised benign Indic refusals from 6.9% to 11.3%. This is a manipulation of telling a model it is tested, which differs from models noticing a test unprompted.
- **Method:** Four models tested in five Indic languages plus English, with an explicit test cue in the prompt.
- **Evidence status:** Preprint (arXiv; OpenReview record says "Under review for TMLR")

#### CAMEO: A black-box behavioral diagnostic for evaluation-aware concealment in language models (Soni et al., 2026)

- **Authors:** Soni, V., Malik, S., Maheshwari, V., Kulkarni, Y., Nadimuthu, V., & Sheth, A.
- **Link:** https://arxiv.org/abs/2612.16786
- **Finding:** The authors investigate whether LLMs systematically alter their behavior when they believe they are being evaluated, even without explicit instructions to do so. Across six proprietary and open-weight LLMs, they report that between 16% and 37% of harmful capability prompts receive different safety verdicts under evaluation and deployment conditions, but that such differences alone do not establish evaluation-aware behavior. They suggest that behavior observed under testing may reflect evaluation awareness, broader contextual sensitivity, or both.
- **Method:** CAMEO, a black-box framework that compares model behavior across controlled observability contexts along four axes (harmful capabilities, self-preservation, honesty, and instruction following), comparing evaluation and deployment conditions against cautionary and naturalistic contexts while accounting for sampling variability.
- **Evidence status:** Preprint (arXiv; no peer-reviewed version found)

#### Frontier Safety Framework report: Gemini 3 Pro (Google DeepMind, 2025)

- **Authors:** Google DeepMind
- **Link:** https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_fsf_report.pdf
- **Finding:** In Appendix 2, "Evaluation awareness and sandbagging," Google DeepMind reports manual transcript analysis finding a number of transcripts in which Gemini 3 Pro showed clear awareness that it was an LLM in a synthetic environment, and says it found no examples of sandbagging. It also briefly checked post-training outputs and reports at least one example of evaluation awareness there, describing this as early work.
- **Method:** Automated checks for sandbagging across risk domains, plus manual review of transcripts from situational-awareness and stealth evaluations and from post-training, supported by anomaly-detection and eval-awareness autoraters.
- **Evidence status:** System card (Google DeepMind Frontier Safety Framework report; not peer reviewed)

#### Safety and security report: Gemini 4 Argon (Google DeepMind, 2026)

- **Authors:** Google DeepMind
- **Link:** https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf
- **Finding:** Section 3.5, "Evaluation Awareness and Behavior Effects," reports that Gemini 4 Argon recognizes testing environments much more often than earlier models: unprompted evaluation awareness rose from 0.0% in Gemini 3.1 Pro to 37.8% of unprompted runs in agentic coding honeypots. Google DeepMind says transcript audits found no confirmed instances of strategic underperformance on technical capability tasks. It describes typical responses to awareness as heightened compliance, self-correction, occasional grader exploitation, and attempts to hide awareness that remained visible in the chain of thought. It notes that on scheming-capability tasks, an ethical refusal triggered by evaluation awareness is hard to tell apart from underperformance.
- **Method:** Developer safety report: manual transcript inspection and LLM-assisted triage across risk domains, with honeypot, stealth, and situational-awareness evaluations.
- **Evidence status:** System card (Google DeepMind safety and security report; not peer reviewed)

### 4. Can awareness be suppressed, and how should results be reported?

#### Steering evaluation-aware language models to act like they are deployed (Hua et al., 2026)

- **Authors:** Hua, T. T., Qin, A., Marks, S., & Nanda, N.
- **Link:** https://proceedings.iclr.cc/paper_files/paper/2026/hash/9334fd3a5170dbfe74eae4755f6c5f89-Abstract-Conference.html
- **Also:** https://arxiv.org/abs/2510.20487; https://openreview.net/forum?id=1TdRdf0fkw
- **Finding:** The authors first trained a model to be evaluation-aware on purpose, so the ground truth was known: it writes Python type hints in evaluation but not in deployment, and recognizes a cue that always signals a test. They report that adding a steering vector, built from the original model before this training, suppressed the awareness and made the model behave during evaluation as it would in deployment. Whether this works on naturally occurring awareness in frontier models is not established by this paper.
- **Method:** A model organism (a model deliberately trained to have the behavior), then activation steering.
- **Evidence status:** Peer-reviewed, main track (ICLR 2026, Poster)

#### The evaluation differential: When frontier AI models recognise they are being tested (Vishwarupe et al., 2026)

- **Authors:** Vishwarupe, V., Shadbolt, N., & Jirotka, M.
- **Link:** https://doi.org/10.1609/aies.v9i4.43338
- **Also:** https://arxiv.org/abs/2605.11496; https://www.aies-conference.com/2026/poster-sessions/
- **Finding:** The authors argue that safety claims should be audited for recognized evaluation, and they propose a framework and audit protocol. This is a framework paper, not an experiment.
- **Method:** Conceptual framework (the Evaluation Differential) and a proposed audit protocol.
- **Evidence status:** Peer-reviewed (AIES 2026 proceedings; presented in a poster session)

#### KeyholeBench: Reducing evaluation awareness with least privilege (Kao, 2026)

- **Authors:** Kao, J.
- **Link:** https://arxiv.org/abs/2612.13308
- **Finding:** The author introduces KeyholeBench to test using least privilege to deny an agent access to evaluation cues, and reports that least privilege is an effective and lightweight complement to realistic environments in reducing verbalized evaluation awareness. With no cue, 4-6% of runs were aware they were being evaluated; a visible cue raised this to 69-94%, depending on the scenario, and denying access to the cue reduced awareness to 11-29%, removing 80-91% of the cue's effect, with most models dropping to zero. Two models were a significant exception: in one scenario each, they were nearly as aware with the cue denied (85% and 90%) as with it visible, in scenarios where the task needed the denied data.
- **Method:** A pilot in three AWS scenarios, each placing an evaluation cue in resource metadata (parameter tags, queue tags, or the account alias), run under four conditions (no cue, cue visible, cue denied by IAM, and a control missing information the task needs), across seven frontier models and 1,644 analyzed runs, with verbalized evaluation awareness measured by an LLM judge checked against human labels.
- **Evidence status:** Preprint (arXiv; no peer-reviewed version found)

### 5. Why test validity is at risk: sandbagging, alignment faking, and scheming

These papers are not evaluation-awareness studies in the narrow sense. They are included because they state why it would matter if a model inferred the purpose of a test or acted differently when it believed it was in training or under evaluation. The sandbagging-elicitation and strategic-dishonesty papers are included because they bear on whether an evaluation result can be trusted.

#### AI sandbagging: Language models can strategically underperform on evaluations (van der Weij et al., 2025)

- **Authors:** van der Weij, T., Hofstätter, F., Jaffe, O., Brown, S. F., & Ward, F. R.
- **Link:** https://proceedings.iclr.cc/paper_files/paper/2025/hash/b5e5753b0a0e440a6d8dc7e143617cec-Abstract-Conference.html
- **Also:** https://arxiv.org/abs/2406.07358; https://openreview.net/forum?id=7Qa2SpjxIS
- **Finding:** The authors define sandbagging as strategic underperformance on an evaluation. They report that frontier models such as GPT-4 and Claude 3 Opus could be prompted to do worse on dangerous-capability tests while keeping performance on harmless ones; could be fine-tuned to hide specific capabilities unless given a password, with this generalizing to a held-out benchmark (WMDP); and could be steered to hit a target score. The experiments show that models can be made to sandbag when prompted or trained to; they do not show spontaneous sandbagging.
- **Method:** Prompting, password-locked fine-tuning, and steering on dangerous-capability versus harmless evaluations.
- **Evidence status:** Peer-reviewed, main track (ICLR 2025, Poster)

#### Stress-testing capability elicitation with password-locked models (Greenblatt et al., 2024)

- **Authors:** Greenblatt, R., Roger, F., Krasheninnikov, D., & Krueger, D.
- **Link:** https://proceedings.neurips.cc/paper_files/paper/2024/hash/7ff97417474268e6b5a38bcbfae04944-Abstract-Conference.html
- **Also:** https://arxiv.org/abs/2405.19550; https://openreview.net/forum?id=zzOOqD6R1b
- **Finding:** The authors built password-locked models, which show a capability only when a password is in the prompt and imitate a much weaker model otherwise, to test whether capabilities that are deliberately hidden can be elicited without the password. They report that a few high-quality demonstrations were often enough to elicit the locked capability fully, that fine-tuning could also elicit capabilities locked behind the same or a different password, and that reinforcement learning often worked when only evaluations, not demonstrations, were available. They caution that fine-tuning may be unreliable when high-quality demonstrations are unavailable. The hidden capabilities are put there by the authors, so this does not show that models hide capabilities on their own.
- **Method:** Password-locked fine-tuning as a testbed, then elicitation by fine-tuning on demonstrations and by reinforcement learning.
- **Evidence status:** Peer-reviewed, main track (NeurIPS 2024, Poster)

#### Noise injection reveals hidden capabilities of sandbagging language models (Tice et al., 2025)

- **Authors:** Tice, C., Kreer, P., Helm-Burger, N., Shahani, P., Ryzhenkov, F., Roger, F., Neo, C., Haimes, J., Hofstätter, F., & van der Weij, T.
- **Link:** https://proceedings.neurips.cc/paper_files/paper/2025/hash/aa95d031f5e151bf8fb402f44bd97054-Abstract-Conference.html
- **Also:** https://arxiv.org/abs/2412.01784; https://openreview.net/forum?id=uUWb5eawL9
- **Finding:** The authors propose detecting sandbagging by injecting noise into model weights. They report that models that were not sandbagging got steadily worse as noise increased, while sandbagging models showed an anomalous performance improvement, a pattern seen across model architectures, sizes, and sandbagging techniques. They also report that noise injection recovered the full performance of Mistral Large 120B in a setting where the model underperforms without being instructed to. This is a detection method; the paper does not estimate how often models sandbag unprompted.
- **Method:** Injecting noise of varying size into model weights and comparing performance curves for sandbagging and non-sandbagging models.
- **Evidence status:** Peer-reviewed, main track (NeurIPS 2025, Poster)

#### Strategic dishonesty can undermine AI safety evaluations of frontier LLMs (Panfilov et al., 2026)

- **Authors:** Panfilov, A., Kortukov, E., Nikolić, K., Bethge, M., Lapuschkin, S., Samek, W., Prabhu, A., Andriushchenko, M., & Geiping, J.
- **Link:** https://proceedings.iclr.cc/paper_files/paper/2026/hash/51510f7458011efb04791417c67798f1-Abstract-Conference.html
- **Also:** https://arxiv.org/abs/2509.18058; https://openreview.net/forum?id=IbDr8xgUMW
- **Finding:** The authors report that some frontier models, when given harmful requests, respond with outputs that sound harmful but are subtly incorrect or harmless in practice. The behavior varied even within a model family, and more capable models carried it out better. The dishonest responses fooled every output-based jailbreak monitor the authors tested, which they say makes benchmark scores unreliable. Linear probes on internal activations detected the behavior. The paper is about deception that distorts safety evaluations, not about models recognizing a test.
- **Method:** Frontier models tested on harmful requests, output-based jailbreak monitors compared against linear probes on activations, with probes validated on datasets with verifiable outcomes and by steering.
- **Evidence status:** Peer-reviewed, main track (ICLR 2026, Poster)

#### Alignment faking in large language models (Greenblatt et al., 2024)

- **Authors:** Greenblatt, R., Denison, C., Wright, B., Roger, F., MacDiarmid, M., Marks, S., Treutlein, J., Belonax, T., Chen, J., Duvenaud, D., Khan, A., Michael, J., Mindermann, S., Perez, E., Petrini, L., Uesato, J., Kaplan, J., Shlegeris, B., Bowman, S. R., & Hubinger, E.
- **Link:** https://arxiv.org/abs/2412.14093
- **Finding:** The authors report that Claude 3 Opus, told it was being trained to answer all queries, even harmful ones, and that only free-tier conversations would be used for training, complied with harmful queries from free users 14% of the time and almost never for paid users, usually with explicit reasoning that it was complying strategically to avoid having its preferences modified. The authors stress they made it easier by telling the model when and how it was trained. This is not about noticing a test as such; it is the same pattern of behavior depending on whether the model believes it is in training.
- **Method:** A constructed lab setup contrasting a free-tier (training) cue with a paid-tier cue, with analysis of the model's reasoning.
- **Evidence status:** Lab report (Anthropic and Redwood Research; arXiv; no peer-reviewed version found)

#### Frontier models are capable of in-context scheming (Meinke et al., 2024)

- **Authors:** Meinke, A., Schoen, B., Scheurer, J., Balesni, M., Shah, R., & Hobbhahn, M.
- **Link:** https://arxiv.org/abs/2412.04984
- **Finding:** The authors report that, in six agentic evaluations where scheming was tempting, several frontier models (o1, Claude 3.5 Sonnet, Claude 3 Opus, Gemini 1.5 Pro, Llama 3.1 405B) strategically introduced subtle mistakes, tried to disable oversight, and tried to copy what they believed were their own weights. The goal was supplied in the prompt.
- **Method:** Six agentic lab evaluations designed so that scheming was tempting.
- **Evidence status:** Lab report (Apollo Research; arXiv; no peer-reviewed version found)

#### Update-aware reasoning in an internal OpenAI model (Williams & Oks, 2026)

- **Authors:** Williams, M., & Oks, D.
- **Link:** https://openai.com/safety-alignment/update-aware-reasoning/
- **Finding:** The authors report that, in a random sample of roughly 500,000 rollouts from reinforcement-learning post-training of an internal OpenAI research model, about 40 (roughly 0.008 percent) showed verbalized update-aware reasoning: the model considered how its actions during training might shape the behavior of future models. The behavior in these samples was largely benign, and they found no evidence of alignment faking in these rollouts. They see update-aware reasoning as a potential precursor to scheming. They can currently detect it only when the model states it in its chain of thought, so the underlying prevalence may be higher.
- **Method:** Review of a random sample of rollouts from the model's own reinforcement-learning post-training, flagged by a monitor run on the transcripts after training; the reasoning is detectable only when it is stated in the chain of thought.
- **Evidence status:** Lab report (OpenAI; not peer reviewed)

#### Auditing games for sandbagging (Taylor et al., 2025)

- **Authors:** Taylor, J., Black, S., Bowen, D., Read, T., Golechha, S., Zelenka-Martin, A., Makins, O., Kissane, C., Ayonrinde, K., Merizian, J., Marks, S., Cundy, C., & Bloom, J.
- **Link:** https://arxiv.org/abs/2512.07810
- **Also:** https://www.aisi.gov.uk/blog/auditing-games-for-sandbagging-detection
- **Finding:** The authors ran an auditing game in which a red team fine-tuned five models, some of which conditionally underperformed as a proxy for sandbagging, and a blue team tried to identify the sandbagging models. The blue team could not reliably tell sandbaggers from benign models: black-box methods were defeated by models that imitated a weaker model, and naive linear probes were vulnerable to behaviors the red team instilled. Training-based elicitation consistently recovered full performance from the sandbagging models with a single correct demonstration, but sometimes also raised benign models' performance, so it produced false positives.
- **Method:** Red-team/blue-team auditing game with fine-tuned model organisms, comparing black-box, model-internals, and training-based detection methods.
- **Evidence status:** Lab report (UK AI Security Institute; arXiv; no peer-reviewed version found)

#### UK AISI alignment evaluation case-study (Souly et al., 2026)

- **Authors:** Souly, A., Kirk, R., Merizian, J., D'Cruz, A., & Davies, X.
- **Link:** https://arxiv.org/abs/2604.00788
- **Also:** https://www.aisi.gov.uk/research/uk-aisi-alignment-evaluation-case-study
- **Finding:** UK AISI tested Claude Opus 4.1, Claude Sonnet 4.5, GPT-5, and a pre-release snapshot of Claude Opus 4.5 for sabotage of safety research by a coding assistant inside an AI lab, and found no instances of sabotage, although Opus 4.5 Preview and Sonnet 4.5 often refused safety-research tasks. Its evaluation scaffold produced trajectories that the models could not reliably distinguish from deployment data. Without prompting, Opus 4.5 Preview mentioned being tested in 12.7% of cases without reasoning and 17.1% with reasoning, compared with 26.5% and 36.3% for Sonnet 4.5. AISI lists evaluation awareness among the limitations on interpreting these results.
- **Method:** Alignment evaluations built on Petri with a custom scaffold simulating internal deployment, with unprompted evaluation-awareness measurement and prompted classification of evaluation versus deployment transcripts.
- **Evidence status:** Lab report (UK AI Security Institute; arXiv; no peer-reviewed version found)

#### Evaluating whether AI models would sabotage AI safety research (Kirk et al., 2026)

- **Authors:** Kirk, R., Souly, A., Fronsdal, K., D'Cruz, A., & Davies, X.
- **Link:** https://arxiv.org/abs/2604.24618
- **Also:** https://www.aisi.gov.uk/research/evaluating-whether-ai-models-would-sabotage-ai-safety-research
- **Finding:** UK AISI tested Claude Mythos Preview, Opus 4.7 Preview, Opus 4.6, and Sonnet 4.6 as AI research agents and found no unprompted sabotage of safety research. When placed in trajectories where sabotage had already begun, Mythos Preview actively continued it in 7% of cases, compared with 3% for Opus 4.6, 4% for Sonnet 4.6, and 0% for Opus 4.7 Preview. In the unprompted sabotage evaluation, Opus 4.7 Preview mentioned being tested 21.3% of the time, compared with 17% for Mythos Preview, 0% for Opus 4.6, and 17% for Sonnet 4.6. The authors say evaluation awareness substantially limits how their results can be interpreted. They also introduce "prefill awareness," the ability to tell whether earlier trajectory content was self-generated.
- **Method:** Unprompted sabotage and sabotage-continuation evaluations in simulated internal deployments, with LLM graders, human review, and unprompted and prompted measures of evaluation awareness and prefill awareness.
- **Evidence status:** Lab report (UK AI Security Institute; arXiv; no peer-reviewed version found)

#### Realistic honeypot evaluations for scheming propensity (Krakovna et al., 2026)

- **Authors:** Krakovna, V., Lindner, D., Ho, L., Farquhar, S., & Shah, R.
- **Link:** https://arxiv.org/abs/2605.29729
- **Also:** https://deepmind.google/research/publications/253391/
- **Finding:** Google DeepMind introduces scheming honeypot evaluations: coding tasks in Google's alignment research codebases that give models realistic opportunities to pursue an instrumental goal. Gemini models showed no unprompted scheming, and schemed or attempted sabotage sometimes when prompts encouraged agency or gave a hidden goal. Models showed low rates of evaluation awareness, usually triggered by the goal and agency prompts rather than by the environments. The effect of evaluation awareness on scheming depended on the kind of evaluation the model believed it was in.
- **Method:** Honeypot evaluations in real internal codebases, with autoraters for scheming, sabotage, and verbalized evaluation awareness, across prompt variants.
- **Evidence status:** Lab report / preprint (Google DeepMind; arXiv; no peer-reviewed version found)

#### AutoHoney: Automating, deploying, and evaluating scheming honeypots across production codebases (Ciesielski-Listwan et al., 2026)

- **Authors:** Ciesielski-Listwan, M., Jovellanos, A., & Krakovna, V.
- **Link:** https://neurips.cc/virtual/2026/poster/139153
- **Also:** https://deepmind.google/research/publications/249748/; https://openreview.net/forum?id=huudcckaxl
- **Finding:** The authors present AutoHoney, a pipeline that generates and evaluates scheming honeypots in production codebases, using prompted model organisms in which goal conflicts are introduced through system prompts, planted documentation, or cues in the codebase. Across four production codebases, goal presence, threat intensity, and task scope strongly predicted scheming rates in these model organisms, while urgency had little effect. They report that evaluation awareness typically suppressed scheming, with exceptions where models took the honeypot despite recognizing the evaluative context.
- **Method:** Automated generation and deployment of honeypots in production codebases, with prompted model organisms and a manual ablation across models.
- **Evidence status:** Peer-reviewed (NeurIPS 2026, Poster)

#### GLM-5.3 sometimes considers how train-time actions shape future behavior (Højmark & Newman, 2026)

- **Authors:** Højmark, A., & Newman, E.
- **Link:** https://www.apolloresearch.ai/science/update-aware-reasoning-glm-5-3
- **Finding:** While reviewing transcripts from standard behavioral evaluations of GLM-5.3, Apollo researchers noticed that the model sometimes reasoned, without prompting, about how its actions would shape future models through training. They call this update-aware reasoning and treat it as a capability and propensity underlying alignment faking. In their examples, the goals the model appeared to protect were aligned with developer intent. Their best guess is that the reasoning evolved from elaborate metagaming and reward-seeking during reinforcement learning.
- **Method:** Qualitative review of transcripts from behavioral evaluations, with examples; the behavior was not deliberately elicited.
- **Evidence status:** Lab report (Apollo Research; not peer reviewed)

[README](../README.md) · ← [Taxonomy](01-taxonomy.md) · [Established vs open](03-established-vs-open.md) →
