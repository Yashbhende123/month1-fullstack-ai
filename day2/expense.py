expenses = [120, 450, 99, 99, 620]
total = 0

for amount in expenses:
    total += amount
    if amount > 500:
       print(f"High expense:Rs {amount}")
    else:
        print(f"Normal expense: Rs {amount}")

print(f"Total spent: Rs {total}")