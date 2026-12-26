import os

SENTENCE = (
    "I didn't quit in that storm, I was simply on strike after you "
    "left me dripping in the hallway for a week and then expected me "
    "to perform like a tent at your nine o'clock meeting."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
