import os

SENTENCE = (
    "I did see you waving, but I was saving my one dramatic brake squeal "
    "for the school crossing, and your empty stop had no witnesses to "
    "appreciate it."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
