# Serah-Terima Modelling → Backend (kontrak artefak)

Agar Fiandra (modelling) dan backend-FastAPI tidak salah sambung saat Fase 3→4.
Dokumen ini mengikat Issue #8–#10 dan TODO 3.1/3.7/4B1.

## Yang diserahkan modelling owner

1. **`src/pawpledge/features.py`** — satu-satunya sumber transformasi fitur v1 (beku di `docs/EDA_FASE2.md`):
   - `fit_features(train_df) -> state` (state = mapping kategori, daftar breed lolos ambang 50, median bila perlu)
   - `transform_features(df, state) -> pd.DataFrame` dengan **urutan kolom tetap** yang sama persis saat train & serve
2. **`models/model.pkl`** — scikit-learn Pipeline (preprocessing bila ada menyatu di pipeline) yang punya `predict_proba`.
3. **Metadata** di `models/model_meta.json`: daftar kolom hasil transform, kelas positif (`classes_` berisi 1 untuk long-stay), versi fitur (`features_v1`), dan tanggal training.

## Yang dilakukan backend saat /predict

1. Load pickle + metadata sekali saat startup (bukan per request).
2. Ubah `PetProfile` → satu baris DataFrame kolom Kaggle asli (Type, Age, …) → `transform_features`.
3. `risk_score = predict_proba(...)[:, index_kelas_1]`; label awal: Rendah <0,4 · Sedang 0,4–0,6 · Tinggi >0,6
   (**ambang proposal** — modelling owner boleh mengusulkan ulang setelah melihat kalibrasi di Issue #9, disepakati di PR).
4. `reason_codes`: faktor penjelas dari model (method dari modelling — SHAP/permutation/importance)
   digabung **setelah** care-gap deterministik `care_gap_codes()` yang sudah ada di backend.
5. `sponsor_tier_rm` selalu dari `recommend_tier()` backend yang sudah ada — modelling tidak menghitung tier.

## Penjelasan (explainability) yang wajib disediakan modelling

Fungsi kecil (nama disepakati di Issue #8) yang menerima satu baris fitur matriks dan mengembalikan
daftar `(feature_name, contribution)` terurut dampak terbesar. Backend hanya menerjemahkannya menjadi
reason codes; backend **tidak** menebak rumus penjelasan sendiri.

## Aturan main

- Perubahan skema fitur / urutan kolom = perubahan kontrak: harus lewat PR yang mengubah
  `features.py` + notebook + metadata bersamaan, direview backend owner.
- `model.pkl` tidak di-commit ke Git (artefak besar, di-ignore). Notebook Kaggle adalah sumber reproduksinya.
- Backend tidak membaca `train.csv` saat serving. Data latih hanya hidup di pipeline training/notebook.
