# PawPledge — Project Overview (Quick Reference)

Created to prevent team confusion. Consolidates structure, roles, APIs, and rules in one place.

---

## 📁 Structure Summary

| Directory | Purpose | Key Files |
|-----------|---------|-----------|
| `backend/` | FastAPI server (port 8000) | `app/main.py` — all endpoints |
| `frontend/` | React + Vite (port 5173) | `src/App.jsx`, `.env.example` |
| `docs/` | Single source of truth | 7 rules + PRD + roadmap + TODO + money flow |
| `scripts/` | Utility scripts | `extract_data.py`, `check_data.py` |
| `notebooks/` | EDA & modelling | `01_eda.py`, `02_eda_lanjutan.py` |
| `models/` | Artefaks (git-ignored) | `model.pkl`, `model_meta.json` |
| `data/raw/` | Raw CSV (git-ignored) | 15 files dari ZIP Kaggle |
| `.github/` | Issue/PR templates | `task.md`, `pull_request_template.md` |

---

## 👥 Peran per Hari

| Owner | Issues | Fokus Utama |
|-------|--------|-------------|
| **Muhammad (BE)** | #12, 4B1–4B4 | `/predict`, ledger, deploy |
| **Cheva (FE)** | #11, 4F1–4F5 | Lokal `/health`, form UI |
| **Fiandra (MD)** | #8, #9, #10 | Pipeline, LightGBM, notebook e2e |
| **Admin (semua)** | #3 | Accept rules + form tim Kaggle sebelum 21 Feb 2027 |

---

## 🔑 Kontrak API (FINAL)

| Endpoint | Method | Respons |
|----------|--------|---------|
| `/health` | GET | Status + model_loaded |
| `/meta/options` | GET | Enum label frontend (SATU-SATUNYA) |
| `/predict` | POST | Skor + label + reason codes (503 s.d. Fase 3) |
| `/sponsor` | POST | Sponsor simulasi + idempotensi + rate-limit |
| `/sponsors` | GET | Daftar sponsor per pet_id |

Skema: `PetProfile` = dictionary resmi Kaggle (24 kolom).

---

## 📌 Aturan Penting (tidak boleh dilanggar)

1. **Tidak ada data mentah/foto** di repo / bisa diunduh dari demo
2. **Tidak scraping** PetFinder.my live
3. **Setelah accept rules** → masing-masing download ZIP Kaggle, ekstraksi lewat `scripts/extract_data.py`
4. **Perubahan fitur** hanya lewat Issue + PR mengubah `features.py` + notebook + metadata bersamaan
5. **Semua temuan** catat di 3 tempat: Loom + DAILY_LOG + GitHub (format 4 baris)
6. **Demo hanyalah simulasi** — label "Simulasi" di UI, tidak ada payout nyata
7. **Tidak ada secret/API key** di kode/notebook/writeup
8. **Notebook publik** harus dilampirkan ke writeup setelah deadline

---

## ▶️ Cara Jalankan Lokal

### Backend
```powershell
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
# Uji: curl http://127.0.0.1:8000/health
```

### Frontend
```powershell
cd frontend
copy .env.example .env  # Isi: VITE_API_BASE_URL=http://localhost:8000
npm install
npm run dev
# Buka http://localhost:5173
```

### Modelling
```powershell
cd notebooks
python 01_eda.py      # EDA awal
python 02_eda_lanjutan.py  # EDA lanjutan + feature analysis
# Latih model → export models/model.pkl + models/model_meta.json
```

---

## 📅 Ritual Mingguan (Jumat sore)

1. Nilai diri rubric 0–4 per kategori (DS30/Impact30/UX20/Cost10/Writeup-Video10)
2. Tes demo incognito + input baru acak
3. Perbarui biaya per 1.000 user
4. Review memori pending Loom, `forget` usang
5. Baca FAQ/discussion Kaggle untuk rules baru
6. Export memori ke `LOOM_EXPORT.md` dan commit

---

## 📝 Protokol Harian (Setiap Malam)

Sebelum tidur, centang 3 item:

- [ ] **1 perkembangan terverifikasi** (bukti: metrik/screenshot/output run)
- [ ] **1 temuan** (dicatat 3 tempat: Loom + DAILY_LOG + GitHub, format 4 baris)
- [ ] **1 Issue untuk besok** (sudah tertulis di DAILY_LOG)

---

*Ringkasan dari: docs/PRD.md, docs/ROADMAP.md, docs/MONEY_FLOW.md, docs/EDA_FASE2.md, docs/HANDOFF_MODEL.md, docs/DAILY_LOG.md, docs/rules/ (7 file).*