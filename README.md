# My AI Portfolio

| | |
|---|---|
| **Name** | Mukesh Booma NagendraKumar |
| **Register No.** | 44110507 |
| **Programme** | B.E. Computer Science and Engineering (3rd year), Sathyabama Institute of Science and Technology |
| **Course** | My_AI_Portfolio |

## Skills shown

- **Prompt engineering:** structured prompts, before/after rewrites, scoring, task decomposition
- **Evaluating AI tools:** ChatGPT, Gemini, Claude and Copilot compared on the same prompts; hallucination log
- **AI-assisted coding:** generate, test, find a bug, fix, re-test (Python, `unittest`)
- **Applied AI project:** Python, Streamlit, Pandas, Scikit-learn, Groq API
- **AI safety:** prompt-injection defence, untrusted-data handling, secret protection
- **Productivity with AI:** summary, email, slide outline

## What is in this repository

| Requirement | Where to look |
|-------------|---------------|
| 5 prompt templates (before/after, score) | [`prompt-templates/`](prompt-templates/README.md) |
| AI coding (code + bug found and fixed) | [`ai-coding/`](ai-coding/README.md) |
| Productivity: summary, email, slide outline | [`productivity/`](productivity/) ([summary](productivity/summary.md), [email](productivity/email.md), [slide outline](productivity/slide-outline.md)) |
| Individual AI mini-project | [`mini-project/`](mini-project/README.md), code in [`PHISHING_EMAIL_DETECTOR/`](PHISHING_EMAIL_DETECTOR/README.md) |
| Reflection | [`reflection.md`](reflection.md) |
| Earlier experiments (tool comparison, token calculation, hallucination log, JSON formatting) | [`1-PROMPT-TEMPLATE-(05-12-2026)/`](1-PROMPT-TEMPLATE-%2805-12-2026%29/) (PDFs) |

## Highlights

- **Prompt scores** went from 2-6 out of 10 before to 9 out of 10 after, using a 5-part rubric explained in [`prompt-templates/README.md`](prompt-templates/README.md).
- **Bug found by testing AI code:** the first draft of my bill splitter lost a paisa on uneven totals and crashed on empty input. The fix and the failing test output are in [`ai-coding/`](ai-coding/README.md).
- **Mini-project:** an AI phishing-email detector with rule checks, a Groq-powered classifier, prompt-injection defences and 12 passing automated tests.

## Honest notes

- The phishing detector's tests use mocked API responses. Its live accuracy on the 105-email dataset has not been measured yet.
- Prompt scores rate the quality of the prompt (a self-assessed rubric), not the model's output.

## Quick start

```bash
# AI coding exercise
cd ai-coding && python3 test_split_bill.py

# Mini-project
cd PHISHING_EMAIL_DETECTOR
pip install -r requirements.txt
cp .env.example .env     # add your GROQ_API_KEY
streamlit run app.py
```

Live link : https://myaiportfolio44110507-dqg4w8iisvkkur5p4fgrq3.streamlit.app/
