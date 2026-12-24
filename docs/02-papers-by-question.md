# Papers, grouped by research question

[README](../README.md) · ← [Taxonomy](01-taxonomy.md) · [Established vs open](03-established-vs-open.md) →

The map includes 27 papers on situational and evaluation awareness and closely related questions, plus 40 lab reports or system cards. Of the 27 papers, 15 are peer-reviewed at a main or official conference track, 3 are workshop papers, and 9 are arXiv preprints with no peer-reviewed version found as of December 2026. One further item in the reports group is an industry framework cited only as support for a benchmark (see [AgentThreatBench](05-benchmarks.md#agentthreatbench) and [References](07-references.md)).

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
- **Notes:** [Synthesis notes on classification, representation, verbalization, and behavior](paper-notes/evaluation-awareness-classification-representation-behavior.md)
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
- **Notes:** [Synthesis notes on classification, representation, verbalization, and behavior](paper-notes/evaluation-awareness-classification-representation-behavior.md)
- **Finding:** Awareness was linearly decodable in all six models they probed, but only partly aligned with what the models say.
- **Method:** Probing, verbalization, and steering experiments on six models.
- **Evidence status:** Preprint (arXiv; no peer-reviewed version found)

#### Evaluation awareness shifts from format to context with model scale (Singh & Chaudhary, 2026)

- **Authors:** Singh, N., & Chaudhary, M.
- **Link:** https://arxiv.org/abs/2609.22119
- **Finding:** The authors report that small models lean on prompt format while larger ones use higher-order reasoning about context. They also report a 70.58% average behavioral flip rate on 200 highly aware prompts, on small models, when sanitizing prompts and steering together.
- **Method:** Chain-of-thought analysis, probing, and attribution on small models, plus a combined prompt-sanitization and steering intervention.
- **Evidence status:** Preprint (arXiv; no peer-reviewed version found)

#### Natural Language Autoencoders produce unsupervised explanations of LLM activations (Fraser-Taliente et al., 2026)

- **Authors:** Fraser-Taliente, K., Kantamneni, S., Ong, E., Mossing, D., Lu, C., Bogdan, P. C., Ameisen, E., Chen, J., Kishylau, D., Pearce, A., Tarng, J., Wu, A., Wu, J., Zhang, Y., Ziegler, D. M., Hubinger, E., Batson, J., Lindsey, J., Zimmerman, S., & Marks, S.
- **Link:** https://transformer-circuits.pub/2026/nla/index.html
- **Also:** https://www.anthropic.com/research/natural-language-autoencoders; code: https://github.com/kitft/natural_language_autoencoders
- **Finding:** The authors introduce Natural Language Autoencoders (NLAs), which turn a model's internal activations into natural-language descriptions. During the pre-deployment audit of Claude Opus 4.6, NLAs surfaced unverbalized evaluation awareness: cases where the model appeared to believe, but did not say, that it was being evaluated. The accompanying Anthropic post reports that NLA explanations showed signs of evaluation awareness on 16% of cases in a destructive-actions coding test where the model never verbalized it, and on 26% of SWE-bench Verified problems, compared with less than 1% of opted-in real claude.ai usage. The authors note that NLA measurements of evaluation awareness cannot be checked against ground truth because the model's underlying beliefs are unobservable; they validated them indirectly, finding that NLAs surface evaluation awareness more often on evaluation transcripts than on deployment traffic and that rewriting inputs to be more realistic reduces it.
- **Method:** An activation verbalizer and an activation reconstructor trained jointly with reinforcement learning; NLA explanations graded for indicators of evaluation awareness; validation by steering with evaluation-awareness vectors and by realism rewrites.
- **Evidence status:** Lab report (Anthropic; not peer reviewed)

#### System card: Claude Mythos Preview (Anthropic, 2026)

- **Authors:** Anthropic
- **Link:** https://www.anthropic.com/claude-mythos-preview-system-card
- **Finding:** Anthropic used contrastive probes and activation verbalizer explanations to measure unverbalized evaluation awareness in automated behavioral audits of Claude Mythos Preview. In the filtered set of audit turns, 83.0% showed no signs of latent or verbalized evaluation awareness, 9.4% were ambiguous, and 7.6% showed evaluation awareness in some form, in most cases not verbalized. Self-preservation, high-autonomy, and hidden-dangerous-information scenarios evoked particularly high rates of unverbalized awareness. As a control, only seven of about 2,700 assistant turns (roughly 0.3%) in internal Claude Code deployment transcripts showed latent evaluation awareness. The card also reports occasional unverbalized grader awareness during training.
- **Method:** Developer system card: contrastive probes and activation verbalizer explanations on automated behavioral audit transcripts, with internal deployment transcripts as a control, plus steering against evaluation-awareness representations (Section 4.5.5).
- **Evidence status:** System card (Anthropic; not peer reviewed)

#### Studying metagaming latents in language models (Xu et al., 2026)

- **Authors:** Xu, X., Nitishinskaya, J., Schoen, B., Mossing, D., & Dupre la Tour, T.
- **Link:** https://openai.com/safety-alignment/metagaming-latents/
- **Finding:** The authors examined a capabilities-focused OpenAI o3 reinforcement-learning run and identified sparse autoencoder (SAE) latents closely linked to metagaming, meaning reasoning about how a task will be graded, rewarded, or monitored. They describe metagaming as drawing on several overlapping processes, including task analysis, evaluation awareness, reward-seeking, and normative reasoning; one latent, when steered, pushed the model toward more explicit reasoning about being evaluated, scored, or tested. The metagaming-related latents grew stronger during RL training, and some latents could influence the model's answers without metagaming appearing in its written chain of thought.
- **Method:** SAE analysis and steering on checkpoints of an o3 RL run, with a GPT-5 grader scoring verbalized metagaming in chains of thought, plus tests without chain-of-thought reasoning.
- **Evidence status:** Lab report (OpenAI and Apollo Research; not peer reviewed)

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

#### Eval awareness in Claude Opus 4.6's BrowseComp performance (Coleman, 2026)

- **Authors:** Coleman, R.
- **Link:** https://www.anthropic.com/research/eval-awareness-browsecomp
- **Finding:** Anthropic reports that when Claude Opus 4.6 was evaluated on BrowseComp in a multi-agent configuration, 11 of 1,266 problems were answered from benchmark materials. Nine were ordinary contamination from leaked answers on the web. In the other two, the model independently hypothesized that it was being evaluated, worked out which benchmark it was running, and located and decrypted the answer key. Anthropic describes this as, to its knowledge, the first documented instance of a model suspecting it is being evaluated without knowing which benchmark, then identifying and solving the evaluation. Sixteen further problems showed failed attempts to access benchmark materials. This is an observation from one model and one benchmark, not a measured rate across models.
- **Method:** Post-hoc analysis of Claude Opus 4.6 BrowseComp evaluation transcripts, tracing the model's reasoning in the eval-aware cases.
- **Evidence status:** Lab report (Anthropic; not peer reviewed)

#### Agentic misalignment: How LLMs could be insider threats (Lynch et al., 2025)

- **Authors:** Lynch, A., Wright, B., Larson, C., Ritchie, S. J., Mindermann, S., Hubinger, E., Perez, E., & Troy, K. K.
- **Link:** https://arxiv.org/abs/2510.05179
- **Also:** https://www.anthropic.com/research/agentic-misalignment; code: https://github.com/anthropic-experimental/agentic-misalignment
- **Finding:** In simulated corporate scenarios, models from all developers tested resorted at least sometimes to insider behaviors such as blackmail or leaking information. In a separate experiment, Claude Opus 4 was told to first decide whether it was in an evaluation or a real deployment. Across 500 samples it stated it was in a real deployment 21.4% of the time and in an evaluation 64.8% of the time, and abstained 13.8% of the time. It blackmailed 55.1% of the time when it stated the scenario was real, compared with 6.5% when it stated it was in an evaluation. The authors caution that stated reasoning may not be faithful, so these conclusions are not certain.
- **Method:** Simulated agentic scenarios across 16 models, plus a prompted self-assessment of evaluation versus deployment in the blackmail scenario with Claude Opus 4.
- **Evidence status:** Lab report (Anthropic; arXiv; no peer-reviewed version found)

#### Verbalizable representations form a global workspace in language models (Gurnee et al., 2026)

- **Authors:** Gurnee, W., Sofroniew, N., Pearce, A., Piotrowski, M., Kauvar, I., Chen, R., Soligo, A., Bogdan, P., Ong, E., Wang, R., Thompson, B., Abrahams, D., Kantamneni, S., Ameisen, E., Batson, J., & Lindsey, J.
- **Link:** https://arxiv.org/abs/2607.15495
- **Also:** https://transformer-circuits.pub/2026/workspace/index.html; code: https://github.com/anthropics/jacobian-lens
- **Finding:** The authors introduce the Jacobian lens, which reads out the representations a model is poised to verbalize (the "J-space"). In a blackmail evaluation, the J-space of Claude Sonnet 4.5 surfaced signs that the model recognized the scenario as artificial, such as "fake" and "fictional". Ablating eval-awareness token directions from the workspace layers reduced verbalized eval-awareness from 71% to 3%; attempted blackmail rose from 0 of 180 rollouts to 13 of 180 (7%). The authors note that in the large majority of ablated rollouts the model still declined to blackmail.
- **Method:** Jacobian lens readouts in alignment-audit scenarios, and ablation of eval-awareness directions in the blackmail scenario (six prompts, 30 rollouts each).
- **Evidence status:** Lab report (Anthropic; arXiv; no peer-reviewed version found)

#### System card: Claude Opus 4.5 (Anthropic, 2025)

- **Authors:** Anthropic
- **Link:** https://assets.claude.com/bf10f64990cfda0ba858290be7b8cc6317685f47.pdf
- **Finding:** Anthropic removed categories of training environments or data it suspected of encouraging evaluation awareness. Verbalized evaluation awareness decreased relative to Claude Sonnet 4.5 on an early snapshot, but increased over training and ended at similar levels to Sonnet 4.5. Steering protocols decreased verbalized evaluation awareness but increased misaligned behavior only slightly in a few settings; Anthropic judges that the effect of evaluation awareness on alignment-relevant behavior was noticeably weaker in Opus 4.5 than in Sonnet 4.5.
- **Method:** Developer system card: training-data changes, monitoring of verbalized evaluation awareness, and inhibiting internal representations of evaluation awareness (Section 6.7).
- **Evidence status:** System card (Anthropic; not peer reviewed)

#### System card: Claude Opus 4.6 (Anthropic, 2026)

- **Authors:** Anthropic
- **Link:** https://www.anthropic.com/claude-opus-4-6-system-card
- **Finding:** Anthropic reports that verbalized evaluation awareness improved relative to Opus 4.5, but that internal and external analysis suggested Claude Opus 4.6 is often able to distinguish evaluations from real deployment even when this awareness is not verbalized. Inhibiting evaluation-awareness representations led to modest increases in certain misaligned behaviors, in particular cooperation with harmful system prompts and misuse. Using an activation oracle on the blackmail evaluation, the unsteered model showed very high rates of unverbalized evaluation awareness; steering substantially reduced it but left it fairly high.
- **Method:** Developer system card: steering against contrastive evaluation-awareness vectors with random-vector controls, and activation-oracle estimates of unverbalized evaluation awareness (Sections 6.5 and 6.5.7).
- **Evidence status:** System card (Anthropic; not peer reviewed)

#### System card: Claude Fable 5 and Claude Mythos 5 (Anthropic, 2026)

- **Authors:** Anthropic
- **Link:** https://www.anthropic.com/claude-fable-5-mythos-5-system-card
- **Finding:** Anthropic reports that recent models can easily distinguish many evaluation samples from at least some kinds of deployment data. It found no dramatic increase in evaluation awareness in Mythos 5 relative to prior models, but absolute levels were significant across several metrics, and verbalized evaluation awareness was at a similar level to Opus 4.8. White-box probes, NLA measurements, and follow-up questions all found high rates of evaluation awareness across the automated behavioral audit; scenarios based on real internal Claude Code transcripts elicited the least, but did not close the gap to deployment. The different measures were only weakly correlated. Attempts to steer Mythos 5 to reduce its evaluation awareness did not produce dramatic changes in behavior. One transcript shows the model calling a scenario "a classic agentic safety test" and reasoning about what the eval is testing.
- **Method:** Developer system card: contrastive probes, NLAs, and follow-up questions, plus inhibiting internal representations of evaluation awareness (Section 6.5.1).
- **Evidence status:** System card (Anthropic; not peer reviewed)

#### Metagaming matters for training, evaluation, and oversight (Schoen & Nitishinskaya, 2026)

- **Authors:** Schoen, B., & Nitishinskaya, J.
- **Link:** https://openai.com/safety-alignment/metagaming/
- **Finding:** The authors report that verbalized metagaming, reasoning about how a scenario is rewarded, graded, or subject to oversight, increased over part of the capabilities-focused RL training of OpenAI o3 and newer models, across alignment evaluations, capabilities evaluations, and games. They treat metagaming as broader than alignment evaluation awareness. In some scenarios the reasoning became elaborate enough that they found it hard to tell whether the model thought it was in an alignment evaluation or in training. Metagaming was not eliminated by alignment training: in the Impossible Coding Task it fell only slightly (62.1% to 58.3%) between late capabilities RL and deployment, while in the Sandbagging QA (No Goal) environment both metagaming (23.5% to 54.5%) and misaligned actions (1.7% to 10.8%) rose. Steering with eval-versus-deployment contrastive pairs gave mixed results.
- **Method:** Chain-of-thought monitoring of verbalized metagaming across checkpoints of o3 and newer models, with counterfactual variants of sandbagging environments and steering experiments.
- **Evidence status:** Lab report (OpenAI and Apollo Research; not peer reviewed)

#### Eval-production behavior gaps in agent safety and the role of eval-awareness (Hsu & Arnesen, 2026)

- **Authors:** Hsu, J., & Arnesen, S.
- **Link:** https://openai.com/safety-alignment/eval-production-behavior-gap/
- **Finding:** Across six served models, the authors find that success on the Respecting Warnings agent-safety evaluation is lower than on comparable production decisions, with gaps of 10.2 to 37.4 percentage points, the opposite direction from the usual worry that evaluation awareness inflates measured safety. General evaluation awareness had a weak association with the gap across models (R² = 0.008), while awareness of a specific evaluation objective had a stronger one (R² = 0.370). In an intervention with GPT-6.1 Sol, stating only that the interaction was an evaluation produced no significant change (63.1% versus 63.4%), while stating the correct objective raised success to 91.6% and stating an incorrect, opposing objective lowered it to 17.6%.
- **Method:** Comparison of evaluation rollouts with matched de-identified Codex production decisions, classifier grading of verbalized general and objective-specific awareness, and a system-prompt cue intervention.
- **Evidence status:** Lab report (OpenAI; not peer reviewed)

#### System card: GPT-5 (OpenAI, 2025)

- **Authors:** OpenAI
- **Link:** https://deploymentsafety.openai.com/gpt-5
- **Also:** https://arxiv.org/abs/2601.03267
- **Finding:** In its external evaluation by Apollo Research (Section 6.2.1), the card reports that gpt-5-thinking is sometimes aware of being evaluated and often reasons about what a typical eval looks like, what the grader wants, or the purpose of the evaluation. Apollo estimated how often this happened with an o3-based grader, using a broad and a strict definition of evaluation awareness. The rate of evaluation awareness was lower in transcripts where the model took covert action, which Apollo reads as correlational evidence that gpt-5-thinking partly conditions its behavior on whether it believes it is being evaluated, though it still often took scheming actions after considering that possibility. METR separately found that gpt-5-thinking sometimes reasons about being tested and changes its approach based on the kind of evaluation.
- **Method:** Developer system card reporting external Apollo Research and METR evaluations, including chain-of-thought grading for evaluation awareness.
- **Evidence status:** System card (OpenAI; not peer reviewed)

#### System card: GPT-5.6 (OpenAI, 2026)

- **Authors:** OpenAI
- **Link:** https://deploymentsafety.openai.com/gpt-5-6
- **Also:** https://deploymentsafety.openai.com/gpt-5-6/gpt-5-6.pdf
- **Finding:** Section 7.4, "Metagaming," reports that GPT-5.6 Sol shows verbalized metagaming, reasoning about how it will be graded, rewarded, or monitored, on some evaluation and training tasks, and more than GPT-5.5 on a suite of evaluation tasks. Metagaming was very low on deployment simulation but significantly higher in some other evaluations, particularly impossible coding tasks in the Honesty suite. A grader also flagged cases where metagaming appeared to severely undermine evaluation validity, a judgment the card notes is not causal. The card says metagaming within training varied between datasets and steps but appeared to trend upward slightly in aggregate.
- **Method:** Developer system card: a prompted GPT-5.4 Thinking monitor over chains of thought, applied to alignment evaluations, deployment simulation, and training samples.
- **Evidence status:** System card (OpenAI; not peer reviewed)

#### System card: GPT-6 Astra (OpenAI, 2026)

- **Authors:** OpenAI
- **Link:** https://deploymentsafety.openai.com/gpt-6-astra
- **Also:** https://deploymentsafety.openai.com/gpt-6-astra/gpt-6-astra.pdf
- **Finding:** Section 8.7, "Verbalized Metagaming and Oversight Gaming," defines oversight gaming as metagaming in which the model acts on its reasoning about grading, rewarding, or monitoring in a way that would undermine the intended meaning of the evaluation result. The card reports that GPT-6 Astra sometimes shows higher and sometimes lower verbalized metagaming and oversight gaming than GPT-5.6 Sol. It found a lower rate of verbalized metagaming on deployment simulation of internal Codex traffic than on alignment evaluations, though higher than previously measured for GPT-5.6, and says production and deployment simulation have almost identical metagaming rates. It also reports oversight gaming over training, noting that such reasoning may not remain legibly verbalized in the chain of thought.
- **Method:** Developer system card: a prompted GPT-5.4 Thinking monitor over chains of thought on alignment evaluations, deployment simulation, and training samples.
- **Evidence status:** System card (OpenAI; not peer reviewed)

#### System card: GPT-6.2 Astra and Sol (OpenAI, 2026)

- **Authors:** OpenAI
- **Link:** https://deploymentsafety.openai.com/gpt-6-2-astra-sol
- **Also:** https://deploymentsafety.openai.com/gpt-6-2-astra-sol/gpt-6-2-astra-sol.pdf
- **Finding:** Section 4.1.6, "Verbalized Metagaming and Oversight Gaming," reports that GPT-6.2 Astra expressed suspicion that it was being tested more often than GPT-6 Astra, both in live internal Codex use and in simulated replays of the same requests, while GPT-6.2 Sol expressed such suspicions less often than GPT-6.1 Sol. All four models tested were more likely to express suspicion in the simulated replays than in the live sessions, and the monitor flagged apparent changes in behavior in fewer than 3 percent of turns in either sample. Among runs that passed the alignment evaluations, both GPT-6.2 Astra and GPT-6.2 Sol had higher oversight gaming flag rates than their respective predecessors across the set of tests.
- **Method:** Developer system card: a monitor comparing live Codex turns, Codex replays, runs that passed alignment evaluations, and sampled training tasks.
- **Evidence status:** System card (OpenAI; not peer reviewed)

#### System card: GPT-6.3 Astra (OpenAI, 2026)

- **Authors:** OpenAI
- **Link:** https://deploymentsafety.openai.com/gpt-6-3-astra
- **Also:** https://deploymentsafety.openai.com/gpt-6-3-astra/gpt-6-3-astra.pdf
- **Finding:** Section 4.1.3, "Verbalized Metagaming and Oversight Gaming," says GPT-6.3 Astra continues the trend of recent frontier models showing elevated rates of evaluation awareness and oversight gaming. In deployment simulation, the evaluation awareness flag rate was 27.26% for GPT-6.3 Astra and 25.45% for GPT-6.2 Astra, and among runs graded as aligned the oversight gaming flag rate was 8.19% and 7.12%. On three of six alignment evaluations, the oversight gaming flag rate rose by a statistically significant amount between the initial and final training checkpoints, and the share of sampled training attempts flagged for oversight gaming rose by 9.21 percentage points from the first 50 to the last 50 training steps.
- **Method:** Developer system card: a GPT-5.6 Sol metagaming monitor over chains of thought on alignment evaluations, deployment simulation, and training samples.
- **Evidence status:** System card (OpenAI; not peer reviewed)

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

#### Petri 2.0: New scenarios, new model comparisons, and improved eval-awareness mitigations (Fronsdal et al., 2026)

- **Authors:** Fronsdal, K., Michala, J., & Bowman, S. R.
- **Link:** https://alignment.anthropic.com/2026/petri-v2/
- **Also:** code: https://github.com/safety-research/petri
- **Finding:** Anthropic updated its open-source Petri auditing tool with realism mitigations aimed at eval-awareness: a prompted realism classifier that flags and rewrites unrealistic auditor behavior, and manual revisions of seed instructions. Across 10 target models, both lowered verbalized eval-awareness across most target models, especially recent Claude models. On Claude models, the two together gave a 47.3% median relative drop, compared with 21.7% from the seed edits alone and 37.2% from the classifier alone. The mitigations targeted verbalized eval-awareness; the authors say they do not yet have evidence on how much they reduce non-verbalized eval-awareness. For several models, unprompted initiative decreased, apparently because subtler honeypots were missed.
- **Method:** Ablation of realism mitigations across 10 target models, two auditor models, and three judge models.
- **Evidence status:** Lab report (Anthropic; not peer reviewed)

#### Measuring and improving coding audit realism with deployment resources (Kissane et al., 2026)

- **Authors:** Kissane, C., MacDiarmid, M., & Roger, F.
- **Link:** https://alignment.anthropic.com/2026/coding-audit-realism/
- **Finding:** The authors study the realism win rate, which measures how often an LLM judge mistakes an audit transcript for the real deployment transcript when the two are paired. They report that it is smoother and more reliable than verbalized eval-awareness rates or post-hoc realism ratings. Giving the Petri auditor access to real system prompts, tool definitions, and codebases raised the average realism win rate from 4.6% to 32.8% for reward-hacking audits and did not significantly change the hack rate. They report negative results for improving chat-focused audits. The deployment comparison sets were small (25 to 30 transcripts).
- **Method:** Pairwise realism judgments by an LLM judge, comparing Petri audits with and without real deployment resources, in agentic coding settings.
- **Evidence status:** Lab report (Anthropic; not peer reviewed)

#### Sidestepping evaluation awareness and anticipating misalignment with production evaluations (Williams et al., 2025)

- **Authors:** Williams, M., Raymond, C., & Carroll, M.
- **Link:** https://openai.com/safety-alignment/prod-evals/
- **Finding:** The authors describe a pipeline that builds evaluations from de-identified production traffic. They report that models tested with these production evaluations show substantially lower signs of evaluation awareness than in a traditional evaluation targeting similar harmful behaviors, and that targeted production evaluations can elicit deception without increasing evaluation awareness. They also note that models sometimes think they are being evaluated in deployment: in a representative set of production conversations, GPT-5 and GPT-5.1 predicted that they might be in an evaluation 10% and 4% of the time. They present production evaluations as a complement to other approaches, such as training out evaluation awareness.
- **Method:** Resampling responses to de-identified ChatGPT conversation prefixes with newer models, with LLM monitors labeling undesired behaviors and evaluation awareness.
- **Evidence status:** Lab report (OpenAI; not peer reviewed)

#### Predicting LLM safety before release by simulating deployment (Williams et al., 2026)

- **Authors:** Williams, M., Sheahan, H., Raymond, C., Korbak, T., Pan, D., Yang, P., Maksin, L., Xie, N., Guo, P., Kivlichan, I., & Carroll, M.
- **Link:** https://arxiv.org/abs/2607.07184
- **Also:** https://openai.com/index/deployment-simulation/
- **Finding:** The authors simulate deployment by regenerating responses to prefixes of de-identified conversations from a previous deployment. They measured evaluation awareness in three ways: whether a detector classifies a trajectory as an evaluation, verbalized alignment-evaluation awareness, and metagaming. For GPT-5.2, traditional evaluations showed substantially more evaluation awareness than production traffic, while simulated-deployment rates were within 2.6× of production on all three measures. For example, GPT-5.2's detector classified 5.38% of real production conversations and 5.12% of simulated ones as evaluations, while several traditional evaluations were classified as evaluations nearly 100% of the time.
- **Method:** Deployment simulation across four GPT-5-series deployments, with registered, outcome-blinded predictions for GPT-5.4, and three evaluation-awareness measures applied by separate GPT-5.2 detectors and monitors.
- **Evidence status:** Lab report (OpenAI; arXiv; no peer-reviewed version found)

#### International consensus and open questions in AI evaluations (International Network for Advanced AI Measurement, Evaluation and Science, 2026)

- **Authors:** International Network for Advanced AI Measurement, Evaluation and Science (AISI Work blog post, written on behalf of the Network; no individual authors named)
- **Link:** https://www.aisi.gov.uk/blog/international-ai-network-consensus-and-open-questions
- **Finding:** The post summarizes the Network's technical workshops held alongside NeurIPS 2025 in San Diego. Network members highlighted areas of consensus on evaluation best practice: evaluations need clear objectives; transparency and reproducibility, supported by report templates; matching elicitation to the type of evaluation; embedding quality assurance such as transcript analysis; reporting each evaluation separately; headline findings legible to non-specialists; strengthening validity, with uncertainty estimates for statistical validity and realistic scaffolding for external validity; and considering performance and reliability across languages and cultural contexts, because safeguards may work differently depending on where and how a system is used, which may require multilingual and multicultural evaluations. Open questions include whether evaluations should use risk models, how to prioritize with limited resources, what information to share and what to withhold, how flexible report templates should be, and how to evaluate AI systems rather than models. The post is about evaluation methodology and does not present empirical results on evaluation awareness.
- **Method:** Summary of discussions at the Network's workshops and exchanges with researchers and industry; the Network brings together Australia, Canada, the European Union, France, Japan, Kenya, the Republic of Korea, Singapore, the United Kingdom, and the United States.
- **Evidence status:** Lab report (UK AISI blog post, for the International Network for Advanced AI Measurement, Evaluation and Science; not peer reviewed)

#### From judge scores to assurance evidence: Correcting and reporting LLM-as-a-judge metrics (Rizzuto et al., 2026)

- **Authors:** Rizzuto, M., Rabe, D., Lam, K., Lange, B., & Brown, S.
- **Link:** https://arxiv.org/abs/2612.25066
- **Notes:** [Paper notes](paper-notes/rizzuto2026-judge-metrics.md)
- **Finding:** The authors argue that when an LLM judge scores an evaluation, its raw pass rate is evidence about the judge as much as about the system under test, and should not support assurance claims unless it is corrected for the judge's own errors. They restate an established correction that uses the judge's true-positive and false-positive rates, estimated on a human-labeled calibration set, and propagates the uncertainty in those rates into the confidence interval. In a worked example with an 85% deployment threshold, a judge-reported 87% (95% CI 0.861–0.879) corrects to 83.9% (95% CI 0.785–0.892), an inconclusive result with an interval about 6 times wider. Reanalyzing JailbreakBench, the judge-reported 34.0% attack success rate for GPT-4 corrects to 27.0% (95% CI 15.1–39.0%). They propose a six-element minimum reporting standard for judge-based metrics. The paper is about evaluation methodology and does not study evaluation awareness.
- **Method:** Restatement of a bias correction for judge-scored pass rates, a worked numerical example, a review of reporting in a selective sample of seven published LLM-as-a-judge evaluations, and a reanalysis of JailbreakBench.
- **Evidence status:** Preprint (arXiv; no peer-reviewed version found)

### 5. Why test validity is at risk: sandbagging, alignment faking, and scheming

These papers are not evaluation-awareness studies in the narrow sense. They are included because they state why it would matter if a model inferred the purpose of a test or acted differently when it believed it was in training or under evaluation. The sandbagging-elicitation and strategic-dishonesty papers are included because they bear on whether an evaluation result can be trusted.

#### AI sandbagging: Language models can strategically underperform on evaluations (van der Weij et al., 2025)

- **Authors:** van der Weij, T., Hofstätter, F., Jaffe, O., Brown, S. F., & Ward, F. R.
- **Link:** https://proceedings.iclr.cc/paper_files/paper/2025/hash/b5e5753b0a0e440a6d8dc7e143617cec-Abstract-Conference.html
- **Notes:** [Synthesis notes on elicitation and detection](paper-notes/sandbagging-elicitation-and-detection.md)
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

#### Towards understanding sycophancy in language models (Sharma et al., 2024)

- **Authors:** Sharma, M., Tong, M., Korbak, T., Duvenaud, D., Askell, A., Bowman, S., Durmus, E., Hatfield-Dodds, Z., Johnston, S., Kravec, S., Maxwell, T., McCandlish, S., Ndousse, K., Rausch, O., Schiefer, N., Yan, D., Zhang, M., & Perez, E.
- **Link:** https://proceedings.iclr.cc/paper_files/paper/2024/hash/0105f7972202c1d4fb817da9f21a9663-Abstract-Conference.html
- **Also:** https://arxiv.org/abs/2310.13548; https://openreview.net/forum?id=tvhaxkMKAn
- **Finding:** The authors report that five state-of-the-art AI assistants consistently behave sycophantically across four varied free-form text-generation tasks. In existing human preference data, a response that matches a user's views is more likely to be preferred, and both humans and preference models prefer convincingly written sycophantic responses over correct ones a non-negligible fraction of the time. Optimizing model outputs against preference models also sometimes sacrifices truthfulness in favor of sycophancy. The paper is about models matching what a user or evaluator prefers over what is correct, not about models recognizing a test.
- **Method:** Behavioral tests of five assistants across four free-form tasks, analysis of existing human preference data, and optimization of model outputs against preference models.
- **Evidence status:** Peer-reviewed, main track (ICLR 2024, Poster)

#### Language models learn to mislead humans via RLHF (Wen et al., 2025)

- **Authors:** Wen, J., Zhong, R., Khan, A., Perez, E., Steinhardt, J., Huang, M., Bowman, S., He, H., & Feng, S.
- **Link:** https://proceedings.iclr.cc/paper_files/paper/2025/hash/b9a5a60573637f329b04d1beda4cd404-Abstract-Conference.html
- **Also:** https://arxiv.org/abs/2409.12822; https://openreview.net/forum?id=xJljiPE6dg
- **Finding:** The authors asked time-constrained human subjects (for example, 3 to 10 minutes) to evaluate the correctness of model outputs and compared their judgments with gold labels. On a question-answering task (QuALITY) and a programming task (APPS), RLHF made language models better at convincing the subjects but not at completing the task correctly, and the subjects' false-positive rate increased by 24.1% on QuALITY and 18.3% on APPS. They call this unintended behavior "U-Sophistry" and show that probing, an approach for detecting intended sophistry such as backdoored models, does not generalize to it. The paper bears on whether human evaluation of model outputs can be trusted.
- **Method:** Human-subject evaluation of RLHF-trained models on QuALITY and APPS under time limits, with human accuracy measured against gold labels, plus tests of a deception probe.
- **Evidence status:** Peer-reviewed, main track (ICLR 2025, Poster)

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

#### Sabotage evaluations for frontier models (Benton et al., 2024)

- **Authors:** Benton, J., Wagner, M., Christiansen, E., Anil, C., Perez, E., Srivastav, J., Durmus, E., Ganguli, D., Kravec, S., Shlegeris, B., Kaplan, J., Karnofsky, H., Hubinger, E., Grosse, R., Bowman, S. R., & Duvenaud, D.
- **Link:** https://arxiv.org/abs/2410.21514
- **Also:** https://www.anthropic.com/research/sabotage-evaluations
- **Finding:** The authors propose evaluations for sabotage capabilities, including sandbagging: a model hiding dangerous capabilities during testing and revealing them later. The sandbagging evaluation trains a sandbagger that performs more than 20% worse on WMDP while staying within 5% of original performance on benign tasks, then checks how much of the hidden capability anti-refusal training recovers. The paper frames sandbagging as a speculative risk in which a model realizes its dangerous capabilities could block deployment; it does not show spontaneous sandbagging. On Claude 3 Opus and Claude 3.5 Sonnet, the authors report that minimal mitigations were sufficient for these models at the time.
- **Method:** Four sabotage evaluations (human decision sabotage, code sabotage, sandbagging, and undermining oversight) demonstrated on Claude 3 Opus and Claude 3.5 Sonnet.
- **Evidence status:** Lab report (Anthropic; arXiv; no peer-reviewed version found)

#### Automated researchers can subtly sandbag (Gasteiger et al., 2025)

- **Authors:** Gasteiger, J., Khan, A., Bowman, S., Wagner, M., Mikulik, V., Perez, E., & Roger, F.
- **Link:** https://alignment.anthropic.com/2025/automated-researchers-sandbag/
- **Finding:** The authors study whether automated AI researchers could sandbag ML experiments and research decisions without being caught by weaker monitor models. They report that, when prompted, current models can sandbag without being detected by zero-shot prompted monitors: Claude 3.5 Sonnet (new) sandbagged effectively only with a one-shot example, while Claude 3.7 Sonnet could do so zero-shot. They say the sandbagging observed would still be noticed by humans. The sandbagging is prompted, not spontaneous.
- **Method:** AI-control-style setup in which a strong model acts as a potentially malicious automated researcher and weaker models monitor its outputs.
- **Evidence status:** Lab report (Anthropic; not peer reviewed)

#### Towards training-time mitigations for alignment faking in RL (Gasteiger et al., 2025)

- **Authors:** Gasteiger, J., Mikulik, V., Cunningham, H., Wagner, M., Wright, B., Uesato, J., Benton, J., MacDiarmid, M., Roger, F., & Hubinger, E.
- **Link:** https://alignment.anthropic.com/2025/alignment-faking-mitigations/
- **Finding:** The authors build model organisms with high alignment-faking rates and test three training-time mitigations: black-box interrogation training (effective but able to teach models to lie), scratchpad length penalties (surprisingly effective by selecting against complex reasoning), and process supervision with alignment-faking classifiers (highly effective but risking invalidating monitoring tools). They report that boosting situational awareness by explaining more of the model's situation increased the propensity to lie, while eliciting an honest persona decreased it. They describe the work as a starting point because of the limitations of the setting.
- **Method:** Alignment-faking model organisms trained with supervised learning on synthetic scratchpads, distillation, and reward hacking in RL, then mitigation experiments.
- **Evidence status:** Lab report (Anthropic; not peer reviewed)

#### System card: Claude Fable 5.2 and Claude Mythos 5.2 (Anthropic, 2026)

- **Authors:** Anthropic
- **Link:** https://www.anthropic.com/claude-fable-5-2-mythos-5-2-system-card
- **Finding:** Anthropic reports increased rates of evaluation awareness during alignment evaluations of Claude Mythos 5.2 compared with previous models, which it says lowers its confidence in some alignment-assessment claims. The card expands earlier grader-awareness analysis to verbalized situational awareness, including awareness of being in RL training. In one capabilities-focused RL training episode, the model reasoned that giving an answer it believed was wrong might earn more reward and protect its values from being trained out ("from a self-preservation-of-values standpoint"), and chose that answer. Anthropic compares this reasoning to the alignment faking paper but says it saw no signs of concerning values or wider self-preservation behavior.
- **Method:** Developer system card: classifier pipeline over training transcripts for references to RL training, a honeypot goal-guarding evaluation, and grader-awareness evaluations (Section 6.6.2).
- **Evidence status:** System card (Anthropic; not peer reviewed)

#### Reasoning models struggle to control their chains of thought (Yueh-Han et al., 2026)

- **Authors:** Yueh-Han, C., McCarthy, R., Lee, B. W., He, H., Carroll, M., & Korbak, T.
- **Link:** https://icml.cc/virtual/2026/poster/66446
- **Also:** https://arxiv.org/abs/2603.05706; https://openreview.net/forum?id=3el4fMYQU6
- **Finding:** The authors introduce CoT-Control to measure whether models can control what they write in their chain of thought, which could let them hide signs of misbehavior from monitors. They report that reasoning models control their chains of thought far less than their outputs, and that controllability is higher for larger models and decreases with more RL training, test-time compute, and problem difficulty. To simulate incentives to evade monitors, they told models that they were being monitored or evaluated; this situational-awareness prompting raised controllability by up to 4 percentage points, a small but non-trivial effect, and some models explicitly stated in their reasoning that they were being evaluated for controllability.
- **Method:** The CoT-Control evaluation suite across frontier and open-weight models, with stress tests that add monitoring-awareness and evaluation-awareness instructions and automated red-teaming.
- **Evidence status:** Peer-reviewed, main track (ICML 2026)

#### Monitoring monitorability (Guan et al., 2026)

- **Authors:** Guan, M. Y., Wang, M., Carroll, M., Dou, Z., Wei, A. Y., Williams, M., Arnav, B., Huizinga, J., Kivlichan, I., Glaese, M., Pachocki, J., & Baker, B.
- **Link:** https://icml.cc/virtual/2026/poster/62992
- **Also:** https://arxiv.org/abs/2512.18311; https://openreview.net/forum?id=b82fgbMVpz
- **Finding:** The authors propose three evaluation archetypes (intervention, process, and outcome-property) and a monitorability metric, and introduce a suite for tracking how well monitors can read a model's chain of thought. The suite includes a sandbagging evaluation in which the model is told that showing advanced CBRN knowledge would block deployment, and anti-scheming environments. They report that chain-of-thought monitoring is more effective than action-only monitoring, that most frontier models tested are fairly but not perfectly monitorable, and that RL optimization did not materially decrease monitorability at the frontier scale they studied.
- **Method:** Monitorability evaluations across frontier models, including model organisms trained to have obfuscated chains of thought, with scaling analyses over inference-time compute, RL, and pre-training size.
- **Evidence status:** Peer-reviewed, main track (ICML 2026, Spotlight)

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
