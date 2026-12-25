# PawPledge — Ekspor Memori Loom (jembatan antar-mesin)

Graph Loom tersimpan **lokal per mesin** di `.loom/loom.rl` dan tidak ikut Git.
File ini adalah salinan terbaca-manusia dari memori Loom di mesin backend owner,
supaya anggota tim lain (frontend/modelling) bisa membaca dan mengimpornya ke Loom lokalnya.

## Cara teman membaca graph dengan jelas

1. Clone repo ini, buka folder project di OpenCode/Loom kamu sampai indexing selesai.
   Graph kode & dokumen (simbol, import, relasi file↔dokumen) terbangun otomatis dari isi repo.
2. Uji dengan prompt ke AI kamu, misalnya:
   - "Pakai `loom.ask`: apa target model utama PawPledge dan cara validasinya? Sertakan bukti file."
   - "Pakai `loom.context` key `backend/app/main.py` dengan impact=true: file apa saja yang bergantung padanya?"
   - "Pakai `loom.search` documents=true query `freeze fitur v1`: dokumen apa yang membahasnya?"
3. Untuk memori di bawah ini: minta AI kamu menyimpan ulang isinya dengan `loom.remember`
   (teks apa adanya, confidence sama) — atau cukup baca file ini sebagai pengetahuan proyek.
   Jangan menyalin file `.loom/loom.rl` antar-mesin sebagai mekanisme rutin: biner lokal,
   rawan konflik versi, dan akan tertimpa begitu masing-masing menulis memori sendiri.
4. Sinkronisasi rutin = **repo**: temuan baru wajib masuk 3 tempat (Loom lokal masing-masing,
   dokumen/log ini, GitHub) sesuai `docs/rules/03-cara-kerja-harian.md`.
   File ekspor ini diperbarui minimal tiap gate mingguan.

## Memori terekspor (15, per 25 Des 2026)

| Tanggal (UTC) | Confidence | Memori |
|---|---|---|
| 2026-12-25T13:25:36 | 0.95 | EDA PawPledge: P(AdoptionSpeed>=3)=49,7% pada 14.993 listing, 84,5% Fee=RM0, 5.595 rescuer unik, missing hanya Name/Description. Target: biner long-stay risk, GroupKFold per RescuerID. |
| 2026-12-25T13:25:36 | 0.90 | Keputusan produk: sponsor mikro ke hewan berisiko lama teradopsi; LightGBM menggerakkan prioritas + reason codes + tier RM; checkout simulasi. Target Main Track + Budget Deployment. |
| 2026-12-25T13:25:37 | 0.90 | Flag foto Pawpularity korelasi nyaris nol (|r|<=0,024) — hanya checklist kesiapan foto, bukan klaim utama. |
| 2026-12-25T13:25:37 | 0.95 | Rules kritis: entry/merger 21 Feb 2027, final 28 Feb 2027 23:59 UTC, demo online selama penjurian, anti-scraping, lisensi eksternal wajib komersial (NC dilarang), data mentah tidak disebar, notebook terlampir jadi publik otomatis, pemenang lisensi open-source. |
| 2026-12-25T13:25:37 | 0.95 | Target submit internal 23 Feb 2027. Rubrik DS30/Impact30/UX20/Cost10/Writeup-Video10; saring video ke Top 100. |
| 2026-12-25T13:25:37 | 0.80 | Ollama opsional lapisan narasi dari reason codes (lokal/offline/cache); demo publik template deterministik US$0 + fallback. Model inti LightGBM tabular. |
| 2026-12-25T13:33:10 | 0.95 | Arsitektur DIPISAH: backend FastAPI `backend/` serve `POST /predict`; frontend React+Vite `frontend/` tidak menghitung skor sendiri. Streamlit dicabut. |
| 2026-12-25T13:36:11 | 0.95 | Fase 1 SELESAI: money flow final `docs/MONEY_FLOW.md` (tier RM5/15/30, simulasi berlabel, fee demo 0%); reason codes v1 care-gap + model menyusul; PetProfile = enum resmi Kaggle, `GET /meta/options` sumber tunggal. |
| 2026-12-25T13:40:51 | 0.95 | Konstitusi di `docs/rules/`: kebenaran = Kaggle Rules > folder rules > PRD/MONEY_FLOW > Loom > obrolan. Perubahan via Issue+PR. |
| 2026-12-25T13:44:08 | 0.90 | EDA Fase 2: umur sinyal terkuat (1 bln 37% → 7–24 bln 62,7%), anjing 53,7% vs kucing 45,1%; vaksin/steril=Ya justru lebih tinggi (dugaan confounding umur); Fee/PhotoAmt/VideoAmt/DescLen r~0. |
| 2026-12-25T13:44:08 | 0.95 | Freeze fitur v1: Age clip120, Fee log1p+flag0, Quantity, PhotoAmt, VideoAmt; one-hot kategorikal+State/Color; Breed <50 fold-latih → OTHER; rescuer_listing_count fold-local. Keluar: Name, Description, PetID, RescuerID mentah. |
| 2026-12-25T13:44:08 | 0.90 | Rescuer 1-listing 58,6% long-stay vs >10 listing 46,0%; top10 rescuer = 12,7% listing (maks 459). |
| 2026-12-25T13:45:23 | 0.95 | Aturan temuan: TIDAK ADA TEMUAN LISAN — wajib Loom + dokumen/log + GitHub, format 4 baris (temuan, bukti, implikasi, confidence). |
| 2026-12-25T13:47:43 | 0.90 | Tim 3 orang: Backend Muhammad Fisabilillah, Frontend teman, Modelling orang ketiga berlatar robotika pegang Fase 3 (Issue #8–#10). |
| 2026-12-25T13:49:34 | 0.95 | Frontend owner = Cheva Satrio (@chevasatrio), sudah Collaborator. Job pertama: Issue #11 onboarding. |
