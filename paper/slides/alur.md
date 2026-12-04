# Alur cerita presentasi

Presentasi berdurasi 13 menit (rentang 10–15 menit), dibawakan 3 presenter, dan memakai 16 slide utama serta 8 slide cadangan.

Templat Canva yang dipakai adalah "Orange and Beige Minimalist Project Proposal Presentation" (`DAHcrWMLyvQ`, 10 halaman, 16:9). Presenter masih ditulis P1–P3 karena nama ditetapkan di Tahap 7.

## 1. Pesan utama

> Dengan evaluasi yang jujur (per subjek, tiga *seed*, dan uji statistik), CNN multi-cabang + Bi-LSTM setara dengan model terbitan. Satu-satunya komponen yang terbukti penting adalah konteks antar-*epoch*. Model juga bertahan di data dari perangkat lain, tetapi obat tidur menggeser kesalahannya dari REM ke N2.

Penonton diharapkan pulang membawa tiga hal:
1. **Cara mengevaluasi menentukan angka.** Pembagian acak per *epoch* menambah 10,2 poin palsu.
2. **Konteks waktu adalah kunci.** Tanpa Bi-LSTM, skor turun 2,34 poin, sedangkan *focal loss* tidak membantu.
3. **Uji eksternal mengungkap hal yang tidak terlihat di data latih**, yaitu pergeseran REM → N2 di bawah temazepam.

## 2. Busur cerita

| Babak | Slide | Pertanyaan penonton yang dijawab | Presenter | Waktu |
|---|---|---|---|---|
| Masalah | 1–4 | Mengapa perlu otomatis? Datanya apa? Apa yang belum diketahui? | P1 | 0:00–2:55 |
| Cara | 5–8 | Bagaimana data diolah, modelnya seperti apa, dan bagaimana menilainya dengan adil? | P1 → P2 | 2:55–6:35 |
| Hasil utama | 9–10 | Apakah model lebih baik? Di mana posisinya terhadap literatur? | P2 | 6:35–8:30 |
| Temuan | 11–14 | Apa yang penting? Seberapa menipu kebocoran? Bertahankah model di data lain? | P3 | 8:30–12:05 |
| Penutup | 15–16 | Jadi apa, apa batasnya, dan apa berikutnya? | P3 + semua | 12:05–13:00 |

Pertanyaan penelitian P1–P4 diperkenalkan di slide 4 dan dijawab berurutan:
- P1 di slide 9–10;
- P2 di slide 11;
- P3 di slide 12;
- P4 di slide 13–14.

Slide 15 merangkum keempat jawaban.

## 3. Pembagian presenter

| Presenter | Slide | Waktu | Bagian |
|---|---|---|---|
| P1 | 1–5 | 4:00 | Latar, data, pertanyaan, *pre-processing* |
| P2 | 6–10 | 4:30 | Model, protokol evaluasi, skala, hasil utama, literatur |
| P3 | 11–16 | 4:30 | Ablasi, kebocoran, uji eksternal, temazepam, penutup |

Kalimat transisi antarpresenter ada di `naskah_pembicara.md`.

## 4. Pemetaan ke tata letak templat

| Tata letak templat (halaman) | Dipakai untuk slide |
|---|---|
| 1 Judul besar | 1 |
| 2 *Overview*: judul, paragraf, gambar, butir 01/02 | 3 |
| 3 Tiga angka besar | 2, 8 (ditambah baris keempat) |
| 4 *Mission*: dua gambar dan teks | 6 |
| 5 *Problem area*: butir dan grafik | 5, 9, 11, 12, 13, 14 |
| 6 Tabel | 10, C1, C3, C4, C5, C6 (tabel dibangun ulang dari bentuk dan teks) |
| 7 *Roadmap* empat langkah | 4 |
| 8 *Portfolio*: tiga butir dan tiga gambar | 7, 15 |
| 10 *Contact* | 16 |
| 9 *Our experts* | tidak dipakai; halamannya masih di akhir desain Canva dan tidak diekspor |

Penyesuaian yang berlaku untuk semua slide:
- logo "Northline Group" diganti teks "Kelompok 8 · IF542-F";
- foto stok diganti visual dari `aset/` atau dihapus;
- judul besar berhuruf kapital memakai kata kunci pendek, dan kalimat pesan ditaruh sebagai subjudul di bawahnya, karena kalimat panjang tidak muat pada ukuran judul templat.

## 5. Prinsip

- Satu slide hanya membawa satu pesan: judul berupa kalimat pernyataan, satu visual utama, dan teks minimal (≥ 20 pt).
- Setiap angka berasal dari `fakta_angka.md` (diperiksa dengan `audit_angka.py --slides`).
- Klaim mengikuti makalah. Contohnya: "lebih baik pada 48 dari 78 subjek", bukan "lebih baik"; "setara", bukan "unggul"; REM → N2 disebut eksploratif dan mekanismenya dugaan.
- Hasil negatif ikut ditampilkan: *focal loss*, rerata per subjek yang belum terbukti, dan CNN vs GBDT di ST yang tidak bermakna setelah koreksi.
