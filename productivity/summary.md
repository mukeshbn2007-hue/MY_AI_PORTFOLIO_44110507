# Productivity 1: Summary

**Task:** Turn my long project README into a short summary a non-technical person can read in 30 seconds.

## Prompt used

```text
Summarise the project below for someone who is not technical. Use exactly 4 bullet points,
each under 20 words, then one sentence on what is still not done. Do not add any claim that is
not in the text.

<project_text>
AI-Powered Phishing Email Detector. A Streamlit app using Pandas, Scikit-learn and the Groq API
(openai/gpt-oss-20b). It combines rule-based screening (urgent wording, lookalike domains,
sensitive-information requests, prompt-injection patterns) with an AI classifier that returns JSON
(classification, confidence, warning signs, explanation, safety tip). A dashboard shows accuracy,
precision, recall, false negatives and a confusion matrix against labels. Dataset: 105 synthetic
emails (55 phishing, 50 legitimate). 12 automated tests passed. Live accuracy on the full dataset
has not been measured yet.
</project_text>
```

## Result

- Checks emails for scam signs using simple rules and an AI model together.
- Tells you why an email looks suspicious and what to do about it.
- Scores itself on 105 practice emails, with special attention to missed scams.
- Treats email text as untrusted, so a scam cannot give the AI orders.

Still not done: the AI's accuracy on all 105 emails has not been measured with live calls yet.

## Check

Each bullet matches a claim in the source text, and the "not done" line comes from the last sentence of the source. Time saved: about 10 minutes of rewriting.
