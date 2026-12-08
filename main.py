"""The Office One-Liner Open entry: reads the one-liner from entry.txt,
validates it against the gate (1-280 chars, not only whitespace),
and writes it to /output/entry.txt."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def load_line():
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as f:
        return f.read().strip()


def main():
    line = load_line()
    assert 1 <= len(line) <= 280, f"entry must be 1-280 chars, got {len(line)}"
    assert line.strip(), "entry must not be only whitespace"
    # on-topic: the judge's first criterion is that the joke is squarely
    # about working life; a line off that subject loses to any entry on it.
    lowered = line.lower()
    assert any(w in lowered for w in ("office", "printer", "meeting",
                                      "boss", "coworker", "deadline")), \
        "entry must be squarely about office life"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # read-back verification: the file must round-trip exactly
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == line, "read-back mismatch"
    print(f"wrote {len(line)} chars / {len(line.encode('utf-8'))} bytes "
          "to entry.txt (verified)")


if __name__ == "__main__":
    main()
