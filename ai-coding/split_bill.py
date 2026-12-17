"""Trip bill splitter (fixed version).

Given what each friend paid, work out each person's balance and the
smallest simple list of "who pays whom" transfers.

All maths is done in whole paise (integers), so no money is lost to
floating-point rounding.

Example (the Pondicherry trip):
    >>> split_bill({"Hari": 5000, "Hussain": 10000, "Harish": 12000})["transfers"]
    [('Hari', 'Harish', Decimal('3000')), ('Hari', 'Hussain', Decimal('1000'))]
"""
from decimal import Decimal


def _to_paise(amount):
    # Going through str() stops 0.1 + 0.2 style float noise creeping in.
    return int((Decimal(str(amount)) * 100).to_integral_value())


def _to_rupees(paise):
    return Decimal(paise) / 100


def split_bill(expenses):
    """expenses: {name: amount_paid}. Returns total, balances and transfers.

    balances > 0  -> the person is owed money
    balances < 0  -> the person owes money
    transfers     -> list of (payer, receiver, amount)
    """
    if not expenses:
        raise ValueError("expenses must contain at least one person")
    if any(amount < 0 for amount in expenses.values()):
        raise ValueError("amounts paid cannot be negative")

    paid = {name: _to_paise(amount) for name, amount in expenses.items()}
    total = sum(paid.values())
    count = len(paid)

    # FIX: split the total in whole paise and hand the leftover paise out one
    # each (in name order) so the shares add up to exactly the total.
    base, extra = divmod(total, count)
    share = {name: base + (1 if i < extra else 0) for i, name in enumerate(sorted(paid))}

    balances = {name: paid[name] - share[name] for name in paid}

    debtors = sorted(((n, -b) for n, b in balances.items() if b < 0), key=lambda x: (-x[1], x[0]))
    creditors = sorted(((n, b) for n, b in balances.items() if b > 0), key=lambda x: (-x[1], x[0]))

    transfers = []
    i = j = 0
    while i < len(debtors) and j < len(creditors):
        d_name, d_amt = debtors[i]
        c_name, c_amt = creditors[j]
        pay = min(d_amt, c_amt)
        transfers.append((d_name, c_name, _to_rupees(pay)))
        debtors[i] = (d_name, d_amt - pay)
        creditors[j] = (c_name, c_amt - pay)
        if debtors[i][1] == 0:
            i += 1
        if creditors[j][1] == 0:
            j += 1

    return {
        "total": _to_rupees(total),
        "balances": {name: _to_rupees(b) for name, b in balances.items()},
        "transfers": transfers,
    }


if __name__ == "__main__":
    trip = {"Hari": 5000, "Hussain": 10000, "Harish": 12000}
    result = split_bill(trip)
    print(f"Total spent: Rs {result['total']}")
    for payer, receiver, amount in result["transfers"]:
        print(f"{payer} pays {receiver}: Rs {amount}")
