"""Everything Is the Sequel: write the data2 one-liner entry to entry.txt."""
import os
from pathlib import Path

ENTRY = "I renamed every variable to data2 because data was already taken, and consistency matters: now nothing in the codebase pretends to be special, everything is the sequel, and the sequel always compiles."

# One line only: the flat certainty is the joke, so nothing follows it.
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
