# PawPledge Backend (Python + FastAPI)

Serve model risiko long-stay ke frontend React.

## Jalan lokal

```powershell
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Cek `http://localhost:8000/health` dan docs interaktif di `http://localhost:8000/docs`.

## Kontrak

- `GET /health` — status backend + apakah `models/model.pkl` sudah ada.
- `POST /predict` — profil hewan (skema `PetProfile` di `app/main.py`) → `{risk_score, risk_label, reason_codes}`.
  Sampai Fase 3 selesai endpoint ini balas **503** (disengaja, bukan bug): model belum dilatih.
  Pipeline encoding wajib sama persis dengan notebook Kaggle — jangan buat versi kedua yang berbeda.
- `POST /sponsor` — catat sponsor **simulasi** ke ledger in-memory demo `{pet_id, tier_rm (5|15|30), need}`.
  Header `Idempotency-Key` mencegah klik ganda tercatat dobel; rate-limit 30 req/menit/IP (429 bila lewat).
- `GET /sponsors?pet_id=…` dan `GET /sponsors/{id}` — baca ledger simulasi. Hilang saat server restart (disengaja untuk demo; bukan DB produksi).

## Deploy (rencana)

Backend Python di hosting gratis yang menjalankan proses persisten (hindari free tier yang sleep terlalu lama saat penjurian; siapkan wake-up/keep-alive). Frontend statis terpisah — lihat `frontend/README.md`.
