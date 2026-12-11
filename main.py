"""Entry for make.fun bounty: The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (<=160 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

LINE = (
    "Eggplant, white miso, honey: score the flesh, roast until collapsing, "
    "glaze with miso-honey, broil 2 minutes till lacquered "
    "— silky, caramelised, Nobu-style."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, gate is 1-160"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
