# 06 — Data & Keamanan

## Data
- Data kompetisi hanya hidup lokal di `data/raw/` dan **tidak pernah** ter-commit (sudah di-`.gitignore`; ZIP ikut terlarang).
- Demo publik hanya memakai **subset kecil** data dengan kredit PetFinder.my; data mentah/foto tidak boleh bisa diunduh pengunjung.
- Perangkat turunan yang boleh terbit: model weights, tabel lookup kecil (breed/color/state), dan reason codes agregat — selama data mentah tidak ikut tersebar.
- Data sintetis (profil/ledger demo) wajib dapat dibedakan dari data asli dan dilabeli sebagai contoh/simulasi di UI.

## Secret & kredensial
- Tidak ada API key/password/token di kode, notebook, maupun writeup. Pakai environment variable lokal (`.env`, di-ignore).
- Ingat: notebook privat yang **dilampirkan** ke Writeup menjadi publik otomatis setelah deadline.
- Demo publik tanpa API berbayar (Ollama hanya lokal/offline; jalur publik deterministik + fallback template) — tidak ada biaya tak terkendali yang bisa diserang publik.

## Pembayaran
- Seluruh checkout adalah **simulasi berlabel jelas** di UI. Tidak ada kartu asli, tidak ada klaim payout nyata.
- Angka tier RM adalah nominal demo (docs/MONEY_FLOW.md), bukan harga klinik.

## Scraping
- Dilarang keras scraping/crawling/query ke website/API live PetFinder.my dalam bentuk apa pun.
