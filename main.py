import os

SENTENCE = (
    "I did see you waving, but I was saving my one good brake squeal for "
    "the school crossing, and a stop with no witnesses simply wasn't "
    "worth the noise."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
