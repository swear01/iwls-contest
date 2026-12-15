"""Recompute this round's tables from the verified candidate ledger."""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
from verify_round import main

if __name__ == "__main__":
    main(HERE)
