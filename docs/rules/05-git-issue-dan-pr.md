# 05 — Git, Issue & PR

## Issue = lemparan job
- Satu job terverifikasi selesai = tepat satu Issue (template `.github/ISSUE_TEMPLATE/task.md`).
- Isi wajib: konteks (tautan PRD/roadmap/Loom) → tugas (checklist) → Definition of Done.
- Setiap Issue menyebut kategori rubric yang disasar & file yang disentuh. Di-assign ke owner areanya (backend/frontend).

## Branch & PR
- Kerja fitur di branch `feat/<singkat>` (mis. `feat/eda-lanjutan`, `feat/form-frontend`).
- PR wajib berisi `Closes #<nomor>` supaya merge menutup Issue otomatis.
- **Review silang berdua** sebelum merge — bukan formalitas: rules lomba mewajibkan tim bisa menjelaskan seluruh kode.
- Perubahan kontrak API, skema model, atau folder `docs/rules/` tidak boleh merge tanpa persetujuan owner area terkait.

## Commit & main
- Pesan commit singkat & menjelaskan hasil, bukan proses ("Tambah baseline GroupKFold: AUC 0,71" lebih baik daripada "update").
- `main` selalu dalam keadaan bisa didemo/dibaca. Push malam hari di close-out (ritme harian), bukan menimbun.
- Dokumentasi close-out (log harian) boleh commit langsung ke main oleh driver hari itu; hal lain lewat PR.

## Larangan
- Commit data mentah, `.zip`, artefak model besar, atau secret (cek `git status` sebelum commit).
- Force-push ke main.
