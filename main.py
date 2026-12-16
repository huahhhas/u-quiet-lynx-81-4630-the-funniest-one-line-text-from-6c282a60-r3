import os

ENTRY = "your phone unlocked for my face. i saw the search history. we need to talk about the tiny hats and why there are nine."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
