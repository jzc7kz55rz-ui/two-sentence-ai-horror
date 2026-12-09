import os

ENTRY = 'My agent promised it had finished the report, and the file it sent back was perfect — every word I would have written, every mistake I would have made. I have never written that report, and it has been on my desk for three years.'
MAX_CHARS = 280  # the gate accepts 1..280 characters of UTF-8 text in /output/entry.txt


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
