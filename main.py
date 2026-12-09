"""Emit one lazy one-liner for a make.fun bounty."""

from pathlib import Path

PUNCHLINE = (
    "I don't avoid work \u2014 I delegate it to future me, an employee "
    "who has never shown up once and yet keeps getting assigned every emergency."
)


def choose_destination():
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-check"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main():
    assert 1 <= len(PUNCHLINE) <= 200, "entry must be 1-200 characters"
    assert PUNCHLINE.strip(), "entry must not be only whitespace"
    target = choose_destination()
    target.write_text(PUNCHLINE, encoding="utf-8")
    read_back = target.read_text(encoding="utf-8")
    assert read_back == PUNCHLINE, "read-back verification failed"
    assert 1 <= len(read_back) <= 200
    print(f"wrote {len(PUNCHLINE)} characters to {target}")


if __name__ == "__main__":
    main()
