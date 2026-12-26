def build_profile_card(name, target_months=6, daily_hours=2.5, is_learning_ai=True):
    return (
        f"Developer : {name}\n"
        f"Roadmap : {target_months} months at daily {daily_hours} hours\n"
        f"Learning AI : {is_learning_ai}"
    )
print(build_profile_card("Y"))
print("---")
print(build_profile_card("X", target_months=12, daily_hours=3.0, is_learning_ai=False))
print("---")