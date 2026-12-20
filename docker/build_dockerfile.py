#!/usr/bin/env python3
"""Regenerate the root Dockerfile from docker/stages/*.dockerfile.

The root Dockerfile is a generated artifact: each file in docker/stages/
contains one build stage (identified by its `FROM ... AS <stage>` line) and
they are concatenated in filename order to form the complete Dockerfile.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAGES_DIR = ROOT / "docker" / "stages"
OUTPUT = ROOT / "Dockerfile"

HEADER = """\
# ------------------------------------------------------------------
# GENERATED FILE - do not edit directly.
# Sources: docker/stages/*.dockerfile
# Regenerate: make dockerfile
# ------------------------------------------------------------------
"""


def main() -> int:
    stages = sorted(STAGES_DIR.glob("*.dockerfile"))
    if not stages:
        print(f"error: no stage files found in {STAGES_DIR}", file=sys.stderr)
        return 1
    OUTPUT.write_text(HEADER + "".join(p.read_text() for p in stages))
    print(f"Wrote {OUTPUT} from {len(stages)} stage files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
