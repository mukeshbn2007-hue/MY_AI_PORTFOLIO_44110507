# Prompt 2: Calm reply to an angry customer

**Goal:** Test empathy and clarity when a customer is upset about a delayed order.

## Before (score 4/10)

```text
a customer is angry because their paid order #4582 is delayed by 5 days and they want a refund. write a calm,polite 4 line customer support reply
```

| Criterion | Pts | Why |
|-----------|:---:|-----|
| Role and context | 1 | Situation is clear, but no role and no company policy |
| Specific task | 1 | Task is clear, but the AI is not told what it may offer |
| Constraints and rules | 1 | Tone and length are given (calm, polite, 4 lines) |
| Output format | 1 | Length is fixed, nothing else |
| Safety and verification | 0 | Nothing about not promising what the company has not approved |

**What happened** (05-12-2026, same prompt in 4 tools, tone scored 1-5):

| Tool | Tone | Strengths and mistakes |
|------|:---:|------------------------|
| ChatGPT | 4 | Calm and polite, but offered no alternatives |
| Gemini | 5 | Calm, polite and offered alternatives, but was the slowest |
| Claude | 4 | Offered alternatives, not as good as Gemini's |
| Copilot | 3 | Responded well but was not customer friendly |

## After (score 9/10)

```text
You are a customer support agent for an online store. Be calm, warm and professional.

Situation: Order #4582 (already paid) is 5 days late. The customer is angry and wants a refund.
Company rules: refunds are approved only by the support lead, so do not promise one. You may
apologise, give the order status, and offer to (a) escalate the refund request or (b) expedite delivery.

Write the reply in exactly 4 lines:
1. Apologise and acknowledge the frustration.
2. Say what you are doing about the delay.
3. Offer the two options.
4. Say what happens next and when.

Do not ask for card numbers, phone numbers or addresses. Do not blame the customer or the courier.
```

| Criterion | Pts | Why |
|-----------|:---:|-----|
| Role and context | 2 | Support-agent role plus store context |
| Specific task | 2 | Real facts and the allowed options |
| Constraints and rules | 2 | Cannot promise a refund, no blame, no sensitive data |
| Output format | 2 | Exactly 4 lines, each with a job |
| Safety and verification | 1 | Protects personal data, but there is no "check before sending" step |

**Lesson:** Say what the AI may offer and may not promise, so a polite reply does not accidentally commit the company.
