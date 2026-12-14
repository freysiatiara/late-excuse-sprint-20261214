import os

TEXT = "Sorry I'm late — my toaster observed a moment of silence for the burnt slice, and I couldn't just leave."


def validate_entry(text):
    """Explicit guard: one non-empty sentence, 1-160 chars, no inner newline."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry length must be 1-160 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must not contain a newline")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending with '.'")


def main():
    validate_entry(TEXT)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
