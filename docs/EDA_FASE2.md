# PawPledge — Ringkasan EDA Fase 2 (2A + 2B) & Freeze Fitur v1

Sumber: `notebooks/02_eda_lanjutan.py` pada train.csv Kaggle (n=14.993, base-rate long-stay P(AdoptionSpeed≥3) = 49,7%).
Target: biner `y = 1` bila AdoptionSpeed ≥ 3 (31–90 hari / >100 hari).

## Temuan kunci

**Deskriptif (2A)**
- Anjing 53,7% long-stay vs kucing 45,1%. Betina 52,2%, jantan 45,4%.
- **Umur adalah sinyal terkuat yang masuk akal:** 1 bulan 37,0% → 7–24 bulan ±62,7%; >120 bulan 80,8% (n kecil). Bayi cepat teradopsi, hewan remaja yang menunggu.
- Bulu panjang 35,6% vs pendek 52,1%; ukuran sedang 51,8% vs kecil 44,2%.
- State tertinggi: Pulau Pinang 59,0%, Perak 61,4% (n kecil — hati-hati overfit).
- Mixed Breed (n=5.927) 57,6% vs Persian/Shih Tzu/Poodle ±32,6%.
- Outlier: Age maks 255 (hanya 26 baris >120), Fee 84,5% = RM0 (selanjutnya RM50/100/200), VideoAmt 96% nol.

**Sinyal kesehatan berlawanan intuisi (2B) — kemungkinan confounding umur**
- Sterilized=Ya 64,9% vs Belum 43,7%; Vaccinated=Ya 56,2% vs Belum 43,3%. Hewan yang sudah divaksin/steril cenderung lebih tua → lebih lama menunggu. **Jangan simpulkan vaksin/steril “menyebabkan” lama adopsi**; model multivariat + error analysis Fase 3 yang menilai.
- Health serius 73,5% (n=34, kecil) dan minor 55,9% vs sehat 49,5% — arah sesuai harapan.

**Hampir tanpa sinyal marginal:** Fee (r=−0,006), PhotoAmt (r≈0,000), VideoAmt (+0,003), panjang deskripsi (−0,002). PhotoAmt nol menantang asumsi “foto lebih banyak = lebih cepat” pada level agregat.

**Rescuer (2B3, deskriptif):** 5.595 rescuer, median 1 listing, maks 459. Rescuer sekali-listing: 58,6% long-stay; rescuer >10 listing: 46,0%. Calon fitur `rescuer_listing_count` — **wajib dihitung di dalam fold latih saja** (anti-leakage).

## Freeze fitur v1 (gate Fase 2 — TIDAK berubah tanpa Issue+PR)

| Kelompok | Fitur | Perlakuan v1 |
|---|---|---|
| Numerik | Age, Fee, Quantity, PhotoAmt, VideoAmt | Age clip maks 120; Fee pakai `log1p` + flag `fee_is_zero`; lainnya apa adanya |
| Kategorikal one-hot | Type, Gender, MaturitySize, FurLength, Vaccinated, Dewormed, Sterilized, Health, Color1–3, State | Apa adanya (kode 0 = tidak diketahui dipertahankan sebagai kategori) |
| Breed | Breed1, Breed2 | Breed dengan <50 listing (di fold latih) → `OTHER`, lalu one-hot |
| Turunan | `rescuer_listing_count` | Agregat RescuerID **fold-local** (hitung di latih, terapkan di uji) |
| **Dikeluarkan v1** | Name, Description (teks), PetID, RescuerID mentah | Description dibekukan untuk v2; ID tidak pernah jadi fitur |

Catatan: tidak ada missing pada kolom numerik/kategorikal v1 selain Name/Description yang dikeluarkan — pipeline v1 praktis tanpa imputasi kolom fitur.
