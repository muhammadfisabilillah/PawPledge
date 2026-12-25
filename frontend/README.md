# PawPledge Frontend (React + Vite)

## Jalan lokal

```powershell
cd frontend
npm install
npm run dev
```

Buka `http://localhost:5173`. Saat dev, Vite mem-proxy `/api` ke backend FastAPI di `http://localhost:8000` (jalankan backend dulu — lihat `../backend/README.md`).

Untuk deploy, set `VITE_API_BASE_URL` ke URL backend produksi, lalu `npm run build` dan host folder `dist/` di hosting statis gratis (GitHub Pages/Netlify/Vercel).

## Konvensi

- Semua skor **wajib** dari backend (`POST /predict`) — frontend tidak menghitung risiko sendiri.
- Sampai model Fase 3 jadi, backend membalas 503 dan UI menampilkannya apa adanya.
