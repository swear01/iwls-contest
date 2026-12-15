"""Check the full front and follow the cohort selected using round eight alone."""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
from verify_round import check_leaders, main

if __name__ == "__main__":
    check_leaders(HERE, "seed8", *main(HERE, full_front=True))
