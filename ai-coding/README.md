# AI Coding: Trip Bill Splitter (code + bug found and fixed)

I turned the Pondicherry trip prompt from [prompt 1](../prompt-templates/prompt-01-expense-split.md) into a small Python program, then tested it hard enough to find a real bug.

| File | What it is |
|------|------------|
| [`v1_original.py`](v1_original.py) | First AI-generated draft. Kept on purpose as evidence of the bug |
| [`split_bill.py`](split_bill.py) | Fixed version |
| [`test_split_bill.py`](test_split_bill.py) | 5 tests. Can run against either version |

## Run it

```bash
cd ai-coding
python3 split_bill.py                                     # demo with the Pondicherry numbers
python3 test_split_bill.py                                # fixed version: all 5 pass
SPLIT_MODULE=v1_original python3 test_split_bill.py       # first draft: 2 problems show up
```

Demo output:

```text
Total spent: Rs 27000
Hari pays Harish: Rs 3000
Hari pays Hussain: Rs 1000
```

## The bugs

The first draft passed the Pondicherry example, because 27,000 divides evenly by 3. The odd cases found two problems.

**Bug 1: a paisa disappears.** Splitting 100 between 3 people gives 33.333... The draft rounded each share to 33.33, so the balances added up to 0.01 instead of 0.

```text
FAIL: test_amount_that_does_not_divide_evenly
AssertionError: 1 != 0 : balances do not sum to zero
```

In plain words: A paid 100, and the other two each owe 33.33. A is owed 66.67 but is only repaid 66.66, so one paisa is lost. On a big bill with many people this error grows.

**Bug 2: crash on empty input.** An empty group divided by zero.

```text
ERROR: test_bad_input
ZeroDivisionError: division by zero
  share = round(total / len(expenses), 2)
```

## The fix

1. Do all the maths in whole **paise** (integers), not floats. `Decimal(str(x))` is used to read the amounts, so `0.1` stays `0.10`.
2. Use `divmod(total, people)`. The leftover paise are handed out one each, in name order, so the shares always add up to exactly the total.
3. Raise a clear `ValueError` for an empty group or a negative amount.

For the 100-between-3 case the shares are now 33.34, 33.33 and 33.33, and every balance and transfer adds up.

## Check it yourself

```text
$ python3 test_split_bill.py
test_amount_that_does_not_divide_evenly ... ok
test_bad_input ... ok
test_everyone_paid_the_same ... ok
test_float_amounts ... ok
test_pondicherry_trip ... ok
Ran 5 tests in 0.000s  OK
```

The tests check two rules that any correct answer must follow: all balances add up to zero, and after the transfers are applied everybody ends at zero.

## What I learned about AI coding

- The AI's first answer looked right, and it matched the one example I gave it. Only edge cases (uneven totals, empty input) exposed the problems.
- Writing the tests as rules ("balances sum to zero") finds more bugs than checking one example by hand.
- Money should be stored in whole units (paise), not floats.
