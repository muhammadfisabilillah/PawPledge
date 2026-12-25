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

## Aturan temuan: TIDAK ADA TEMUAN LISAN

Temuan hanya dianggap ada bila **tercatat di tiga tempat yang bisa dibaca ulang partner tanpa bertanya ke penulis**:

1. **Loom** — `loom.remember` dengan angka/bukti, tertaut file (`about`), confidence jujur. Ini ingatan mesinnya.
2. **Dokumen/log di repo** — baris di `docs/DAILY_LOG.md` hari itu, dan bila temuan mengubah rencana: di dokumen terkait (PRD, EDA_FASE2, MONEY_FLOW).
3. **GitHub** — komentar di Issue terkait dan/atau isi commit yang ter-push hari yang sama, supaya teman melihatnya tanpa membuka laptop penulis.

Format satu temuan (4 baris, jangan lebih):

```
Temuan: <klaim satu kalimat>
Bukti: <angka/output run + file/script>
Implikasi: <keputusan/aksi berikutnya>
Confidence: <0,0–1,0> (bila disimpan ke Loom)
```

Contoh buruk: "umur berpengaruh." Contoh benar: "Long-stay naik dari 37,0% (1 bln) ke 62,7% (7–24 bln) — bukti: rate_table AgeBin di `notebooks/02_eda_lanjutan.py`; implikiasi: Age numerik dipertahankan + clip 120 di fitur v1."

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
Nilai diri dengan rubric 0–4; tes demo incognito + input baru; perbarui hitungan biaya/1.000 user; review memori pending Loom; **ekspor memori Loom terbaru ke `docs/LOOM_EXPORT.md` dan commit** (graph Loom lokal per mesin — jembatan resminya file itu); cek FAQ/discussion Kaggle untuk rules baru.
