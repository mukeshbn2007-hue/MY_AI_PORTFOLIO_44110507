# Individual AI Mini-Project: AI-Powered Phishing Email Detector

A cybersecurity triage web app that checks emails with simple rules and an AI model together, explains each decision, and measures itself against known labels.

**Code:** [`../PHISHING_EMAIL_DETECTOR`](../PHISHING_EMAIL_DETECTOR) (full README, `app.py`, dataset, prompt, test log)
**Project write-up with output screenshots (PDF):** [`07-12-2026_MINI_PROJECT.pdf`](../PHISHING_EMAIL_DETECTOR/07-12-2026_MINI_PROJECT.pdf)

## What it does

| Module | Job | Tools |
|--------|-----|-------|
| A. Dataset management | Validates the CSV, handles empty or broken files and missing values, computes counts and filters | Pandas |
| B. Rule-based detection | Flags urgent wording, lookalike domains, requests for passwords/OTPs, unencrypted links, injection text | Python `re` |
| C. AI classification | Sends one email at a time to `openai/gpt-oss-20b` and validates the JSON answer | Groq API |
| D. Analytics dashboard | Accuracy, precision, recall, false negatives, confusion matrix against ground-truth labels | Scikit-learn |
| E. Email inspector | Shows sender, subject, badge, confidence, warning signs, explanation, safety tip | Streamlit |

## Data

`data/emails.csv`: 105 synthetic emails (55 phishing, 50 legitimate) with columns `email_id, sender, subject, body, has_link, label`.
It includes urgent-but-genuine emails, phishing without links, and 4 emails that try to prompt-inject the AI.

## AI involvement

- **Built with AI:** the app was generated module by module from my task-decomposition prompt ([prompt 4](../prompt-templates/prompt-04-task-decomposition.md)), with a run-test-fix loop after each module.
- **AI inside the app:** the Groq model classifies emails using a hardened system prompt ([prompt 5](../prompt-templates/prompt-05-phishing-classifier.md)).

## Testing

12 automated tests (see [`test-log.md`](../PHISHING_EMAIL_DETECTOR/test-log.md)): empty CSV, invalid CSV, legitimate urgent email, phishing without links, 4 prompt-injection emails, missing API key, invalid AI output, API failure, and metrics maths. All 12 passed before and after the prompt improvement from v1 to v2.

## Responsible AI

- Email text is treated as untrusted data and is never obeyed.
- Links are never fetched or opened.
- Only the one email's four fields go to the model; labels and the rest of the CSV never do.
- No API key in the code; AI output containing a `gsk_` key pattern is blocked.
- Synthetic data only.

## Honest limits

- The 12 tests cover the code around the model and use mocked API calls.
- Accuracy of the live model on all 105 emails has **not** been measured yet. It needs a `GROQ_API_KEY`.
- The dataset is synthetic, so real-world accuracy is unknown.

## Run it

```bash
cd PHISHING_EMAIL_DETECTOR
pip install -r requirements.txt
cp .env.example .env      # add your GROQ_API_KEY
streamlit run app.py
```
