# Format catatan baca (satu berkas per rujukan: `<kunci>.md`)

Kunci: `penulispertamaTahunKatapertamajudul`, huruf kecil tanpa spasi (contoh `eldele2021attention`).

```markdown
# <kunci>

- **Rujukan (gaya IEEE):** A. Penulis, B. Penulis, ..., "Judul," *Venue*, vol. X, no. Y, hlm. a–b, Tahun, doi: ...
- **DOI:** ... | **Crossref:** cocok / tidak cocok (judul, tahun, venue, halaman yang dikembalikan Crossref)
- **Akses yang dibaca:** PMC / arXiv / penerbit (akses terbuka) / PDF lokal; URL atau jalur berkas
- **Status:** [B] dibaca dari sumber asli | [A] abstrak/metadata saja | KELUARKAN (alasan)
- **Data dan protokol:** himpunan data (SC-20/SC-78/SHHS/...), jumlah subjek, *trimming*, jumlah *fold*, per subjek atau per *epoch*
- **Masukan:** kanal/sinyal, representasi (1D mentah/spektrogram/fitur)
- **Arsitektur:** ringkas; jumlah parameter bila dilaporkan
- **Ketimpangan kelas:** cara penanganan
- **Hasil (dengan lokasi):** ACC / MF1 / κ / F1-N1 per himpunan data, masing-masing dengan "Tabel N" atau "hlm. N"; tandai bila angka adalah uji ulang model lain
- **Klaim yang dapat dipakai makalah:** parafrase singkat + lokasi (tabel/halaman/bagian). Kutipan langsung paling banyak satu, < 15 kata
- **Perbedaan dengan dokumen kelompok:** angka/klaim di CATATAN, tabel *research gap*, proposal, UTS, atau draf Overleaf yang tidak sesuai sumber
- **BibTeX:**
  ```bibtex
  @article{kunci, author={...}, title={...}, journal={...}, year={...}, volume={...}, number={...}, pages={...}, doi={...}}
  ```
```
