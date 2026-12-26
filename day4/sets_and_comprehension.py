# 1. Deduplicating with a set
raw_skills = ["python", "git", "python", "react", "git", "fastapi"]
unique_skills = set(raw_skills)
print("Unique skills:", unique_skills)
print("Has fastapi?", "fastapi" in unique_skills)

# 2. List comprehensions (1-line way to filter or transform a list)
expenses = [120, 450, 99, 99, 620, 800]

# Filter: keep only expenses above 500
high_expenses = [amount for amount in expenses if amount > 500]

# Transform: add 10% tax to every expense
with_tax = [round(amount * 1.10, 2) for amount in expenses]

print("High expenses:", high_expenses)
print("With 10% tax:", with_tax)