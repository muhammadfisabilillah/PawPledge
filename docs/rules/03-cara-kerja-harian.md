# 03 — Cara Kerja Harian (sinkron Loom)

Aturan inti roadmap: **tidak ada hari tanpa 1 perkembangan terverifikasi + 1 temuan tercatat.**

## Pagi (recall, ±15 menit)
1. `loom.search` temuan terakhir → jangan ulangi eksperimen/kesalahan yang sudah tercatat.
2. `loom.ask` untuk pertanyaan konteks proyek; jawabannya harus berbukti (sitasi memori/file).
3. `git status` + `gh issue list` → pilih **tepat 1 Issue**, assign driver hari itu; partner = reviewer.
4. Mulai coding hanya setelah job hari itu disepakati.

## Siang (build)
- Kerjakan hanya Issue terpilih di branch `feat/<singkat>`.
- Setiap klaim dibuktikan run: metrik, screenshot, atau output terminal.
- Temuan di tengah jalan dicatat saat itu juga (jangan menunggu malam).

## Malam (close-out, wajib ±15 menit)
1. Entri hari itu di `docs/DAILY_LOG.md` (template ada di file itu).
2. `loom.remember` setiap temuan/keputusan: tempel ke file terkait (`about`), confidence jujur 0–1.
3. Commit + push / buka PR (`Closes #<issue>`); reviewer silang berdua.
4. Tulis Issue untuk besok.

## Protokol Loom
| Momen | Tool |
|---|---|
| Recall pagi | `loom.search`, `loom.ask` |
| Sebelum refactor file penting | `loom.context` dengan impact=true |
| Temuan/keputusan baru | `loom.remember` (wajib, malam hari) |
| Audit jejak keputusan | `loom.history` |
| Memori usang/salah | `loom.forget` (append-only; riwayat tetap) |

Memori Loom **tidak** menggantikan folder ini: bila temuan mengubah aturan, ubah foldernya via PR dulu (lihat README folder), lalu simpan memori barunya.

## Gate mingguan
Nilai diri dengan rubric 0–4; tes demo incognito + input baru; perbarui hitungan biaya/1.000 user; review memori pending Loom; cek FAQ/discussion Kaggle untuk rules baru.
