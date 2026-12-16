"""Compare groups of candidates and estimate the area reduction needed for 95."""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
from score_budget import main

if __name__ == "__main__":
    main(HERE)
