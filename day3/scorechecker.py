def get_grade(score):
    if score < 0 or score > 100:
        return "Invalid score"
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "Fail"

user_score = int(input("Enter your score (0-100): "))
grade = get_grade(user_score)
print(f"Your grade is: {grade}")