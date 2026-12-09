import os as _os

TEXT = (
    "My Uber driver took a wrong turn at 7:42, spent twenty minutes "
    "arguing with his GPS, then charged me for the scenic route."
)
MAX_LEN = 140


def build():
    line = TEXT.strip()
    assert 1 <= len(line) <= MAX_LEN, len(line)
    return line


def run():
    line = build()
    try:
        _os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line)
        _os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    run()
