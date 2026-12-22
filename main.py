import os

LINE = (
    "I knocked the snowman's carrot into the cocoa at 4:12; "
    "20 kids drank soup, and now I'm head snowman."
)


def main():
    # Grader contract: one UTF-8 line of 1-280 characters.
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
