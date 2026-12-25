"""EDA cepat PawPledge - Adoption Prediction + Pawpularity.
Jalankan: python notebooks/01_eda.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "petfinder-adoption-prediction"
PAW = ROOT / "data" / "raw" / "petfinder-pawpularity-score"


def main() -> None:
    train = pd.read_csv(RAW / "train" / "train.csv")
    paw = pd.read_csv(PAW / "train.csv")

    print("=== ADOPTION TRAIN ===")
    print(f"shape: {train.shape}")
    print("\nAdoptionSpeed (0=cepat .. 4=lambat):")
    print(train["AdoptionSpeed"].value_counts().sort_index())
    print(f"\nP(speed>=3) = {(train['AdoptionSpeed'] >= 3).mean():.1%}")
    print(f"P(speed==4) = {(train['AdoptionSpeed'] == 4).mean():.1%}")

    print("\nMissing per kolom (>0):")
    miss = train.isna().sum()
    print(miss[miss > 0] if (miss > 0).any() else "tidak ada")

    print(f"\nRescuerID unik: {train['RescuerID'].nunique()} | "
          f"PetID unik: {train['PetID'].nunique()} | duplikat PetID: {train['PetID'].duplicated().sum()}")

    fee = train["Fee"] if "Fee" in train else pd.Series(dtype=float)
    if len(fee):
        print(f"\nFee: median={fee.median()}, mean={fee.mean():.1f}, max={fee.max()}, "
              f"proporsi Fee=0: {(fee == 0).mean():.1%}")

    print(f"\nAge (bulan): median={train['Age'].median()}, max={train['Age'].max()}, "
          f"Age=0: {(train['Age'] == 0).sum()}")
    for col in ["Type", "Gender", "MaturitySize", "FurLength", "Vaccinated",
                "Dewormed", "Sterilized", "Health"]:
        if col in train:
            print(f"\n{col}: {train[col].value_counts(dropna=False).head(6).to_dict()}")

    print("\nKolom foto/metadata:", [c for c in train.columns if "Photo" in c or "Desc" in c or "Sentiment" in c])

    # Sinyal awal: rata-rata AdoptionSpeed per nilai kolom kategorikal penting
    print("\n=== SINYAL AWAL vs AdoptionSpeed (mean) ===")
    for col in ["Type", "Vaccinated", "Dewormed", "Sterilized", "Health", "MaturitySize"]:
        if col in train:
            g = train.groupby(col)["AdoptionSpeed"].mean().round(2).to_dict()
            print(f"{col}: {g}")
    if "PhotoNumber" in train:
        print(f"korelasi PhotoNumber vs AdoptionSpeed: {train[['PhotoNumber','AdoptionSpeed']].corr().iloc[0,1]:.3f}")

    print("\n=== PAWPULARITY TRAIN ===")
    print(f"shape: {paw.shape}")
    target = [c for c in paw.columns if "Pawpularity" in c]
    print(f"kolom target: {target}")
    if target:
        t = target[0]
        print(paw[t].describe().round(3).to_string())
        flags = [c for c in paw.columns if c not in target + ["Id"]]
        corrs = paw[flags + [t]].corr()[t].drop(t).sort_values(key=abs, ascending=False)
        print("\nKorelasi flag foto vs Pawpularity (abs terbesar):")
        print(corrs.round(3).to_string())


if __name__ == "__main__":
    main()
