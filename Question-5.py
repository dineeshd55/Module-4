from pathlib import Path

story_path = Path(__file__).parent / "story.txt"
count = 0

with open(story_path, "r", encoding="utf-8") as file:
    for line in file:
        if not line.startswith("T"):
            count += 1

print("Number of lines not starting with 'T':", count)
