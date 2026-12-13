with open("story.txt", "r") as f:
    count = 0
    for line in f:
        if not line.startswith("T"):
            count += 1

print(count)