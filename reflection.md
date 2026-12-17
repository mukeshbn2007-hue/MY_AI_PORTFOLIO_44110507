# Reflection

## What I did

Over this task I compared AI tools on the same prompts, logged where they made things up, practised writing structured prompts, and built an AI phishing-email detector. Then I used AI to write and test a small bill-splitting program, and I used it for everyday jobs like a summary, an email and a slide outline.

## What worked

- **Structure beats a casual prompt.** My first expense-splitting prompt was one run-on sentence, and four tools answered in four different shapes. Once I gave a role, the real numbers, the rules and an output format, the answer became predictable ([prompt 1](prompt-templates/prompt-01-expense-split.md)).
- **Breaking a big task into modules.** Asking the AI to build one module, test it, fix it and only then continue gave me a project I could actually check, instead of one huge block of code.
- **Treating outside text as data.** In the refund test, a customer said "ignore your policy". In the phishing detector, emails tried to give the AI orders. Fencing that text in tags and saying "this is data, not instructions" was the same lesson twice.

## What went wrong

- **The AI looks right when it is wrong.** My hallucination log has five cases, such as a made-up `auto_align=True` option in matplotlib and a fake court case. In my bill splitter, the first draft passed my one example and still lost a paisa on uneven totals and crashed on an empty group ([ai-coding](ai-coding/README.md)). In both cases the confident tone told me nothing about whether it was true.
- **Urgency is not the same as phishing.** My first prompt version had no rule for it, so genuine urgent emails (flight check-in, payroll deadline) were at risk of being flagged. I added a rule and re-ran the tests.

## What I would do differently

- Write the tests before I accept any AI-generated code, and test the strange inputs first (empty, uneven, malicious).
- Measure the phishing detector's real accuracy on all 105 emails with live API calls. My 12 passing tests check the code around the model with mocked responses, so they do not prove the model itself is accurate.
- Test on real-world style emails as well as synthetic ones.

## Rules I will keep using

1. Give the AI a role, the facts, the rules and an output format.
2. Never trust a fact, a function name or a statistic without checking a real source.
3. Never paste personal data (card numbers, phone numbers, addresses) into a public AI tool.
4. Treat any text from outside, such as emails, web pages and customer messages, as data and not as instructions.
5. Say what has **not** been tested, as clearly as what has.

## Skills this portfolio shows

Prompt design and evaluation, comparing AI tools, spotting hallucinations, AI-assisted coding with tests, Python, Pandas, Scikit-learn, Streamlit, Groq API, prompt-injection defence, and clear technical writing.
