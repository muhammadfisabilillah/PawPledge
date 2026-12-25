# PawPledge — Folder Aturan Pengerjaan

Folder ini adalah **konstitusi kerja tim PawPledge**: aturan statis yang disepakati agar pengerjaan
selaras setiap hari, oleh manusia maupun AI. Temuan dinamis (angka, hasil eksperimen, keputusan harian)
tidak tinggal di sini — itu tugas **Loom MCP** + log di `docs/DAILY_LOG.md`.

## Urutan kebenaran (precedence) — bila ada konflik, yang menang adalah urutan teratas

1. **Official Competition Rules (Kaggle)** — halaman kompetisi adalah hukum tertinggi; ringkasannya `02-aturan-lomba.md`, checklist centangnya `docs/RULES_CHECKLIST.md`.
2. **Folder ini (`docs/rules/`)** — cara kita bekerja & batasan teknis yang disepakati.
3. **Dokumen produk** — `docs/PRD.md` & `docs/MONEY_FLOW.md` (Fase 1 final).
4. **Loom MCP** — memori temuan/keputusan bertanggal. Bila memori Loom bertentangan dengan folder ini, perbarui foldernya lewat PR, lalu `loom.forget` memori lama.
5. **Obrolan** — hanya tempat mengusulkan perubahan; tidak pernah menjadi kebenaran terakhir.

## Isi folder

| File | Isi |
|---|---|
| `02-aturan-lomba.md` | Aturan resmi lomba yang mengikat pengerjaan (ringkasan + rujukan checklist) |
| `03-cara-kerja-harian.md` | Ritme harian: pagi recall Loom, siang build, malam close-out |
| `04-batas-backend-frontend.md` | Siapa pegang apa; kontrak API tunggal; larangan skor di frontend |
| `05-git-issue-dan-pr.md` | Branch, Issue, PR, commit, review silang |
| `06-data-keamanan-947.md` | Data mentah, secret, pembayaran simulasi, notebook publik |
| `07-kriteria-selesai.md` | Definition of Done global + checklist anti-gagal tiap PR |

## Cara mengubah aturan

Usulkan lewat **GitHub Issue** → bahas berdua → PR yang mengubah file di folder ini →
merge = aturan baru berlaku sejak commit itu. Setelah merge, catat keputusan ke Loom
(`loom.remember` dengan `about` ke file aturan yang berubah) agar AI sesi berikutnya patuh.
