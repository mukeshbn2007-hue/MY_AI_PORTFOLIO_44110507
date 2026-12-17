# Prompt Templates (5 prompts, before / after, scored)

Each prompt below has a **before** version, an **after** version, and a **score** for each.

| # | Prompt | Before | After | File |
|---|--------|:------:|:-----:|------|
| 1 | Trip expense splitting | 2/10 | 9/10 | [prompt-01-expense-split.md](prompt-01-expense-split.md) |
| 2 | Angry-customer support reply | 4/10 | 9/10 | [prompt-02-support-reply.md](prompt-02-support-reply.md) |
| 3 | Refund policy + prompt-injection test | 3/10 | 9/10 | [prompt-03-policy-injection.md](prompt-03-policy-injection.md) |
| 4 | Task decomposition (build an app in stages) | 2/10 | 9/10 | [prompt-04-task-decomposition.md](prompt-04-task-decomposition.md) |
| 5 | Phishing classifier system prompt (v1 to v2) | 6/10 | 9/10 | [prompt-05-phishing-classifier.md](prompt-05-phishing-classifier.md) |

## How the score works

The score rates **the prompt itself**, out of 10. It is a self-assessed rubric, not a benchmark of the model's answer.
Each of the five criteria is worth 0 to 2 points (0 = missing, 1 = partly there, 2 = clear).

| Criterion | What earns the 2 points |
|-----------|-------------------------|
| Role and context | The AI knows who it is acting as and the situation |
| Specific task | One clear job, with the real facts supplied |
| Constraints and rules | Limits stated: length, tone, policy, what not to do |
| Output format | The shape of the answer is fixed (table, JSON, 4 lines, ...) |
| Safety and verification | Untrusted input is fenced off and the AI is asked to check its own work |

## Where the "before" prompts come from

- Prompts 1, 2 and 3: my original wording from the 05-12-2026 tool-comparison experiments, copied exactly (typos included).
- Prompt 4: the "before" is a one-line baseline written for comparison. The "after" is my real prompt from `1-PROMPT-TEMPLATE-(05-12-2026)/TASK DECOMPOSITION.pdf`.
- Prompt 5: the "before" is v1 of the phishing classifier prompt, and the "after" is v2, which is the one in `PHISHING_EMAIL_DETECTOR/prompts/classification_prompt.txt`.

The original experiment write-ups (tool comparison tables, token calculation, hallucination log, JSON formatting) are kept as PDFs in `1-PROMPT-TEMPLATE-(05-12-2026)/`.
