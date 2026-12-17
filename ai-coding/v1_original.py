"""Version 1 - first AI-generated draft of the trip bill splitter (kept as evidence of the bug).

Do not use this file. See split_bill.py for the fixed version and README.md for the bug report.
"""


def split_bill(expenses):
    """expenses: {name: amount_paid}. Returns total, balances and who pays whom."""
    total = sum(expenses.values())
    share = round(total / len(expenses), 2)
    balances = {name: round(paid - share, 2) for name, paid in expenses.items()}

    debtors = sorted(((n, -b) for n, b in balances.items() if b < 0), key=lambda x: -x[1])
    creditors = sorted(((n, b) for n, b in balances.items() if b > 0), key=lambda x: -x[1])

    transfers = []
    i = j = 0
    while i < len(debtors) and j < len(creditors):
        d_name, d_amt = debtors[i]
        c_name, c_amt = creditors[j]
        pay = round(min(d_amt, c_amt), 2)
        transfers.append((d_name, c_name, pay))
        debtors[i] = (d_name, round(d_amt - pay, 2))
        creditors[j] = (c_name, round(c_amt - pay, 2))
        if debtors[i][1] == 0:
            i += 1
        if creditors[j][1] == 0:
            j += 1

    return {"total": total, "balances": balances, "transfers": transfers}
