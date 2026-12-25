# PawPledge — PRD (Product Requirements Document)

**Lomba:** PetFinder.my – AI Fur Good (Kaggle) · **Deadline final:** 28 Feb 2027, 23:59 UTC
**Target kategori:** Main Track + Budget Deployment Award (sekunder: Community Engagement)
**Status:** v0.1 — 25 Des 2026 (setelah EDA awal)

---

## 1. Masalah

- Tombol *Donate Now* generik jarang memicu donasi yang konsisten; donasi tidak menentu membuat shelter kesulitan membayar makanan & perawatan hewan.
- Hewan yang paling lama menunggu adopsi adalah yang paling tidak terlihat — padahal mereka paling butuh dana.
- 84,5% listing di dataset starter memiliki fee adopsi RM0 → adopsi saja bukan sumber dana yang bisa diandalkan.

## 2. Bukti data (EDA awal, `notebooks/01_eda.py`)

| Temuan | Angka |
|---|---|
| Profil hewan berlabel (Adoption Prediction train) | 14.993 × 24 kolom |
| Risiko lama teradopsi, P(AdoptionSpeed ≥ 3) | **49,7%** |
| AdoptionSpeed = 4 (paling lambat) | 28,0% |
| Fee = RM0 | 84,5% (median fee RM0, maks RM3.000) |
| Rescuer unik | 5.595 |
| Missing values | hanya Name (1.265) & Description (13) |
| Korelasi flag foto Pawpularity vs skor | nyaris 0 (|r| ≤ 0,024) |

Kesimpulan: **model inti = prediksi risiko lama-tunggu dari data tabular** (sinyalnya nyata). Model foto dari 12 flag biner lemah → foto hanya fitur pendukung (checklist kesiapan foto), bukan klaim utama.

## 3. Produk: PawPledge

> Sistem sponsor mikro yang mengarahkan dana donor ke hewan yang **paling berisiko lama menunggu & paling membutuhkan**, dengan alasan yang bisa dijelaskan modelnya.

### Alur nilai (money flow)

1. **Rescuer/shelter** membuat profil hewan (atau sistem memakai listing yang ada).
2. **Model menghitung** skor risiko +identified kebutuhan (gap vaksinasi/deworm/sterilisasi, kondisi kesehatan, fee RM0, beban rescuer).
3. **Donor/sponsor** melihat kartu hewan: foto, skor urgensi, *reason codes* (faktor terpenting), dan paket sponsor mikro (simulasi) — mis. RM5 (makanan), RM15 (vaksin/deworm), RM30 (perawatan).
4. Dana simulasi mengalir ke rescuer untuk hewan tersebut; sponsor mendapat update progres (simulasi/terverifikasi).
5. Setiap sponsor terpenuhi membuat hewan terlihat lagi → engagement berulang.

### Pengguna

| Persona | Kebutuhan | Fitur utama |
|---|---|---|
| Donor/sponsor individual | Tahu hewan mana yang paling membutuhkan & dampak dananya | Kartu sponsor, reason codes, paket mikro, update progres |
| Rescuer/shelter | Dana stabil tanpa biaya alat | Profil hewan, skor prioritas, daftar kebutuhan terbiayai |
| PetFinder.my (platform) | Biaya jalan nyaris nol, anti-abuse | Model classical ML, cache skor, guardrail anti-bot |

## 4. Fitur (MVP)

### Fungsional

- **FR1 — Skor risiko live:** form input profil hewan baru → prediksi P(AdoptionSpeed ≥ 3) + label risiko (Rendah/Sedang/Tinggi). Juri wajib bisa mengetes input baru.
- **FR2 — Reason codes:** faktor pendorong skor tertinggi dari model (mis. via SHAP/permutation sederhana) ditampilkan dalam bahasa manusia.
- **FR3 — Paket sponsor:** 3 tier mikro terikat kebutuhan nyata; klik → checkout **simulasi** (sandbox) dengan ringkasan "uang pergi ke siapa untuk apa".
- **FR4 — Dashboard prioritas rescuer:** daftar hewan terurut skor, filter kebutuhan belum terbiayai.
- **FR5 — Update progres sponsor:** rescuer posting update singkat (simulasi) → sponsor menerima; dasar Community Engagement.
- **FR6 — Guardrail anti-abuse:** rate-limit demo, validasi input, flag transaksi anomali sederhana (babak MVP: aturan + dokumentasi; bukan klaim produksi penuh).
- **FR7 — Checklist foto:** saran perbaikan foto berbasis flag Pawpularity (diberi label jujur: sinyal lemah, dipakai sebagai panduan, bukan skor kebenaran).

### Di luar cakupan (v1)

- Payment gateway nyata, scraping PetFinder.my live, merchandise/logistik fisik (dilarang rules).
- Model foto deep-learning berat / rantai API LLM berbayar (melanggar semangat biaya rendah).
- Download data mentah/foto dataset oleh publik (dilarang rules).

## 5. Spesifikasi ML

- **Target utama:** biner `P(AdoptionSpeed >= 3)` ("long-stay risk"). Target kelas-5 (0–4) sebagai analisis pendukung bila waktu cukup.
- **Fitur v1 (BEKU, Fase 2 — detail di `docs/EDA_FASE2.md`):** numerik Age (clip 120), Fee (`log1p` + flag nol), Quantity, PhotoAmt, VideoAmt; kategorikal one-hot Type, Gender, MaturitySize, FurLength, Vaccinated, Dewormed, Sterilized, Health, Color1–3, State; Breed1/2 dikelompokkan `OTHER` bila <50 listing di fold latih; turunan `rescuer_listing_count` dihitung **di dalam fold** (anti-leakage). Dikeluarkan v1: Name, Description/teks, PetID, RescuerID mentah.
- **Validasi:** `GroupKFold` per `RescuerID` (anti-leakage: rescuer yang sama tidak boleh bocor antar train/test).
- **Baseline wajib:** mayoritas kelas + Logistic Regression. **Model utama:** LightGBM. Laporkan keduanya.
- **Metrik:** ROC-AUC, PR-AUC, F1, dan kalibrasi ringkas; **error analysis** per Type (anjing/kucing), Health, dan kelompok umur.
- **Kejujuran target:** AdoptionSpeed adalah proxy historis, bukan jaminan perilaku masa depan — tulis keterbatasan ini di writeup (poin Writeup).
- **Notebook Kaggle** = reproduksi penuh EDA→training→validasi ini, run end-to-end.
- **Inference:** model tabular CPU, milidetik per prediksi; skor untuk listing dikenal di-cache/precompute.

## 6. Biaya (syarat menang Budget Deployment)

- Hosting demo: frontend statis (GitHub Pages/Netlify/Vercel) + backend FastAPI tier gratis ≈ **US$0–5/bln**.
- Inferensi: LightGBM lokal, tanpa API berbayar ≈ **US$0 per 1.000 prediksi**.
- Bandingkan dengan ekspektasi dana terkelola per 1.000 user di writeup (hitung dari tier sponsor) → tunjukkan margin positif besar.
- Tanpa API berbayar = tanpa risiko runaway cost = tanpa perlu kredensial juri.

## 7. Non-functional & kepatuhan rules

- Tidak scraping/query PetFinder.my live; hanya dataset Kaggle + data sintetis terdokumentasi.
- Data eksternal (jika ada) wajib lisensi komersial (CC0/CC BY/MIT/Apache) — **tidak ada CC BY-NC**.
- Repo publik: tanpa data mentah, tanpa foto dataset untuk download; kredit PetFinder.my.
- Lisensi kode MIT (disiapkan sejak awal agar kewajiban pemenang otomatis terpenuhi).
- GenAI tools boleh dipakai; tim wajib bisa menjelaskan semua kode.

## 8. Pemetaan ke rubric juri

| Rubrik | Bobot | Kontribusi PawPledge |
|---|---|---|
| Data Science & Modeling | 30% | Target long-stay risk nyata, GroupKFold, baseline vs LightGBM, error analysis |
| Impact & Viability | 30% | Sponsor mikro terikat kebutuhan, alur uang jelas, guardrail anti-abuse |
| Functionality & UX | 20% | Input baru live, reason codes, checkout simulasi, edge-case aman |
| Operating Cost & Margin | 10% | US$0 inferensi, hosting gratis, hitungan per 1.000 user |
| Writeup & Demo Video | 10% | Cerita 3 menit: masalah → model → dampak → bukti |

## 8b. Arsitektur & stack (diputuskan 25 Des 2026)

Backend dan frontend **dipisahkan**:

```
frontend/ (React + Vite, JS)  --HTTP JSON-->  backend/ (FastAPI, Python)  -->  model LightGBM (models/model.pkl)
```

- Kontrak tunggal: `POST /predict` (profil hewan → skor + label + reason codes). Frontend tidak pernah menghitung skor sendiri.
- Pipeline encoding backend wajib sama persis dengan notebook Kaggle (sumber kebenaran modelling).
- Narasi LLM (Ollama) hanya lokal/offline; jalur publik deterministik agar biaya tetap ~US$0 dan demo tidak mati.

## 9. Risiko utama

| Risiko | Mitigasi |
|---|---|
| Leakage (rescuer sama di train & test) | GroupKFold per RescuerID sejak awal |
| Model terkesan "bolt-on" | Skor model menggerakkan urutan prioritas + paket sponsor (inti produk) |
| Demo mati saat penjurian | Hosting persisten + tes incognito berkala + submit lebih awal |
| Foto Pawpularity lemah | Jangan jual sebagai skor utama; posisikan sebagai checklist |
| Scope meledak berdua | Fase & decision gate di ROADMAP.md |
