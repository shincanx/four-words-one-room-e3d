import os

TEXT = 'During the parent meeting, I snapped, "Your kid started it."'


def main():
    # Validate the brief's hard rules before writing anything.
    assert 1 <= len(TEXT) <= 140, "entry must be 1-140 characters"
    quoted = TEXT.split('"')[1]
    assert len(quoted.split()) == 4, "quoted speech must be exactly four words"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
