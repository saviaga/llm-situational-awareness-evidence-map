# From Judge Scores to Assurance Evidence: Correcting and Reporting LLM-as-a-Judge Metrics

[README](../../README.md) · [Papers by question](../02-papers-by-question.md) · [References](../07-references.md)

- **Authors:** Rizzuto, M., Rabe, D., Lam, K., Lange, B., & Brown, S. All five authors are on the AI Assurance Team at BABL AI Inc.; Lange is also affiliated with Ludwig-Maximilians-Universität München and the Munich Center for Machine Learning (MCML).
- **Source:** arXiv:2612.25066v1 [cs.AI], submitted 15 December 2026. https://arxiv.org/abs/2612.25066
- **Evidence status:** Preprint (arXiv; no peer-reviewed version found)
- **Map entry:** [Section 4 of Papers by question](../02-papers-by-question.md#from-judge-scores-to-assurance-evidence-correcting-and-reporting-llm-as-a-judge-metrics-rizzuto-et-al-2026)
- **Summary checked:** 16 December 2026, against the arXiv abstract and PDF (v1).

## Core argument

When an LLM judge scores an evaluation, its raw pass rate is evidence about the judge as much as about the system under test. It should not support assurance claims such as "safe to deploy" unless it is corrected for the judge's own errors.

## The problem

- Most evaluations report the judge's raw pass rate with a confidence interval that treats the judge as error-free.
- Judges make both false positives and false negatives, so the raw rate is biased, and the direction of the bias is unknown without checking the judge against human labels.
- The interval leaves out the uncertainty in estimating the judge's error rates, and that uncertainty dominates when the human-labeled calibration set is small.

## The fix

The paper restates an established correction (roughly as set out by Lee et al.); it does not propose a new method.

- Estimate the judge's true-positive rate α and false-positive rate β on a human-labeled calibration set.
- Compute the corrected rate p̂ = (ŝ − β̂) / (α̂ − β̂), where ŝ is the judge's raw pass rate.
- Propagate the uncertainty in α and β into the confidence interval. The paper uses the delta method.

## Key numbers

| Example | Uncorrected judge result | Corrected result |
|---|---|---|
| Worked example: a medical question-answering system must be accurate at least 85% of the time to justify deployment (N = 5,000; α̂ = 0.97; β̂ = 0.35) | 87% (95% CI 0.861–0.879); the lower bound is above 85%, so it looks like a pass | 83.9% (95% CI 0.785–0.892); the interval contains the threshold, so the result is inconclusive, and the interval is about 6 times wider |
| JailbreakBench: GPT-4 attack success rate | 34.0%, as reported by the judge | 27.0% (95% CI 15.1–39.0%) |

- If only the judge's overall agreement rate with humans (90.7% on 300 items) and the class composition had been reported for JailbreakBench, rather than the per-class error rates, the corrected value could have been anywhere from 22.6% to 45.6%.
- The authors reviewed a small, selective sample of seven published LLM-as-a-judge evaluations. Most do not report the per-class judge error rates needed to reproduce the correction, although several do report an overall agreement rate.

## Proposed six-element minimum reporting standard

1. **Define the estimand.** State the true success rate being measured, under an explicit criterion, for a specified evaluation domain and input population.
2. **Document the judge.** Record the model, its version or API snapshot, the exact prompt or rubric, the output format, and any post-processing.
3. **Calibrate the judge and report the calibration data.** Use a human-labeled calibration set from the evaluation domain, and report the per-class counts and the resulting estimates of α and β.
4. **Report the bias-corrected estimate** and the formula used.
5. **Report the propagated uncertainty.** Give the full confidence interval for the corrected estimate, the evaluation-set size, and the interval method.
6. **State scope and limitations.** Identify the assumptions relied on, including the stability of the judge's error rates across the calibration and evaluation sets.

## Why it matters

The paper applies directly to LLM evaluation and rubric-based scoring. An LLM judge's agreement rate alone is not enough to support conclusions about a system's behavior; per-class error rates and corrected estimates with honest uncertainty are needed to reproduce the correction. For this map, the point is methodological: judge-scored evaluation and evaluation-awareness results are only as reliable as the judge behind them, and uncorrected judge rates can misstate both the estimate and its uncertainty.

## Limitations noted by the authors

The analysis propagates statistical uncertainty from estimated judge error rates but does not address sampling bias from uneven coverage of the evaluation domain. Extensions to LLM ensembles and to multinomial or ordinal outcomes are outside the paper's scope.
