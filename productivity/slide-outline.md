# Productivity 3: Slide outline

**Task:** Plan a 5-minute presentation of my phishing-detector mini-project.

## Prompt used

```text
Create a slide outline for a 5-minute presentation of an AI phishing email detector built with
Python, Streamlit, Pandas, Scikit-learn and the Groq API. Audience: classmates and a faculty reviewer.
6 slides maximum. For each slide give: a title, 3 short bullet points, and a one-line speaker note.
End with an honest "limits and next steps" slide. Do not invent results I have not measured.
Facts: 105 synthetic emails (55 phishing, 50 legitimate); 12/12 automated tests pass; live accuracy
on the full dataset is not measured yet.
```

## Result

### Slide 1: The problem
- Phishing is a common way attackers get in
- Urgent wording and lookalike domains fool people
- Some scams have no link at all (gift card, CEO wire transfer)

*Speaker note: One real-world example makes this land in 20 seconds.*

### Slide 2: My approach
- Rule checks first (Pandas): urgency, bad domains, requests for passwords or OTPs
- Then an AI model (Groq, gpt-oss-20b) gives a verdict in strict JSON
- Dashboard compares the verdicts with the true labels

*Speaker note: Say why both are used: rules are predictable, the AI handles wording.*

### Slide 3: The data
- 105 synthetic emails: 55 phishing, 50 legitimate
- Edge cases on purpose: urgent but genuine emails, scams without links
- 4 emails try to attack the AI itself (prompt injection)

*Speaker note: Stress that no real personal data was used.*

### Slide 4: Keeping the AI safe
- Email text is fenced in tags and treated as data
- Links are never opened; the whole CSV is never sent to the model
- API key stays in `.env`; output is blocked if it looks like a key

*Speaker note: This is the part most people forget.*

### Slide 5: Testing and prompt improvement
- 12 automated tests, all passing, including empty CSV and API failure
- Prompt v1 to v2: injection counts as a warning sign, urgency alone does not
- Same 12 tests re-run after the change: still 12/12

*Speaker note: Be clear these tests cover the code around the model, with mocked API calls.*

### Slide 6: Limits and next steps
- Live accuracy on all 105 emails not measured yet
- Dataset is synthetic, so real-world accuracy is unknown
- Next: run the full evaluation, deploy on Streamlit Cloud

*Speaker note: Ending with limits builds trust.*

## Check

Every number on the slides comes from the prompt facts and from `PHISHING_EMAIL_DETECTOR/test-log.md`. No accuracy figure is claimed.
