import os

TEXT = (
    "Day 214 of you drooling on me and calling it 'sleeping like a baby.' "
    "We need to talk about boundaries."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
