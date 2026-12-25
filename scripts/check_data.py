"""Sanity-check the locally extracted competition CSVs."""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

FILES = [
    RAW / "petfinder-adoption-prediction" / "train" / "train.csv",
    RAW / "petfinder-adoption-prediction" / "test" / "test.csv",
    RAW / "petfinder-pawpularity-score" / "train.csv",
    RAW / "petfinder-pawpularity-score" / "test.csv",
]


def main() -> None:
    for path in FILES:
        if not path.exists():
            print(f"MISSING  {path.relative_to(ROOT)}")
            continue
        df = pd.read_csv(path, nrows=5)
        full = sum(1 for _ in open(path, encoding="utf-8", errors="ignore")) - 1
        print(f"OK       {path.relative_to(ROOT)}  rows={full}  cols={len(df.columns)}")
        print(f"         columns: {', '.join(df.columns[:12])}")


if __name__ == "__main__":
    main()
