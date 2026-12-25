# PawPledge — Sistem Harian & Log Perkembangan

Aturan utama lomba ini: **tidak ada hari tanpa perkembangan terverifikasi dan tanpa temuan tercatat.** "Perkembangan" = artefak jadi (kode jalan, metrik terukur, layar demo, halaman dokumen). "Temuan" = angka/kesalahan/keputusan + alasan, sekecil apa pun — termasuk hasil negatif ("cara X tidak bekerja karena…").

## Ritme harian (Loom sebagai ingatan tim)

### Pagi — recall & pilih job (±15 menit)
1. `loom.search`: panggil temuan kemarin ("apa yang sudah terbukti/gagal?") — jangan ulangi kesalahan yang sama.
2. `loom.ask`: tanyakan konteks proyek bila perlu (dibalas dengan bukti berkutip).
3. `git status` + `gh issue list`: pilih **tepat 1 Issue** untuk hari ini, assign ke driver hari itu. Partner = reviewer.

### Siang — build block (kerja utama)
- Kerjakan hanya Issue itu di branch `feat/<singkat>`.
- Setiap klaim harus dibuktikan dengan run: metrik, screenshot, atau output terminal.
- Temuan di tengah jalan langsung dicatat (jangan menunggu malam).

### Malam — close-out (wajib, ±15 menit)
1. Tulis entri hari ini di log bawah (template di bawah).
2. `loom.remember` setiap temuan/keputusan penting, tempel ke file terkait, confidence jujur (0–1). Ini yang membuat Loom makin pintar esok harinya.
3. Commit + push (atau buka PR dengan `Closes #<issue>`); partner mereview silang.
4. Tulis job besok (1 Issue berikutnya) — besok tinggal eksekusi.

### Tool Loom per momen

| Momen | Tool | Fungsi |
|---|---|---|
| Pagi | `loom.search` / `loom.ask` | Recall temuan & keputusan proyek berbukti |
| Sebelum refactor file penting | `loom.context` (impact=true) | Lihat file yang bergantung padanya |
| Sepanjang hari | `loom.remember` | Simpan temuan/keputusan tertaut ke file |
| Audit keputusan | `loom.history` | Jejak keputusan per file/topik |
| Temuan usang/salah | `loom.forget` | Sembunyikan dari retrieval (riwayat tetap ada) |

## Prinsip menang (dari rubric juri)

1. **Mundur dari rubric:** setiap kerja hari ini harus bisa menunjuk kategori poinnya (DS 30 / Impact 30 / UX 20 / Cost 10 / Writeup-Video 10).
2. **Satu pekerjaan inti ML saja:** long-stay risk, divalidasi `GroupKFold` per RescuerID, baseline selalu dilaporkan. Fitur lain adalah pendukung.
3. **Uang harus punya jalur nyata:** siapa bayar, nominal kebutuhan apa, sampai ke rescuer bagaimana — checkout simulasi tetap harus terasa asli.
4. **Biaya nyaris nol:** model tabular + cache; Ollama hanya lokal/offline dengan fallback template. Ini tiket Budget Deployment.
5. **Video adalah gerbang Top 100:** rekam demo kasar tiap akhir fase (Fase 3 ke atas), jangan tunggu sempurna di akhir.
6. **Writeup ditulis bertahap** sejak Fase 3 — temuan terbaik dari log harian + Loom adalah bahan bakunya.
7. **Scope dibekukan** setelah Fase 4; setelah itu hanya perbaikan berdasarkan dry-run rubric.

## Gate mingguan (setiap Jumat / akhir fase)

- [ ] Nilai produk sendiri dengan rubric 0–4 per kategori; kategori <3 masuk antrean job pertama minggu berikut
- [ ] Tes demo dari incognito + input baru acak (persis seperti juri)
- [ ] Perbarui hitungan biaya per 1.000 user
- [ ] Review memori pending Loom; `forget` yang usang
- [ ] Intip diskusi Kaggle untuk FAQ/aturan baru — PawPledge tidak boleh kaget rules

## Template entri harian

```markdown
## YYYY-MM-DD — Fase X
- Fokus hari ini (Issue #…): …
- Perkembangan terverifikasi (bukti: metrik/screenshot/file): …
- Temuan (angka/kesalahan/keputusan + alasan): …
- Disimpan ke Loom: memory id … (confidence …)
- Kendala & rencana besok (Issue #…): …
- Skor rubric mandiri hari ini: DS …/ Impact …/ UX …/ Cost …/ Video …
```

---

## Log

## 2026-12-25 — Fase 0→1 (setup & perancangan)
- Fokus: fondasi repo, data, PRD, roadmap, rules checklist, template issue.
- Bukti: CSV terverifikasi (Adoption train 14.993×24; Pawpularity train 9.912×14); stack jalan (LightGBM 4.7, Streamlit 1.69); commit `fcbeafb` ter-push; Issues #1–#4 terbuka.
- Temuan: P(long-stay ≥3) = 49,7%; Fee RM0 = 84,5%; flag foto Pawpularity korelasi ~0 → keputusan: model inti tabular, foto hanya checklist. Ollama belum terinstall; RAM 15 GB cukup model kecil, tapi demo publik tetap template-deterministik.
- Loom: 6 memori awal ditanam & terverifikasi via `loom.search` (EDA, keputusan produk, rules kritis, target submit internal 23 Feb 2027, posisi Ollama).
- Keputusan arsitektur: backend/frontend **dipisahkan** — FastAPI (Python) di `backend/` + React/Vite di `frontend/`; skeleton terverifikasi (frontend build sukses, backend `/health` OK, `/predict` 503 sesuai rencana pra-Fase 3). Streamlit dicabut.
- **Fase 1 SELESAI clear (dimajukan dari 26–28 Des):** `docs/MONEY_FLOW.md` final — tier RM5/RM15/RM30 + aturan rekomendasi deterministik, reason codes v1 (care-gap + model menyusul), batas simulasi jujur. Peran dikunci: backend = Muhammad Fisabilillah, frontend = teman tim. Issues #1 & #2 ditutup; tersisa administratif Issue #3 (tim Kaggle).
- **Fase 2 SELESAI (dimajukan):** `notebooks/02_eda_lanjutan.py` + `docs/EDA_FASE2.md`. Temuan: sinyal umur dominan (37%→62,7%), vaksin/steril "Ya" justru long-stay lebih tinggi (dugaan confounding umur), PhotoAmt/Fee korelasi ~0, rescuer 1-listing 58,6% long-stay. Fitur v1 dibekukan (gate 2C) — Issues #5/#6/#7 ditutup.
- **Tim teridentifikasi:** frontend owner = Cheva Satrio (@chevasatrio, sudah Collaborator); modelling owner = Fiandralazuart (@Fiandralazuart, latar robotika, sudah Collaborator) — Issue #8 di-assign ke dia.
- **Backend (kerjaan kita, paralel):** ledger sponsor simulasi selesai — `POST /sponsor` (tier 5/15/30, Idempotency-Key anti dobel, rate-limit 30/menit/IP) + `GET /sponsors`. Terverifikasi jalan: create→replay ID sama, list filter=1, tier 999→422.
- Besok: Issue #3 (tim Kaggle, administratif bertiga) + Fase 3.1–3.3 (modul fitur bersama, GroupKFold, baseline).
- Skor rubric mandiri: DS — (belum modelling) / Impact — / UX — / Cost 3 (rencana US$0) / Video —.
