# PawPledge — Rules Checklist (AI Fur Good)

Sumber resmi (dicek 25 Des 2026): Kaggle Overview/Rules/Data halaman kompetisi,
discussion FAQ (772118), petfinder.my/AIFurGood. Halaman kompetisi adalah acuan tertinggi bila ada perbedaan.

## Tanggal penting (23:59 UTC)

- [ ] **21 Feb 2027** — accept rules + entry & team-merger deadline terakhir (06:59 WIB keesokan hari)
- [ ] **28 Feb 2027** — final submission: Writeup, notebook, link demo (1 Mar 2027, 06:59 WIB)
- [ ] **30 Apr 2027** — pengumuman pemenang (bisa bergeser ke Mei); demo wajib online terus sampai penilaian selesai

## Kelayakan & tim

- [ ] Akun Kaggle terdaftar; usia 18+ / usia dewasa setempat, **atau** 13–17 dengan consent orang tua/wali (form Kaggle consent-minors) — hadiah tunai minor diurus wali
- [ ] Bukan residen Crimea/DNR/LNR/Kuba/Iran/Korea Utara, bukan pihak kena sanksi AS
- [ ] Tim maks 5 orang; **1 submission per tim**; merge tim sebelum 21 Feb 2027 dilakukan leader
- [ ] Masuk tim **di Kaggle** (kerja sama di GitHub saja tidak cukup)

## Yang wajib disubmit (1 Writeup, maks 1.500 kata)

- [ ] Media Gallery: cover image, screenshot produk, video YouTube ≤3 menit
- [ ] Kaggle Notebook publik yang run end-to-end (EDA → model → validasi)
- [ ] Link live demo yang bisa dites juri dengan input baru + repo GitHub publik bila kode di luar notebook
- [ ] Isi writeup: siapa membayar & alur uang ke PetFinder/shelter/rescuer, bagian pembayaran yang disimulasi, validasi model, estimasi biaya hosting+inferensi per 1.000 user vs dana terkumpul
- [ ] Draft yang belum disubmit tidak dinilai; boleh edit/resubmit sampai deadline

## Larangan & batasan (pelanggaran = tidak eligible)

- [ ] Dilarang scraping/crawling/query ke website/API live PetFinder.my (dataset historis Kaggle yang boleh)
- [ ] Fundraising murni digital — tidak ada merchandise fisik, warehousing, atau delivery
- [ ] Pembayaran cukup sandbox/simulasI; tidak wajib (dan tidak boleh mengandalkan) transaksi nyata
- [ ] App tanpa data science/ML tidak dinilai

## Data & lisensi

- [ ] Dataset starter opsional; data eksternal/sintetis boleh, sebutkan asal & cara pakainya dengan jelas
- [ ] Data/model eksternal wajib berlisensi komersial (CC0, CC BY, MIT, Apache-2.0); **CC BY-NC / academic-only terlarang**
- [ ] Jangan tawarkan data mentah/foto PetFinder untuk download publik; fitur download foto (jika ada) batasi untuk juri atau pakai foto publik/sintetis di versi publik
- [ ] Model weights & tabel turunan (breed/color/state, kosakata) boleh dipublikasikan per klarifikasi host — asal data mentah tidak ikut tersebar; beri kredit PetFinder.my
- [ ] Pakai subset data secukupnya di demo

## Keamanan submission

- [ ] Tidak ada API key/password/kredensial privat di Writeup maupun notebook terlampir
- [ ] Notebook/dataset privat yang **dilampirkan** ke Writeup menjadi publik otomatis setelah deadline
- [ ] Bila demo butuh login juri: notebook kredensial privat **terpisah** (tidak dilampirkan), share sebagai collaborator ke Mongrel Jedi (`andykoh`) & Martyna Plomecka (`martynaplomecka`), link-nya taruh di writeup
- [ ] Demo publik direkomendasikan + rate-limit/cap biaya; biaya demo adalah tanggung jawab tim
- [ ] GenAI/coding assistant boleh dipakai; solusi harus bisa dijelaskan tim secara akurat (dokumentasikan pemakaian bila diminta)

## Penilaian & hadiah

- [ ] Penjurian: saring video → Top 100 → rubric 0–4 × bobot: DS & Modeling 30%, Impact & Viability 30%, UX 20%, Operating Cost 10%, Writeup & Video 10%
- [ ] Main Track $35.000 (20k/10k/5k) + 3 Category Awards @ $5.000 (Budget Deployment, Community Engagement, Premium Feature); entry otomatis eligible semua kategori; bisa menang Main + Category sekaligus

## Bila menang (siapkan sejak awal)

- [ ] Kode dilisensikan open-source (MIT/Apache-2.0; dokumentasi CC BY 4.0) tanpa batas komersial
- [ ] Serahkan training + inference code, deskripsi environment & resource yang dibutuhkan
- [ ] Model hasil training sendiri: sertakan weights + dokumentasi jelas sehingga PetFinder bisa menjalankan, memelihara, fine-tune, atau melatih ulang tanpa framework privat / tanpa melatih ulang base model besar
