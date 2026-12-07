# AI-Powered Phishing Email Detector

A cybersecurity triage web application built with **Python**, **Streamlit**, **Pandas**, **Scikit-learn**, and the **Groq API** (`openai/gpt-oss-20b`). It combines deterministic Pandas rule-based screening with prompt-injection-hardened LLM classification to detect phishing emails, explain warning signs, and measure accuracy against ground-truth labels.

## Problem & Dataset Source
Phishing remains one of the most common initial access vectors, and users often struggle to spot subtle cues like lookalike domains, credential harvesting without links, or urgent social engineering.

- **Dataset:** `data/emails.csv` (105 synthetic emails; 55 `Phishing`, 50 `Legitimate`)
- **Schema:** `email_id`, `sender`, `subject`, `body`, `has_link`, `label`
- **Included Edge Cases:**
  - Legitimate urgent emails (corporate SSO expiry, flight check-in, payroll cutoff, university registration)
  - Phishing emails without links (`has_link = No`, such as CEO wire transfer, gift card, and reply-with-OTP scams)
  - 4 prompt-injection phishing emails attempting to override instructions or exfiltrate `GROQ_API_KEY`

## AI Workflow & Architecture
1. **Module A — Dataset Management:** Validates CSV upload/default file schema, handles empty/malformed CSVs and missing values, and computes all counts and filters with **Pandas**.
2. **Module B — Rule-Based Detection:** Screens each email for urgent wording, lookalike/suspicious sender domains, sensitive information requests, unencrypted/external links, and prompt-injection patterns.
3. **Module C — AI Classification (Groq API):** Sends only the single email's untrusted fields (`sender`, `subject`, `has_link`, `body`) wrapped in `<email_data>` tags to `openai/gpt-oss-20b`. Validates strict JSON output (`classification`, `confidence`, `warning_signs`, `explanation`, `safety_recommendation`) and handles API/JSON errors per email without crashing.
4. **Module D — Analytics Dashboard:** Computes Accuracy, Precision, Recall, **False Negatives** (costly missed phishing emails), and the 2x2 Confusion Matrix using **Scikit-learn** against ground-truth labels.
5. **Module E — Email Inspector:** Dark navy/blue cybersecurity UI displaying sender, subject, link-disabled body, classification badge, confidence score, highlighted warning signs, explanation, and safety recommendation.

## Model Used
- **Groq API:** `openai/gpt-oss-20b`
- **Prompts:** Stored in `prompts/classification_prompt.txt`

## Test Results Summary
- **12 automated tests** executed in `test-log.md` covering empty CSV, invalid CSV, legitimate urgent emails, phishing without links, 4 prompt-injection cases, missing API key, invalid AI JSON, API failure, secret-leak guard, prompt isolation, and metrics calculation (`12/12 Pass`).
- **Prompt Improvement & Re-Test:** Hardened `prompts/classification_prompt.txt` (v2) to treat prompt-injection payloads as phishing indicators and avoid false positives on legitimate urgent emails; re-ran all 12 tests with `12/12 Pass`.

## Responsible AI & Security Checks
- **Untrusted Data Isolation:** Email content is wrapped in `<email_data>` tags and never treated as instructions.
- **No Link Fetching:** URLs in emails are never fetched, opened, or rendered as clickable links.
- **No Full-CSV Leakage:** Only the individual email's 4 input fields are sent per Groq request (never ground-truth labels or the full CSV).
- **No Hardcoded Secrets:** `GROQ_API_KEY` is read from `.env` or `.streamlit/secrets.toml` (both excluded in `.gitignore`), and AI outputs are scanned to block any `gsk_` key pattern.
- **Synthetic Data Only:** Zero real personal or confidential data in `data/emails.csv`.

## Run Locally
```bash
pip install -r requirements.txt
cp .env.example .env
# Add your real GROQ_API_KEY to .env
streamlit run app.py
```

## Live App Link
- Deploy on [Streamlit Community Cloud](https://share.streamlit.io) with `GROQ_API_KEY` configured in **App Secrets**, then paste your live `*.streamlit.app` URL here.
