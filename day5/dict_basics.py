developer = {
    "name": "Develope",
    "track": "Full-stack + AI",
    "day":5,
    "skills": ["python", "git"]
}

print("name:", developer["name"])
print("Portfolio:", developer.get("portfolio", "No portfolio yet"))

developer["day"] = 6
developer["github"] = "https://github.com/developer"

for key, value in developer.items():
    print(f"{key}: {value}")