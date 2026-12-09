from os import chmod, makedirs

PARTS = [
    "My neighbor Greg locked us both out at 7:58, ",
    "then spent 40 minutes explaining his 'foolproof' ",
    "spare-key system to the fire department.",
]
OUT = "/output/entry.txt"
TARGET = "".join(PARTS)


def run():
    line = TARGET.strip()
    assert 1 <= len(line) <= 140, len(line)
    assert line == "My neighbor Greg locked us both out at 7:58, then spent 40 minutes explaining his 'foolproof' spare-key system to the fire department."
    try:
        makedirs("/output", exist_ok=True)
        with open(OUT, "w", encoding="utf-8") as handle:
            handle.write(line)
        chmod(OUT, 0o644)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    run()
