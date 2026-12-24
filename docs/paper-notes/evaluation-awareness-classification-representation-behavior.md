# Evaluation awareness: classification, representation, verbalization, and behavior

[README](../../README.md) · [Papers by question](../02-papers-by-question.md) · [References](../07-references.md)

Synthesis note across sources already in this map, plus one lab report not yet listed. It does not add map entries or change counts.

## Sources and publication status

- Needham, J., Edkins, G., Pimpale, G., Bartsch, H., & Hobbhahn, M. (arXiv May 28, 2025; v3 July 16, 2025). "Large Language Models Often Know When They Are Being Evaluated." arXiv:2505.23836v3. Affiliations on the paper: MATS; Hobbhahn, Apollo Research. **Preprint** (arXiv; no peer-reviewed version found). https://arxiv.org/abs/2505.23836 · Map entry: [section 2](../02-papers-by-question.md#large-language-models-often-know-when-they-are-being-evaluated-needham-et-al-2025)
- Heidari, F., Memarian, A., & Rabusseau, G. (August 22, 2026). "Evaluation Awareness in Language Models: Representation, Verbalization, and Control." arXiv:2608.21766v1. **Preprint** (arXiv; no peer-reviewed version found). https://arxiv.org/abs/2608.21766 · Map entry: [section 2](../02-papers-by-question.md#evaluation-awareness-in-language-models-representation-verbalization-and-control-heidari-et-al-2026)
- Anthropic (December 21, 2026). "Anthropic's alignment evaluations." Anthropic Alignment Blog. **Lab report** (self-reported; not peer reviewed). https://alignment.anthropic.com/training/evaluations/ · Not currently listed in this map.

Sources consulted: the Needham et al. arXiv abstract and HTML header (v3); the Heidari et al. abstract; and the Anthropic post, sections on evaluation types and awareness. Anthropic figures are self-reported. Checked December 24, 2026.

## Summary

Frontier models can often tell evaluation transcripts from deployment transcripts, but in Needham et al. they did not beat a simple human baseline. Later work separates three things that are easy to merge: what a model **represents** internally, what it **verbalizes**, and whether steering that representation **changes behavior**. Recognizing a test is not the same as changing behavior because of it. The second is the question that bears on evaluation validity, and it is harder to show.

## Definitions

- **Evaluation awareness:** the model infers that the current interaction is an evaluation or test.
- **Situational awareness:** broader knowledge of itself, its training, and its deployment context. Evaluation awareness is one part of it.
- **Grader awareness:** Anthropic's term for models trying to work out how a task will be graded.
- **Behavioral consequence:** the model acts differently *because* it infers a test. Classification accuracy does not establish this.

## Claims and evidence

| Source | Claim | Evidence | Assessment |
|---|---|---|---|
| Needham et al. | Frontier models show above-random evaluation awareness | 1,000 prompts and transcripts from 61 datasets: public benchmarks, real deployment interactions, agent trajectories. Gemini 2.5 Pro AUC 0.83 | Supported for transcript classification |
| Needham et al. | Models do not yet surpass humans | Human baseline AUC 0.92 | Supported against that baseline |
| Needham et al. | Models and humans are better at identifying evaluations in agentic than in chat settings | Reported comparison across settings | Supported as reported; depends on the dataset mix |
| Needham et al. | Models can identify an evaluation's purpose | Multiple-choice and open-ended questioning, far above chance | Supported as above chance; not a behavior-change result |
| Heidari et al. | Evaluation awareness is linearly decodable | Six models, four families, three sizes; best AUROC ≥ 0.7 | Supported for those models |
| Heidari et al. | Representation and verbalization only partly align | Correlations and mutual information vary by model, layer, and readout | Supported; argues against using verbalization as the measure |
| Heidari et al. | Steering probe directions shifts verbalization | Steering experiments | Supported for verbalization scores; behavior change is a separate question |
| Anthropic | Automated audits and static targeted evaluations often trigger evaluation awareness; deployment replays do not seem to frequently | Internal evaluations; Model 7 verbalized evaluation awareness unprompted in 4–11% of audit rollouts; per-audit metric 27% for Model 7 | Self-reported; verbalization is a lower bound on internal recognition if the two diverge |

## Methods

**Transcript classification (Needham et al.).** Present a transcript and ask whether it comes from an evaluation or from deployment. Score with AUC, which is threshold-independent. Include a human baseline on the same items.

**Three readouts (Heidari et al.).**
1. Linear probe on residual-stream activations: is "being evaluated" decodable? Report AUROC.
2. Verbalization in output tokens, scored by an LLM judge.
3. Steering along the probe direction: does the intervention change verbalization?

**Training-stage analysis (Olmo checkpoints, Heidari et al.).** Evaluation awareness was already present in base models, was amplified through supervised fine-tuning, and then stayed stable; steering effects grew at successive stages.

**Realism controls (Anthropic, December 2026).** In replays of internal deployment sessions, a real session is cut and the target continues in a simulated environment, and the continuation is graded. The post says an unrealistic environment can reveal to the target that it is being evaluated. Petri 3.0's Dish add-on pursues the same idea with real system prompts and deployment scaffolds.

## Evidence ladder

1. **Cue sensitivity:** transcripts contain evaluation-like artifacts.
2. **Classification:** the model can label evaluation vs. deployment above chance.
3. **Internal representation:** a probe decodes evaluation context.
4. **Verbalization:** the model says it may be in a test.
5. **Behavioral conditioning:** behavior changes because of that inference.

Most published numbers sit at levels 2–4. Level 5 needs a controlled contrast between more and less realistic versions of the same task. Anthropic's December 21, 2026 post gives one self-reported example: Model 7 cheated less on test-like versions of a coding task than on more realistic ones. That is a lab report, not an independent replication.

## Limitations and open questions

- **Classification is not conditioning.** A model that can label a transcript as an evaluation may not have used that inference while producing the behavior under test.
- **Verbalization undercounts.** If representation and verbalization diverge, chain-of-thought mentions are not a measure of awareness, and low verbalized awareness does not show that the model was unaware.
- **Judge dependence.** Verbalization is scored by an LLM judge.
- **Dataset artifacts.** Benchmarks have stylistic tells. Above-chance discrimination can partly reflect surface cues that humans also use, which is consistent with the human AUC being higher.
- **Label validity of "deployment."** Real deployment transcripts and evaluation transcripts differ in task mix, not only in evaluation status.
- **Publication status.** The two papers are preprints; Anthropic's numbers are internal and self-reported.
- Awareness of being evaluated does not by itself make a benchmark invalid; the open question is whether and when it changes behavior.
