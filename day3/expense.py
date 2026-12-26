def summarize_expenses(expenses, limit=500):
    total = 0
    high expenses = []

    for amount in expenses:
        total += amount
        if amount > limit:
            high_expenses.append(amount)
    return total, high_expenses

daily_expenses