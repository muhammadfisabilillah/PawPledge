# 02 — Aturan Lomba yang Mengikat Pengerjaan

Ringkasan operasional. Versi lengkap & tercentang ada di `docs/RULES_CHECKLIST.md` (baca itu sebelum tiap submission).
Sumber resmi: Kaggle `petfinder-ai-fur-good` (Overview/Rules/Data), FAQ discussion/772118, petfinder.my/AIFurGood.

## Garis keras (pelanggaran = tidak eligible / poin hilang besar)

1. Entry & team-merger terakhir **21 Feb 2027**; final submission **28 Feb 2027 23:59 UTC**; demo online terus selama penjurian s.d. pengumuman (±30 Apr 2027).
2. Tim maks 5, **1 submission/tim**, dibentuk **di Kaggle** — bukan hanya di GitHub.
3. **Dilarang scraping/query** website/API live PetFinder.my. Hanya dataset historis Kaggle yang boleh.
4. Fundraising **murni digital**; pembayaran simulasi/sandbox, diberi label jujur di UI.
5. App **wajib** digerakkan ML/data science yang bisa diuji juri dengan input baru; app tanpa itu tidak dinilai.
6. Data eksternal/pretrained **wajib lisensi komersial** (CC0/CC BY/MIT/Apache). CC BY-NC / academic-only dilarang.
7. **Data mentah/foto PetFinder tidak boleh disebar/diunduh publik** dari repo maupun demo. Kredit PetFinder.my. Subset secukupnya untuk demo.
8. Notebook/dataset **privat yang dilampirkan** ke Writeup menjadi publik otomatis setelah deadline — jangan pernah taruh secret di dalamnya.
9. Demo yang butuh kredensial juri: notebook kredensial **terpisah** (tidak dilampirkan), share ke Mongrel Jedi & Martyna Plomecka sebagai collaborator.
10. GenAI/coding assistant boleh; tim wajib bisa menjelaskan seluruh kode secara akurat.
11. Bila menang: kode MIT/Apache-2.0, dokumentasi CC BY 4.0; training+inference code, weights (bila model sendiri), dan deskripsi environment wajib diserahkan agar PetFinder bisa menjalankan/melatih-ulang tanpa framework privat.

## Rubric (semua keputusan harian menunjuk ke sini)

Screening video → Top 100 → DS & Modeling 30% · Impact & Viability 30% · Functionality & UX 20% · Operating Cost & Margin 10% · Writeup & Demo Video 10%.
