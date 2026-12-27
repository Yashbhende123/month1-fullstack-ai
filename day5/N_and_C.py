api_response = {
    "user": "Yashbhende123",
    "repos":[
        {
            "name": "month1-fullstack-ai", "stars": 10, "forks": 2,
            "name": "discord-bot", "stars": 5, "forks": 1,
            "name": "blender-scripts", "stars": 15, "forks": 3
        }
    ]
}
first_repo_name = api_response["repos"][0]["name"]
print("First repo name:", first_repo_name)

for repo in api_response["repos"]:
    print(f"Repo: {repo['name']}, Stars: {repo['stars']}, Forks: {repo['forks']}")

active_repos = {
    repo["name"]: {"stars": repo["stars"]
    for repo in api_response["repos"]
    if repo["stars"] > 0
    }
}
print("Active repos:", active_repos )