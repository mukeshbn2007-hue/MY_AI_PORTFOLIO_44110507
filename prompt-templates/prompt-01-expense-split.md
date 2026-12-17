# Prompt 1: Trip expense splitting

**Goal:** Work out the total spent on a friends' trip and who owes whom.

## Before (score 2/10)

```text
me and my friends went on a trip to pondi. hari spent 5000 on food, hussai spend 10,000 on rooms harish spent 12000 on travel like petrol and entrance tickets. so now we are not knowing how much we spent so can calculate the total amount spend split the bill and tell who much need to pay the other person how much
```

| Criterion | Pts | Why |
|-----------|:---:|-----|
| Role and context | 1 | Says it is a trip, but no role for the AI |
| Specific task | 1 | Three jobs run together in one sentence |
| Constraints and rules | 0 | Does not say equal split, currency, or fewest transfers |
| Output format | 0 | None, so every tool answered in a different shape |
| Safety and verification | 0 | No request to check the maths |

**What happened** (my 05-12-2026 comparison, same prompt in 4 tools):

| Tool | Accuracy (1-5) | Clarity (1-5) | Observation |
|------|:---:|:---:|-------------|
| ChatGPT | 5 | 5 | Summarised all expenses and gave a clear answer |
| Gemini | 3 | 3 | Expenses and splitting were unstructured |
| Claude | 4 | 3.5 | Summarised and structured |
| Copilot | 3 | 3 | Did not summarise properly |

The answers differed because the prompt left the format and rules open.

## After (score 9/10)

```text
Act as a careful accountant for a group of friends.

Three friends shared a trip to Pondicherry. Amounts are in Indian rupees.
- Hari paid 5000 (food)
- Hussain paid 10000 (rooms)
- Harish paid 12000 (petrol and entrance tickets)

Do this in order:
1. Add up the total spent.
2. Split it equally between the three of them.
3. For each person, show how much they paid, their share, and the balance (positive = is owed, negative = owes).
4. List the fewest payments needed so everyone is settled, as "X pays Y: amount".

Output: one table for step 3, then a numbered list for step 4.
Finally, check that all balances add up to zero and say "Check passed" or show the mistake.
```

| Criterion | Pts | Why |
|-----------|:---:|-----|
| Role and context | 2 | Accountant role, trip context, currency |
| Specific task | 2 | Four ordered steps with the real figures |
| Constraints and rules | 2 | Equal split, fewest payments, sign convention |
| Output format | 2 | Table, then numbered list |
| Safety and verification | 1 | Zero-sum check added, but no rule for uneven amounts |

**Expected answer** (verified by the code in [`../ai-coding`](../ai-coding)): total 27,000; each share 9,000; Hari pays Harish 3,000 and Hari pays Hussain 1,000.

**Lesson:** Fix the steps, the rules and the output shape, and ask the AI to check its own arithmetic.
