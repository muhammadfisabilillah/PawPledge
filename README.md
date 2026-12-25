# PawPledge

Proyek hackathon **PetFinder.my - AI Fur Good** (Kaggle): sistem *digital fundraising* berbasis data science/ML yang membantu shelter & rescuer hewan menggalang dana secara online dan berkelanjutan.

## Status

Setup awal (25 Des 2026): struktur project, data lokal, stack Python siap, PRD v0.1 & roadmap selesai. Berikutnya: finalisasi ide & money flow (Fase 1) — lihat `docs/ROADMAP.md`.

## Dokumen kerja tim

- `docs/rules/` — **konstitusi pengerjaan**: aturan lomba, ritme harian+Loom, batas backend/frontend, git/issue/PR, keamanan data, kriteria selesai. Urutan kebenaran: rules Kaggle > folder ini > PRD/money-flow > Loom > obrolan.

- `docs/PRD.md` — rencana produk: masalah, fitur, spesifikasi ML, biaya
- `docs/MONEY_FLOW.md` — FASE 1 FINAL: alur uang, tier sponsor RM, reason codes, batas simulasi
- `docs/ROADMAP.md` — fase pengerjaan s.d. submit internal 23 Feb 2027
- `docs/RULES_CHECKLIST.md` — checklist rules lomba agar tidak ada yang terlewat
- `docs/DAILY_LOG.md` — sistem kerja harian (Loom = ingatan tim) + log perkembangan & temuan
- Job dilempar lewat **GitHub Issues** (template di `.github/ISSUE_TEMPLATE/task.md`)

## Setup (untuk tim)

Prasyarat: Python 3.12+ dan akun Kaggle.

1. Clone repo ini, lalu masuk folder project.
2. Install dependency:

   ```powershell
   pip install -r requirements.txt
   ```

3. Siapkan data **secara lokal** (jangan di-commit — sudah di-ignore `.gitignore`):
   - Download `petfinder-ai-fur-good.zip` dari halaman Data kompetisi Kaggle (setelah menyetujui rules):  
     https://www.kaggle.com/competitions/petfinder-ai-fur-good/data
   - Taruh ZIP di root project (jangan di-commit), lalu ekstrak CSV-nya (foto tidak di-ekstrak di tahap ini):

     ```powershell
     python scripts/extract_data.py
     ```

4. Verifikasi data terbaca:

   ```powershell
   python scripts/check_data.py
   ```

5. (Opsional, untuk Loom) Graph & memori tidak ikut Git — bangun milikmu sendiri dari repo:

   ```powershell
   loom setup
   ```

   Lalu baca `docs/LOOM_EXPORT.md` (ekspor memori tim) dan minta AI-mu menyimpannya dengan `loom.remember` agar graph lokalmu berisi memori yang sama. Ingestion kode/dokumen terjadi otomatis dari isi repo.

## Struktur

```
backend/      # API Python (FastAPI) yang me-serve model
frontend/     # web React + Vite yang memanggil backend
data/raw/     # data kompetisi lokal (TIDAK di-commit)
models/       # artefak model hasil training (TIDAK di-commit)
notebooks/    # notebook EDA/modelling untuk submission Kaggle
outputs/      # hasil analisis (TIDAK di-commit)
scripts/      # skrip utilitas (cek data, training, dsb.)
src/pawpledge/  # kode inti
```

## Aturan data penting

- Data mentah PetFinder **tidak boleh disebar/di-upload ke repo publik** atau ditawarkan untuk diunduh.
- Di demo cukup pakai subset data seperlunya dengan kredit ke PetFinder.my.
- Pembayaran di demo bersifat sandbox/simulasI.

## Stack

Backend: Python 3.12 · FastAPI · LightGBM · scikit-learn — Frontend: React + Vite — Notebook: pandas · NumPy · Matplotlib
