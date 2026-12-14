import os

TEXT = "Sorry I'm late — my toaster observed a moment of silence for the burnt slice, and I couldn't just leave."


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert TEXT.endswith(".")
    assert TEXT.count(".") == 1
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
