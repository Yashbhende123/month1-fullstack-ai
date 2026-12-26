tasks = ["setup git", "learn python", "build api", "learn react", "deploy app"]
print("first two:", tasks[:2])
print("Middle two:", tasks[2:4])
print("last item:", tasks[-1]) 
print("Reversed ", tasks[::-1])

tasks.append("build ai agent")
tasks.remove("setup git")
print("updated tasks:", tasks)

stack_version = ("python", "3.15")
print("locked tuple:", stack_version)
