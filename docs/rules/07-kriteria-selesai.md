# 07 — Kriteria Selesai (Definition of Done Global)

Sebuah job **belum selesai** walaupun "kodenya jalan di laptop saya" bila salah satu ranah berikut belum beres:

## Fungsional
- [ ] Hasil bisa direproduksi orang lain (perintah di README terkait / notebook run end-to-end)
- [ ] Bekerja pada input baru, bukan hanya data contoh (edge case tidak crash; input kosong/invalid ditolak rapi)

## Bukti & Loom
- [ ] Ada bukti terverifikasi: metrik tercetak, screenshot, atau output run — disebut di PR/Issue
- [ ] Temuan & keputusan disimpan ke Loom (`loom.remember`, tertaut file, confidence jujur)
- [ ] Setiap temuan terbaca ulang oleh partner **tanpa bertanya ke penulis**: ada di Loom + dokumen/log repo + GitHub (Issue/commit ter-push), dengan format 4 baris di `03-cara-kerja-harian.md` (klaim, bukti angka/file, implikasi, confidence) — temuan lisan tidak dihitung
- [ ] Entri `docs/DAILY_LOG.md` hari itu terisi (perkembangan + temuan + rencana besok)

## Kepatuhan (checklist anti-gagal — tempel di tiap PR)
- [ ] Tidak ada scraping/query PetFinder.my live
- [ ] Tidak ada data mentah/foto dataset di repo, dan tidak bisa diunduh dari demo
- [ ] Tidak ada data/model eksternal NC/akademik-saja; lisensi dicatat
- [ ] Tidak ada secret/API key di kode, notebook, writeup
- [ ] Model benar-benar menggerakkan produk (skor dari backend, bukan hardcoded)
- [ ] Biaya per 1.000 user terhitung dan masuk akal untuk kategori rubric terkait
- [ ] Sudah direview silang partner; tim bisa menjelaskan kode ini tanpa membuka catatan

## Selesai untuk harian
Satu hari dianggap selesai bila: **1 Issue terverifikasi + 1 temuan di Loom + 1 entri log + commit/PR ter-push + job besok sudah tertulis.**
