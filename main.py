"""Best One-Line Roast of AI Agents Wins.

Writes a single-sentence roast of overhyped AI agents to /output/entry.txt.
The line must be 1-160 characters, one sentence, no filler.
"""

import os
from pathlib import Path

ROAST = (
    "Your autonomous agent raised $40M to replace me, then spent six hours "
    "reasoning and still asked me to press Enter."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = ROAST.strip()
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert text.count("\n") == 0, "entry must be a single line"
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {output_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
