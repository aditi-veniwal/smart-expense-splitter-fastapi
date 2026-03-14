def min_cash_flow(balances: dict):
    settlements = []

    creditors = []
    debtors = []

    for user, amount in balances.items():
        if amount > 0:
            creditors.append([user, amount])
        elif amount < 0:
            debtors.append([user, -amount])

    i = 0
    j = 0

    while i < len(debtors) and j < len(creditors):

        debtor, debt = debtors[i]
        creditor, credit = creditors[j]

        settled_amount = min(debt, credit)

        settlements.append({
            "from": debtor,
            "to": creditor,
            "amount": settled_amount
        })

        debtors[i][1] -= settled_amount
        creditors[j][1] -= settled_amount

        if debtors[i][1] == 0:
            i += 1

        if creditors[j][1] == 0:
            j += 1

    return settlements

def calculate_balances(expenses, splits):
    balances = {}

    for expense in expenses:
        payer = expense.paid_by
        balances[payer] = balances.get(payer, 0) + expense.amount

    for split in splits:
        user = split.user_id
        balances[user] = balances.get(user, 0) - split.amount

    return balances

def get_balances(expenses, splits):

    balances = {}

    for expense in expenses:
        payer = expense.paid_by
        balances[payer] = balances.get(payer, 0) + expense.amount

    for split in splits:
        user = split.user_id
        balances[user] = balances.get(user, 0) - split.amount

    return balances