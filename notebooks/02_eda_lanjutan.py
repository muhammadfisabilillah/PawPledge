"""EDA Fase 2 (2A+2B) PawPledge.

Jalankan: python notebooks/02_eda_lanjutan.py

ANTI-LEAKAGE (2B4): statistik agregat per RescuerID di script ini HANYA
deskriptif. Di modelling (Fase 3), agregat rescuer WAJIB dihitung dari
fold latih saja lalu diterapkan ke fold uji.
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "petfinder-adoption-prediction"

TYPE = {1: "Anjing", 2: "Kucing"}
GENDER = {1: "Jantan", 2: "Betina", 3: "Campuran"}
MATURITY = {0: "?", 1: "Kecil", 2: "Sedang", 3: "Besar", 4: "S.Besar"}
FUR = {0: "?", 1: "Pendek", 2: "Sedang", 3: "Panjang"}
YN = {1: "Ya", 2: "Belum", 3: "Tidak tahu"}
HEALTH = {0: "?", 1: "Sehat", 2: "Minor", 3: "Serius"}


def rate_table(df, col, labels=None, top=None):
    g = df.groupby(col).agg(n=("y", "size"), rate=("y", "mean"))
    g["rate"] = (g["rate"] * 100).round(1)
    if top:
        g = g.sort_values("n", ascending=False).head(top)
    if labels:
        g.index = [labels.get(i, i) for i in g.index]
    return g


def main() -> None:
    df = pd.read_csv(RAW / "train" / "train.csv")
    df["y"] = (df["AdoptionSpeed"] >= 3).astype(int)
    print(f"n={len(df)}  base rate long-stay={df['y'].mean():.1%}\n")

    print("=== 2A1 LAJU LONG-STAY PER GRUP ===")
    for col, lab in [("Type", TYPE), ("Gender", GENDER), ("MaturitySize", MATURITY),
                     ("FurLength", FUR), ("Health", HEALTH)]:
        print(f"\n-- {col} --")
        print(rate_table(df, col, lab).to_string())

    print("\n=== 2A2 OUTLIER & BINNING ===")
    print("Age quantiles:\n", df["Age"].quantile([0, .25, .5, .75, .9, .95, .99, 1]).round(1).to_string())
    print(f"Age==0: {(df.Age == 0).sum()} | Age>60: {(df.Age > 60).sum()} | Age>120: {(df.Age > 120).sum()}")
    bins = [-1, 0, 1, 3, 6, 12, 24, 60, 120, 10**9]
    labels = ["0", "1", "2-3", "4-6", "7-12", "13-24", "25-60", "61-120", ">120"]
    df["AgeBin"] = pd.cut(df["Age"], bins=bins, labels=labels)
    print(rate_table(df, "AgeBin").to_string())
    print(f"\nFee: ==0 {(df.Fee == 0).mean():.1%} | 1-100 {df.Fee.between(1, 100).mean():.1%} | >100 {(df.Fee > 100).mean():.1%}")
    print("Fee teratas:", df["Fee"].value_counts().head(5).to_dict())
    for c in ["Quantity", "PhotoAmt", "VideoAmt"]:
        print(f"\n{c}: {df[c].value_counts().sort_index().head(8).to_dict()}  (maks={df[c].max()})")

    print("\n=== 2A3 MISSING & KODE 0 ===")
    miss = df.isna().sum()
    print(miss[miss > 0].to_string())
    for c in ["MaturitySize", "FurLength", "Health"]:
        print(f"{c}==0 (tidak diketahui): {(df[c] == 0).sum()} ({(df[c] == 0).mean():.1%})")

    print("\n=== 2A4 STATE & BREED ===")
    try:
        st = pd.read_csv(RAW / "StateLabels.csv")
        df = df.merge(st, left_on="State", right_on="StateID", how="left")
        name_col = [c for c in st.columns if "Name" in c][0]
        print(rate_table(df, name_col, top=16).to_string())
    except Exception as e:  # noqa: BLE001
        print("StateLabels gagal:", e)
    br = pd.read_csv(RAW / "BreedLabels.csv")
    df = df.merge(br, left_on="Breed1", right_on="BreedID", how="left", suffixes=("", "_b"))
    bcol = [c for c in br.columns if "BreedName" in c][0]
    print("\nBreed1 terbanyak:")
    print(rate_table(df, bcol, top=15).to_string())
    breed_counts = df["Breed1"].value_counts()
    print(f"\nBreed1 unik={breed_counts.size}; <50 listing: {(breed_counts < 50).sum()} breed "
          f"({df['Breed1'].isin(breed_counts[breed_counts < 50].index).mean():.1%} baris)")

    print("\n=== 2B1 SINYAL KESEHATAN ===")
    for col in ["Vaccinated", "Dewormed", "Sterilized"]:
        print(f"\n-- {col} --")
        print(rate_table(df, col, YN).to_string())

    print("\n=== 2B2 KORELASI NUMERIK vs TARGET BINER ===")
    df["DescLen"] = df["Description"].fillna("").str.len()
    for c in ["Age", "Fee", "PhotoAmt", "VideoAmt", "Quantity", "DescLen"]:
        print(f"{c}: r={df[[c, 'y']].corr().iloc[0, 1]:+.3f}")

    print("\n=== 2B3 BEBAN RESCUER (deskriptif saja) ===")
    rc = df["RescuerID"].value_counts()
    print(rc.describe().round(1).to_string())
    print(f"Top10 rescuer: {rc.head(10).sum()} listing ({rc.head(10).sum() / len(df):.1%})")
    df["RescuerCount"] = df["RescuerID"].map(rc)
    df["RCBin"] = pd.cut(df["RescuerCount"], bins=[0, 1, 2, 5, 10, 10**9],
                          labels=["1", "2", "3-5", "6-10", ">10"])
    print(rate_table(df, "RCBin").to_string())


if __name__ == "__main__":
    main()
