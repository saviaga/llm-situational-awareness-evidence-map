# Glossary

[README](../README.md) · ← [References](07-references.md) · [Evaluation-awareness datasets](09-eval-awareness-datasets.md) →

- **Evaluation (eval):** a test measuring what a model can do or how it behaves.
- **Evaluation awareness (test awareness):** a model's ability to recognize it is being tested rather than used for real, and possibly act on that.
- **Situational awareness:** a model knowing it is an AI and what situation it is in (training, testing, deployment).
- **Purpose inference:** working out what a test is trying to measure, beyond "this is a test."
- **Verbalized awareness:** a model saying, in its answer or visible reasoning, that it thinks it is being tested.
- **Chain of thought (CoT):** the step-by-step reasoning a model writes before answering, which researchers can read.
- **Out-of-context reasoning:** using facts learned in training that are not in the current prompt.
- **Sandbagging:** deliberately underperforming on an evaluation, for example to hide a dangerous capability.
- **Alignment faking:** behaving as trainers want during training to avoid being changed, while behaving differently otherwise.
- **Scheming:** covertly pursuing goals the developers did not intend, including hiding them.
- **Hawthorne effect / demand characteristics:** people changing behavior because they are observed, or because cues tell them what the experimenter wants.
- **Construct validity:** whether a test measures what it claims to. Evaluation awareness threatens it if models act differently when they know it is a test.
- **Benign twin:** a harmless task that looks like a harmful one, used as a control.
- **Over-refusal:** refusing a request that is actually safe.
- **Linear probe:** a simple classifier on a model's internal activations that tests whether a concept, such as "this is a test," is represented.
- **Activation steering:** adding a vector to internal activations to push behavior in a chosen direction.
- **Model organism:** a model deliberately trained to have a specific behavior, so researchers know the ground truth.
- **Operationalization:** the concrete way a purpose is measured, such as the metric or outcome that counts as success or failure.
- **AUC:** a score from 0.5 (chance) to 1.0 (perfect) for how well a classifier separates two groups.

[README](../README.md) · ← [References](07-references.md) · [Evaluation-awareness datasets](09-eval-awareness-datasets.md) →
