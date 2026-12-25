"""Ekstrak HANYA file CSV dari petfinder-ai-fur-good.zip ke data/raw/.

Data tidak ikut Git (aturan lomba melarang redistribusi data mentah),
jadi setiap anggota tim mengunduh ZIP sendiri dari Kaggle, menaruhnya
di root project, lalu menjalankan:

    python scripts/extract_data.py
    python scripts/check_data.py

Foto (.jpg/.json, ~170 ribu file) sengaja TIDAK diekstrak di tahap ini.
"""
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
ZIP_PATH = ROOT / "petfinder-ai-fur-good.zip"
DEST = ROOT / "data" / "raw"


def main() -> None:
    if not ZIP_PATH.exists():
        raise SystemExit(
            f"ZIP tidak ditemukan: {ZIP_PATH}\n"
            "Unduh dari halaman Data kompetisi (setelah accept rules):\n"
            "https://www.kaggle.com/competitions/petfinder-ai-fur-good/data\n"
            "lalu taruh di root project dengan nama petfinder-ai-fur-good.zip"
        )
    count = 0
    with ZipFile(ZIP_PATH) as zf:
        for info in zf.infolist():
            if info.filename.lower().endswith(".csv"):
                target = DEST / info.filename
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(zf.read(info.filename))
                count += 1
    print(f"Selesai: {count} file CSV diekstrak ke data/raw/")
    print("Verifikasi dengan: python scripts/check_data.py")


if __name__ == "__main__":
    main()
