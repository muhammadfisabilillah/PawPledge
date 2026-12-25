# PawPledge — TODO Pengerjaan (terperinci)

Dokumen ini adalah pecahan operasional dari `docs/ROADMAP.md`.
**Aturan pakai:** kerjakan dari atas ke bawah mengikuti dependensi; centang hanya bila bukti di kolom "Selesai bila" sudah ada; setiap baris yang selesai menjadi GitHub Issue tersendiri saat fasenya dimulai.
Owner: **BE** = backend owner (Muhammad Fisabilillah) · **FE** = frontend owner (Cheva Satrio, @chevasatrio) · **MD** = modelling owner (Fiandralazuart, @Fiandralazuart) · **BD** = bertiga.

---

## Fase 2 — EDA lanjutan & freeze fitur v1  ✅ SELESAI 25 Des 2026

> Bukti: `notebooks/02_eda_lanjutan.py` (output 2A/2B) + `docs/EDA_FASE2.md` (ringkasan & freeze 2C). Issues #5, #6, #7 ditutup.

### 2A. EDA distribusi & kualitas data
| # | Todo | Owner | Selesai bila |
|---|---|---|---|
| 2A1 | Target: distribusi AdoptionSpeed & laju P(≥3) per Type (anjing/kucing), Gender, MaturitySize, FurLength | BE | Tabel angka ter-output script, temuan masuk Loom |
| 2A2 | Outlier & binning: Age (0, >60, >120 bulan), Fee (0 / 1–100 / >100 / maks 3000), Quantity, PhotoAmt, VideoAmt | BE | Ringkasan bin + keputusan winsorize/bucket tertulis |
| 2A3 | Missing & konsistensi: Name/Description, nilai 0 pada MaturitySize/FurLength/Health sebagai "tidak diketahui" | BE | Daftar kolom bermasalah + perlakuan v1 tertulis |
| 2A4 | State & Breed teratas: jumlah listing + laju long-stay per State, Breed1 terbanyak (top 15) | BE | Tabel top-N ter-output; kandidat grouping breed langka jelas |

### 2B. Sinyal & fitur turunan
| # | Todo | Owner | Selesai bila |
|---|---|---|---|
| 2B1 | Laju long-stay per Vaccinated, Dewormed, Sterilized, Health (uji hipotesis awal EDA) | BE | Tabel rate + catatan arah sinyal per kolom |
| 2B2 | Korelasi numerik vs target: Age, Fee, PhotoAmt, VideoAmt, Quantity, panjang Description | BE | Koefisien ter-output; fitur tanpa sinyal ditandai kandidat buang |
| 2B3 | Beban rescuer: distribusi listing per RescuerID (top rescuer berapa % listing) | BE | Statistik ter-output |
| 2B4 | Rencana anti-leakage fitur rescuer: hitung agregat rescuer **di dalam fold latih saja** saat modelling (bukan dari seluruh data) | BE | Rencana tertulis di `notebooks/02_eda_lanjutan.py` header/fase 3 |

### 2C. Freeze fitur v1 (decision gate Fase 2)
| # | Todo | Owner | Selesai bila |
|---|---|---|---|
| 2C1 | Finalkan daftar fitur v1 (masuk/tidak per kolom 24 kolom train) | BE | Tabel fitur v1 final di output 2C |
| 2C2 | Rencana encoding: one-hot kolom rendah kardinalitas; breed langka dikelompokkan; numerik apa adanya + flag missing | BE | Rencana tertulis, siap diterjemahkan jadi kode Fase 3 |
| 2C3 | Tulis ringkasan EDA Fase 2 (maks 1 halaman) ke `notebooks/` output + perbarui PRD §5 bila fitur berubah | BE | File ada; PRD sinkron; temuan kunci masuk Loom + DAILY_LOG |

**➜ Gate Fase 2:** daftar fitur v1 beku. Perubahan fitur setelah ini hanya lewat Issue + bukti.

---

## Fase 3 — Modelling v1 (setelah gate Fase 2)

| # | Todo | Owner | Depend on | Selesai bila |
|---|---|---|---|---|
| 3.1 | Modul fitur bersama `src/pawpledge/features.py` (encoding v1) dipakai notebook **dan** backend | MD+BE | 2C | Modul terpakai di kedua tempat, tanpa duplikasi |
| 3.2 | Pipeline + `GroupKFold` per RescuerID, target `P(AdoptionSpeed>=3)` | MD | 3.1 | Split QC: tidak ada RescuerID bocor antar fold |
| 3.3 | Baseline: kelas mayoritas + Logistic Regression | MD | 3.2 | Tabel metrik baseline ter-output |
| 3.4 | LightGBM + tuning ringan; bandingkan vs baseline dalam satu tabel (ROC-AUC, PR-AUC, F1) | MD | 3.3 | Tabel metrik final; model terbaik dipilih beralasan |
| 3.5 | Error analysis: per Type, Health, kelompok umur; kalibrasi ringkas | MD | 3.4 | Grafik/tabel error + temuan masuk Loom |
| 3.6 | Notebook Kaggle v1 run end-to-end (EDA → fitur → training → validasi → error) | MD | 3.4–3.5 | Re-run bersih tanpa error di Kaggle |
| 3.7 | Export artefak: `models/model.pkl` + metadata fitur/encoding | MD | 3.4 | Backend bisa load artefak (cek Fase 4.1) |

*MD = modelling owner (orang ketiga, latar robotika). Fitur v1 sudah beku di `docs/EDA_FASE2.md` — modelling owner tidak membuka ulang keputusan itu; keraguan soal fitur dibawa ke Issue, bukan diputuskan sendiri.*

## Fase 4 — Produk (setelah model v1 jalan)

**Backend (BE):**
| # | Todo | Selesai bila |
|---|---|---|
| 4B1 | Implementasi `POST /predict` nyata: load model, skor, label risiko, faktor model teratas digabung care-gap codes | Response sesuai kontrak `docs/MONEY_FLOW.md`, diuji input baru |
| 4B2 | Ledger sponsor simulasi: `POST /sponsor` catat `{pet, tier, need}` + penanda kebutuhan terbiayai; idempotensi klik ganda | ✅ SELESAI 25 Des: ledger in-memory + Idempotency-Key teruji (replay = ID sama); penanda "kebutuhan terbiayai" menunggu daftar hewan contoh Fase 4F4 |
| 4B3 | Guardrail: validasi ketat (enum), rate-limit demo, timeout ramah error | ◐ Parsial: validasi enum (422) + rate-limit `/sponsor` 30/mnt/IP sudah jalan; sisanya menyusul di 4B1 |
| 4B4 | Deploy backend persisten (gratis) + keep-alive | URL publik menjawab `/health` dari jaringan lain |

**Frontend (FE):**
| # | Todo | Depend on | Selesai bila |
|---|---|---|---|
| 4F1 | Form lengkap dari `GET /meta/options` (semua field PetProfile), loading & error state | 4B1 | Form terkirim, error 503/422 tampil manusiawi |
| 4F2 | Hasil: kartu risiko + reason labels + tier rekomendasi dari backend | 4B1 | Skor tampil dari API, bukan hitungan JS |
| 4F3 | Alur sponsor: pilih tier → checkout simulasi berlabel "Simulasi" → status terbiayai | 4B2 | Alur utuh bisa diklik sampai selesai |
| 4F4 | Daftar hewan contoh (subset terkurasi + kredit) & dashboard prioritas sederhana | 4F2 | Daftar tampil terurut urgensi |
| 4F5 | Deploy frontend statis gratis + set `VITE_API_BASE_URL` | 4B4 | URL publik bisa dibuka incognito |

## Fase 5 — Submission pack (26 Jan–15 Feb)
| # | Todo | Owner | Selesai bila |
|---|---|---|---|
| 5.1 | Notebook final bersih (tanpa secret, tanpa ajakan download data mentah) | BE | Re-run final hijau di Kaggle |
| 5.2 | Writeup ≤1.500 kata: masalah, money flow, metode, validasi+keterbatasan, biaya/1.000 user vs dana | BD | Draft ≤1.500 kata, semua angka cocok dengan notebook |
| 5.3 | Hitungan biaya final per 1.000 user (hosting+inferensi vs dana tier) | BE | Tabel biaya masuk writeup |
| 5.4 | Video YouTube ≤3 menit: masalah → input baru live → skor & alasan → sponsor simulasi → angka validasi & biaya | BD | Video terupload, ≤3:00, link masuk writeup |
| 5.5 | Cover + screenshot; README final; LICENSE MIT sudah ada | FE/BD | Media gallery lengkap |
| 5.6 | Dry-run rubric: nilai 0–4 per kategori, perbaiki yang <3 | BD | Lembar skor tim + daftar perbaikan |

## Fase 6 — Buffer & submit (16–23 Feb internal)
| # | Todo | Owner | Selesai bila |
|---|---|---|---|
| 6.1 | Submit Writeup internal (sebelum 23 Feb) | BD | Screenshot/status submitted ada |
| 6.2 | Tes akhir: incognito, jaringan lain, input baru acak, notebook re-run, semua tautan | BD | Semua hijau, dicatat di log |
| 6.3 | Jaga demo online s.d. pengumuman pemenang (±30 Apr 2027) | BE | `/health` dicek berkala |

---

## Administratif (paralel, bukan urutan fase)
- [ ] **BD:** accept rules + satu tim yang sama di Kaggle (Issue #3) — sebelum 21 Feb 2027, selesaikan minggu ini
- [ ] **FE:** username GitHub teman tim diisi ke `docs/ROADMAP.md` + jadi collaborator repo
