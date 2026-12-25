# PawPledge — Money Flow, Tier Sponsor & Reason Codes (Fase 1, FINAL)

Diputuskan 25 Des 2026. Dokumen ini adalah jawaban tunggal untuk Fase 1:
siapa membayar, untuk apa, bagaimana uang sampai ke rescuer, dan apa yang disimulasikan.
Bila dokumen lain bertentangan dengan halaman ini, halaman ini yang menang.

## 1. Pelaku

| Pelaku | Peran |
|---|---|
| **Donor/sponsor** | Orang yang membayar tier sponsor untuk satu hewan tertentu |
| **Rescuer/shelter** | Pemilik profil hewan; menerima dana untuk kebutuhan hewan tsb |
| **PetFinder.my** | Platform tempat sistem hidup/terintegrasi; di demo, payout nyata di luar cakupan (lihat §4) |

## 2. Alur uang (langkah demi langkah)

1. Rescuer membuat profil hewan → backend menghitung **skor risiko long-stay** + **tier rekomendasi** dari kebutuhan yang belum terpenuhi.
2. Donor melihat kartu hewan: foto, skor risiko, reason codes, dan pilihan tier.
3. Donor memilih tier → **checkout simulasi** (tombol bayar demo, tanpa kartu asli).
4. Sistem mencatat sponsor di ledger demo: `{pet, tier_RM, need, status}` dan menandai kebutuhan hewan itu terbiayai.
5. Rescuer "menerima" dana simulasi untuk item kebutuhan spesifik (makanan/vaksin/perawatan) — bukan uang tunai bebas.
6. Rescuer memposting update progres → sponsor menerima update (jalur Community Engagement).
7. Hewan yang kebutuhannya terbiayai turun prioritasnya di antrean sponsor; hewan risiko-tinggi lain naik.

Alur ringkas: **Profil hewan → Skor model → Tier sponsor → Checkout simulasi → Dana terikat kebutuhan → Update ke sponsor.**

## 3. Tier sponsor (final)

| Tier | Untuk (simulasi demo) | Kapan direkomendasikan |
|---|---|---|
| **RM5** | Makanan & kebersihan dasar ±7 hari | Kebutuhan darurat tidak ada; profil dasar terpenuhi |
| **RM15** | Vaksinasi **atau** deworming (salah satu yang belum terpenuhi) | `vaccinated != 1` atau `dewormed != 1` |
| **RM30** | Paket perawatan lanjutan (kontrol/sterilisasi via rescuer-vet) | `health >= 2` (cedera minor/serius) |

Aturan rekomendasi deterministik di backend (`recommend_tier`): cek health dulu (RM30), lalu gap vaksin/deworm (RM15), selain itu RM5.
Angka RM adalah **nominal simulasi demo**, bukan klaim harga klinik nyata — tulis apa adanya di UI ("simulasi").

## 4. Batas simulasi (wajib jujur di UI & writeup)

- Tidak ada pembayaran nyata, kartu, atau payout bank di demo. Semua transaksi dicap **"Simulasi"**.
- PawPledge demo **tidak memotong fee** (0%). Integrasi payout nyata (provider bayar + PetFinder) adalah pekerjaan produksi di luar scope lomba; money flow di atas menunjukkan titik integrasinya.
- Pengaman anti-abuse versi demo: batas nominal per sesi, klik bayar ganda dicegah (tombol disable + idempotensi di ledger), rate-limit di backend. Fraud check provider pembayaran = luar scope demo, disebutkan sebagai limitasi.

## 5. Reason codes v1 (final)

Ditampilkan ke donor dalam Bahasa Melayu (label UI), maksimal 4 per hewan, urutan = prioritas pesan.

**A. Care-gap (deterministik dari profil, selalu tersedia termasuk sebelum model jadi):**

| Kode | Kondisi | Label donor |
|---|---|---|
| `BELUM_VAKSIN` | vaccinated = 2 | "Belum divaksin" |
| `BELUM_DEWORM` | dewormed = 2 | "Belum diberi ubat cacing" |
| `BELUM_STERIL` | sterilized = 2 | "Belum dimandulkan" |
| `STATUS_TIDAK_PASTI` | vaksin/deworm/steril = 3 | "Status kesihatan tidak pasti — perlu pemeriksaan" |
| `CEDERA_MINOR` | health = 2 | "Ada cedera minor" |
| `CEDERA_SERIUS` | health = 3 | "Cedera serius — perlu rawatan" |
| `FEE_NOL` | fee = 0 | "Tiada yuran adopsi — sponsor anda adalah sumber dana utama" |
| `FOTO_SEDIKIT` | photo_amt <= 1 | "Foto profil sangat sedikit" |
| `USIA_LANJUT` | age_months >= 36 | "Hewan senior" |

**B. Model (Fase 3–4):** Skor risiko ikut menentukan label Rendah/Sedang/Tinggi; faktor pendorong teratas dari model ditambahkan sebagai reason code setelah pipeline explainability selesai. Care-gap di atas **tidak** diganti model — keduanya ditampilkan berurutan: risiko model dulu, lalu care-gap.

> Catatan ejaan kode: `FOTO_SEDIKIT` (huruf ASCII), label donor Bahasa Melayu.

## 6. Kontrak data

Satu-satunya skema input hewan adalah `PetProfile` di backend (`backend/app/main.py`),
enum-nya identik dengan dictionary resmi Kaggle Adoption Prediction.
Frontend mengambil pilihan dropdown dari `GET /meta/options`. Dilarang membuat daftar enum versi kedua di frontend.
