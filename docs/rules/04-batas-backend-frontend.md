# 04 — Batas Backend & Frontend

## Kepemilikan
| Area | Penanggung jawab |
|---|---|
| `backend/` (FastAPI, model serving, pipeline training) | **Backend owner: Muhammad Fisabilillah** |
| `frontend/` (React + Vite) | **Frontend owner: teman tim** |
| `notebooks/` (EDA/modelling Kaggle) | Backend owner, direview frontend owner |
| `docs/` | Bersama — perubahan aturan via PR (folder ini) |

## Kontrak tunggal (tidak boleh dilanggar)
- Frontend **hanya** memanggil backend: `POST /predict` (profil → `{risk_score, risk_label, reason_codes, reason_labels, sponsor_tier_rm, sponsor_need}`) dan `GET /meta/options`.
- **Frontend dilarang menghitung/meramal skor sendiri** — termasuk meniru logika tier di JS. Tier & reason codes selalu dari backend, supaya demo selalu sama dengan notebook.
- Skema `PetProfile` di `backend/app/main.py` adalah kebenaran tunggal; seluruh field & enum mengikuti dictionary resmi Kaggle Adoption Prediction.
- Dropdown frontend wajib mengambil label dari `GET /meta/options`. Dilarang membuat salinan daftar enum di kode frontend (sumber drift).
- Pipeline encoding backend **harus identik** dengan notebook Kaggle. Satu perubahan encoding = satu PR yang mengubah notebook + backend bersamaan, direview berdua.

## Perilaku buruk yang dilarang
- Menaruh angka skor/tier hardcoded di frontend sebagai "hasil model".
- Mengirim field hasil rekayasa frontend yang tidak ada di skema `PetProfile`.
- Mengubah bentuk response API tanpa persetujuan backend owner (breaking change = koordinasi via Issue).

## Artefak model
Model hasil training disimpan sebagai `models/model.pkl` (di-ignore git, dibuat ulang dari notebook/pipeline).
Backend membaca path itu; bila belum ada, `/predict` membalas **503** — dibiarkan begitu, bukan diakali angka palsu.
