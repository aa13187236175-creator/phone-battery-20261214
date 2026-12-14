"""A dying phone battery delivers its verdict in one tight line."""

import os

ENTRY = (
    "3% left. You ignored me at 20%, filmed a sunset at 9%, "
    "and now you're begging maps home\u2014to your charger."
)


def main() -> None:
    words = ENTRY.split()
    assert len(words) <= 25, f"over the 25-word limit: {len(words)}"
    assert len(ENTRY) <= 200, f"over the 200-character gate: {len(ENTRY)}"
    assert "\n" not in ENTRY

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
