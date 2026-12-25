# PawPledge — Roadmap Pengerjaan

**Deadline resmi:** 28 Feb 2027, 23:59 UTC (= 1 Mar 2027, 06:59 WIB)
**Target submit internal:** 23 Feb 2027 (buffer ±5 hari)
**Tim:** 3 orang — backend dipegang Muhammad Fisabilillah, frontend oleh teman tim, modelling oleh orang ketiga (latar belakang robotika, terbiasa melatih model).

| Peran | Nama | GitHub |
|---|---|---|
| Backend | Muhammad Fisabilillah | @muhammadfisabilillah |
| Frontend | Cheva Satrio | @chevasatrio |
| Modelling & Notebook | Fiandralazuart | @Fiandralazuart |

Aturan main berdua: setiap job = 1 GitHub Issue (template di `.github/ISSUE_TEMPLATE/task.md`), dikerjakan di branch `feat/<singkat>`, selesai lewat Pull Request berisi `Closes #<nomor>`. Saling mereview silang (kewajiban rules: tim harus bisa menjelaskan seluruh kode).

---

## Fase 0 — Fondasi ✅ (25 Des 2026)

- [x] Repo, struktur folder, `.gitignore` (data mentah & ZIP tidak ter-commit)
- [x] CSV diekstrak lokal ke `data/raw/`, stack Python terverifikasi jalan
- [x] EDA awal (`notebooks/01_eda.py`): P(long-stay) 49,7%, fee RM0 84,5%
- [x] PRD v0.1 + roadmap ini
- [ ] **Berdua:** accept competition rules + bentuk tim yang sama di Kaggle (sebelum 21 Feb 2027)
- [ ] Commit + push setup awal; tambahkan teman sebagai collaborator GitHub
- [ ] Buat GitHub Issues Fase 1–3 dan assign

## Fase 1 — Kunci ide & money flow ✅ SELESAI 25 Des 2026 (dimajukan)

*Decision gate lolos: ide dikunci di `docs/MONEY_FLOW.md`, tidak berubah setelah ini kecuali ada bukti kuat.*

- [x] Finalkan persona & 1 halaman alur uang — `docs/MONEY_FLOW.md` §1–2 (Issue #1)
- [x] Finalkan daftar reason codes v1 — `docs/MONEY_FLOW.md` §5 + `CARE_GAP_LABELS` di backend (Issue #2)
- [x] Tetapkan tier sponsor mikro RM5/RM15/RM30 + aturan rekomendasinya (Issue #2)
- [x] Kontrak backend FINAL: `PetProfile` = dictionary resmi Kaggle + `GET /meta/options` (backend/app/main.py)
- [x] Cek silang tiap butir ke `docs/RULES_CHECKLIST.md` (simulasi jujur, tanpa data mentah, tanpa scraping)
- [ ] Sisa administratif (di luar dokumen): berdua accept rules + tim Kaggle — Issue #3, sebelum 21 Feb 2027

## Fase 2 — EDA penuh ✅ SELESAI 25 Des 2026 (dimajukan)

> Pecahan job terperinci ada di `docs/TODO.md` bagian Fase 2; ringkasan temuan & daftar fitur beku di `docs/EDA_FASE2.md`.

- [x] 2A EDA distribusi & kualitas data (Issue #5) — `notebooks/02_eda_lanjutan.py`
- [x] 2B Sinyal & fitur turunan, termasuk rencana anti-leakage rescuer (Issue #6)
- [x] 2C Freeze fitur v1 + encoding (Issue #7) — gate lolos, lihat `docs/EDA_FASE2.md`

## Fase 3 — Modelling v1 + Notebook Kaggle (5–11 Jan)

- [ ] Issue: pipeline training (GroupKFold per RescuerID) — baseline mayoritas + Logistic Regression
- [ ] Issue: LightGBM + tuning ringan; bandingkan semua baseline dalam 1 tabel metrik
- [ ] Issue: error analysis (per Type, Health, kelompok umur) + kalibrasi
- [ ] Issue: notebook Kaggle v1 run end-to-end; draft writeup dimulai (bukan di akhir)

## Fase 4 — Produk MVP (12–25 Jan)

- [ ] Issue: backend FastAPI `POST /predict` (skor + reason codes dari model notebook, FR1–FR2)
- [ ] Issue: frontend React — form input hewan baru → tampil skor, label risiko, reason codes (FR1–FR2)
- [ ] Issue: reason codes di UI (FR2) + kartu sponsor & tier (FR3, checkout simulasi)
- [ ] Issue: dashboard prioritas rescuer (FR4) + update progres sederhana (FR5)
- [ ] Issue: guardrail anti-abuse dasar: validasi input, rate-limit demo, flag anomali (FR6)
- [ ] Issue: checklist foto Pawpularity berlabel jujur (FR7, opsional bila waktu)
- [ ] Issue: komponen biaya — hitung hosting+inferensi per 1.000 user vs potensi dana

## Fase 5 — Polish & submission pack (26 Jan–15 Feb)

- [ ] Issue: deploy demo persisten; tes dari incognito + jaringan lain + input baru acak
- [ ] Issue: notebook final bersih (tanpa secret, tanpa data mentah untuk download)
- [ ] Issue: writeup ≤1.500 kata (masalah, metode, validasi, biaya, limitasi, money flow)
- [ ] Issue: skrip video → rekam walkthrough YouTube ≤3 menit (fokus kejelasan, bukan efek)
- [ ] Issue: cover image + screenshot; repo publik bersih + `LICENSE` MIT + README final
- [ ] Issue: dry-run penilaian — nilai produk sendiri dengan rubric 0–4 per kategori, perbaiki yang <3

## Fase 6 — Buffer, submit, jaga demo (16–23 Feb internal → 28 Feb resmi)

- [ ] Submit Writeup internal **23 Feb 2027** (sebelumnya boleh, boleh edit sampai deadline)
- [ ] Pastikan 4 lampiran lengkap: Media Gallery, Notebook publik, Project Link, Writeup
- [ ] Demo dijaga online & dihosting stabil **sepanjang penjurian s.d. 30 Apr 2027**
- [ ] Siapkan paket kewajiban pemenang (just in case): training+inference code, deskripsi environment, weights model

---

## Checklist anti-gagal (tempel di setiap PR)

- [ ] Tidak ada scraping/query PetFinder.my live
- [ ] Tidak ada data mentah/foto dataset di repo atau bisa di-download dari demo
- [ ] Tidak ada data/model eksternal berlisensi NC/akademik-saja
- [ ] Tidak ada API key/password/secret di kode, notebook, atau writeup
- [ ] Model benar-benar menggerakkan produk (bukan tempelan)
- [ ] Demo bisa dites juri dengan input **baru**, bukan hanya data contoh
- [ ] Biaya per 1.000 user sudah dihitung dan masuk akal
