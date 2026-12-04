# Telaah R1: Metodologi dan Statistik

Penelaah: R1 (metodologi dan statistik). Bahan: `latex/bagian/00–07`, `latex/tabel/*`, `fakta_angka.md`, `kerangka/peta_klaim.md`; pemeriksaan silang terbatas pada `src/sleep_dl.py`, `_ekstrak/nb04.md`, `_ekstrak/nb06.md`, dan `docs/catatan/KEPUTUSAN_DESAIN.md` (K7–K9) untuk memastikan protokol yang dilaporkan.

## Penilaian umum

Rancangan evaluasinya di atas rata-rata literatur *sleep staging*. Pemisahan per subjek konsisten, *fold* dan subjek validasi dipakai bersama oleh kedua model, konfigurasi dibekukan sebelum SC-78, dan hasil negatif dilaporkan terbuka. Masalah utamanya ada pada tiga hal. Pertama, beberapa kalimat kesimpulan, terutama tentang generalisasi ke ST dan tentang "hanya konteks waktu", lebih kuat daripada buktinya atau bertentangan dengan hasil makalah sendiri. Kedua, ada pernyataan protokol yang tidak sepenuhnya sesuai dengan catatan keputusan, yaitu tentang pemakaian ST sebelum uji. Ketiga, struktur uji (mana yang konfirmatori dan mana yang eksploratif, serta ketergantungan antarpengamatan) belum dinyatakan eksplisit. Semua temuan di bawah dapat diperbaiki dengan penulisan ulang atau analisis ulang atas prediksi yang sudah tersimpan; tidak ada yang mensyaratkan eksperimen baru.

Ringkasan: 3 kritis, 10 sedang, 12 kecil.

---

## Temuan kritis

### R1-01. Klaim kesetaraan pada ST tidak didukung uji kesetaraan

- **Tingkat:** kritis
- **Lokasi:**
  - `00_abstrak.tex`: "model mencapai \eng{macro}-F1 79,0 pada Sleep Telemetry, setara dengan Sleep Cassette pada kelompok usia yang sama"
  - `05_diskusi.tex` (P4): "Tanpa penyetelan, model tidak kehilangan akurasi pada perangkat dan kondisi ST bila usia subjek dikendalikan."
  - `05_diskusi.tex` (Generalisasi): "Uji \eng{zero-shot} di sini tidak menunjukkan penurunan pada usia yang sama."
  - `06_kesimpulan.tex`: "model tidak kehilangan akurasi bila usia dikendalikan"
  - `04_hasil.tex`: "Pada kelompok usia yang sama, \MF{} per subjek setara: 80,4 vs 80,4 ..."
- **Masalah:** "Setara" dan "tidak kehilangan akurasi" adalah klaim kesetaraan. Klaim ini hanya didukung oleh perbandingan deskriptif rerata per kelompok usia, tanpa uji, tanpa IK, dan dengan jumlah subjek yang kecil.
- **Alasan/bukti:**
  1. K-48 dan K-61 di peta klaim berkekuatan **K**, bukan T. Tidak adanya perbedaan yang terlihat tidak sama dengan bukti kesetaraan.
  2. ST-13: kelompok 18–39 berisi 12 subjek ST (vs 20 SC), 40–59 hanya 6, dan 60–79 hanya 4. Dengan sebaran MF1 per subjek di ST 48,4–92,8 (ST-32), IK rerata per kelompok pasti lebar, kira-kira beberapa poin.
  3. Pembandingnya tidak setara. Angka SC-78 berasal dari model validasi silang (sekitar 63 subjek latih), sedangkan angka ST berasal dari model akhir (70 subjek latih; ST-01). Kelompok "18–39" di SC sebenarnya berisi usia 25–39 (catatan ST-13).
  4. "Dikendalikan" terlalu kuat. Stratifikasi deskriptif atas tiga kelompok tidak mengendalikan perbedaan populasi (ST: kesulitan ringan memulai tidur, rumah sakit) maupun komposisi kelas (lihat R1-11).
- **Usulan perbaikan:**
  - Abstrak: "Tanpa penyetelan, model mencapai \MF{} 79,0 pada Sleep Telemetry; pada kelompok usia yang sama, \MF{} per subjek tidak lebih rendah daripada Sleep Cassette secara deskriptif, meskipun jumlah subjek per kelompok kecil."
  - Diskusi P4: "Tanpa penyetelan, tidak terlihat penurunan \MF{} per subjek pada ST dibandingkan subjek SC-78 seusia (18–39 tahun: 80,4 vs 80,4; 12 dan 20 subjek). Perbandingan ini deskriptif dan tidak cukup untuk menyatakan kesetaraan."
  - Kesimpulan: ganti "tidak kehilangan akurasi bila usia dikendalikan" dengan "tidak menunjukkan penurunan yang terlihat pada kelompok usia yang sama".
  - Hasil: ganti "setara" dengan "hampir sama", lalu tambahkan jumlah subjek per sel dan catatan bahwa angka SC berasal dari model validasi silang.
  - Opsional (analisis ulang, bukan eksperimen baru): laporkan selisih rerata ST − SC per kelompok usia dengan IK *bootstrap* dua sampel tidak berpasangan. Bila diinginkan, nyatakan margin kesetaraan (misalnya ±3 poin) secara eksplisit.

### R1-02. "Hanya konteks waktu yang terbukti berkontribusi" bertentangan dengan hasil ST dan tidak dibatasi cakupannya

- **Tingkat:** kritis
- **Lokasi:**
  - `00_abstrak.tex`: "Ablasi menunjukkan bahwa hanya konteks waktu yang terbukti berkontribusi"
  - `05_diskusi.tex` (P2): "Dari semua komponen yang diuji, hanya konteks waktu yang terbukti berkontribusi. ... jumlah sinyal pada SC-20 tidak terbukti mengubah mutu keseluruhan."
  - `06_kesimpulan.tex`: "Dari semua komponen yang diuji, hanya konteks waktu yang terbukti berkontribusi" dan, dua kalimat kemudian, "EOG serta EMG tetap menambah 3,2 poin".
- **Masalah:** Pada ST, model lengkap lebih baik daripada model EEG saja (+3,17 [1,92; 4,45], 20/22, *p* Holm < 0,001; ST-19, K-49, kekuatan **T**). Ini adalah komponen "jumlah sinyal" yang terbukti berkontribusi di data lain. Kalimat "dari semua komponen yang diuji, hanya ..." menjadi tidak benar bila dibaca untuk seluruh makalah. Selain itu, hasil ablasi hanya berlaku untuk 20 subjek berusia 25–34 tahun, tetapi abstrak dan kesimpulan tidak menyebut batasan ini.
- **Alasan/bukti:** A-05 (T, SC-20), A-06–A-08 (K, SC-20), ST-19 (T, ST). Peta klaim K-42 merumuskan "satu-satunya komponen yang terbukti" dalam konteks ablasi SC-20. Pada SC-20, arah tangga modalitas sama dengan ST (EEG dua kanal −1,19, *p* = 0,070; A-07), sehingga yang berbeda adalah daya uji dan domainnya, bukan arah efeknya.
- **Usulan perbaikan:**
  - Abstrak: "Pada ablasi dengan 20 subjek muda, hanya konteks waktu yang terbukti berkontribusi (...); pada uji eksternal, EOG dan EMG menambah 3,17 poin dibandingkan EEG saja ($p$ Holm < 0,001)."
  - Diskusi P2: "Pada ablasi SC-20, hanya konteks waktu yang terbukti berkontribusi. Penambahan sinyal tidak terbukti pada SC-20 (daya uji rendah, arah negatif bila sinyal dikurangi), tetapi terbukti pada ST, ketika model lengkap dibandingkan dengan model EEG saja."
  - Kesimpulan: rumuskan dengan cakupan yang sama.

### R1-03. Pernyataan bahwa ST "baru disentuh pada uji akhir" tidak sesuai dengan catatan keputusan

- **Tingkat:** kritis (mudah diperbaiki, tetapi menyangkut kejujuran deskripsi protokol)
- **Lokasi:**
  - `03_metode.tex`: "Semua keputusan pemrosesan dan pemilihan model diambil dengan data Sleep Cassette; data Sleep Telemetry baru disentuh pada uji akhir."
  - `03_metode.tex` (§Uji Eksternal): "tanpa pelatihan, penyetelan, atau pemilihan apa pun yang memakai ST"
  - Keterangan `fig:pipeline`: "hanya dipakai sebagai data uji".
- **Masalah:** Menurut K9 (`KEPUTUSAN_DESAIN.md`, keputusan 6), pembanding ST semula direncanakan EEG + EOG, lalu **diganti menjadi EEG saja karena pemeriksaan kesetaraan pada ST menunjukkan EOG juga bergeser**. Pemeriksaan itu (nb07) memakai label ST, misalnya spektrum per tahap dan AUC EMG Wake vs REM (P-21–P-24). Aturan EEG datar (SD Fpz-Cz < 0,05 IQR) dan tiruan *envelope* EMG juga dirumuskan pada tahap ST. Tidak ada model yang dilatih atau dipilih dengan ST, sehingga hasil utama tetap sah. Namun pilihan analisis (pembanding dan aturan eksklusi) dibuat sesudah data ST, termasuk labelnya, dilihat. Ini adalah derajat kebebasan peneliti yang wajib diungkapkan.
- **Alasan/bukti:** K9 butir 3 dan 6; P-17, P-20–P-24. Pembanding EEG saja juga menjadi dasar klaim T K-49 dan "pengendali perangkat" di Pendahuluan.
- **Usulan perbaikan:** Ganti kalimat pertama dengan: "Semua keputusan pemrosesan, pelatihan, dan pemilihan model diambil dengan data Sleep Cassette. Data Sleep Telemetry tidak dipakai untuk melatih atau memilih model. Sebelum uji, kesetaraan sinyal ST dan SC diperiksa secara deskriptif; pemeriksaan ini menetapkan tiruan *envelope* EMG, aturan *epoch* EEG datar, dan penggantian pembanding EEG + EOG menjadi EEG saja karena EOG ST juga bergeser." Tambahkan ambang EEG datar ke §Pre-processing ST.

---

## Temuan sedang

### R1-04. "48 dari 78 subjek (*p* = 0,005)": hitungan dan nilai *p* berasal dari uji yang berbeda, dan penjelasan Wilcoxon kurang tepat

- **Tingkat:** sedang
- **Lokasi:**
  - `00_abstrak.tex`: "lebih baik pada 48 dari 78 subjek ($p$ = 0,005)"
  - `04_hasil.tex`: "Uji Wilcoxon memakai peringkat, sehingga tiga kegagalan itu hanya dihitung sebagai tiga peringkat negatif"
- **Masalah:**
  1. Penempatan "48 dari 78" langsung di samping "*p* = 0,005" mengesankan bahwa *p* menguji proporsi subjek. Uji tanda atas 48/78 memberi *p* dua sisi ≈ 0,054 (dihitung penelaah dengan `binomtest`), jadi proporsi itu sendiri berada di batas. Nilai *p* = 0,005 berasal dari Wilcoxon, yang memperhitungkan besar peringkat.
  2. Tiga kegagalan tidak dihitung "hanya sebagai tiga peringkat negatif". Ketiganya adalah peringkat mutlak terbesar (76–78) yang diberi tanda negatif. Pengaruhnya dibatasi oleh peringkat, bukan dihapus.
  3. Wilcoxon *signed-rank* menguji apakah sebaran selisih simetris di sekitar nol, dan estimatornya adalah *pseudo-median* (Hodges–Lehmann), bukan rerata maupun median. Sebaran selisih SC-78 jelas tidak simetris (ekor kiri −25 dan ekor kanan sekitar +22; G5), sehingga tafsiran "subjek tipikal" perlu estimator yang sesuai.
- **Alasan/bukti:** E-05 (48/78; *p* = 0,005243; median +1,6; IK rerata [−0,26; 2,29]); E-08; K-36 (T untuk Wilcoxon, K untuk rerata).
- **Usulan perbaikan:**
  - Abstrak: "Pada Sleep Cassette, ... CNN lebih baik pada 48 dari 78 subjek, dan uji peringkat bertanda Wilcoxon bermakna ($p$ = 0,005), tetapi rerata selisih per subjek (+1,06 poin, IK 95% [−0,26; 2,29]) belum terbukti di atas nol."
  - Hasil: "Pada Wilcoxon, besar selisih hanya masuk lewat peringkat. Tiga kegagalan itu menempati tiga peringkat terbesar, tetapi bobotnya tidak sebanding dengan besar selisihnya, sedangkan rerata *bootstrap* ikut terseret oleh besarnya."
  - Opsional: laporkan estimasi Hodges–Lehmann beserta IK-nya dan *p* uji tanda (≈ 0,054) sebagai pelengkap.

### R1-05. Struktur pengujian (konfirmatori vs eksploratif, keluarga Holm) belum dinyatakan

- **Tingkat:** sedang
- **Lokasi:** `03_metode.tex` §Protokol: "Bila beberapa perbandingan diuji bersama, nilai $p$ dikoreksi dengan metode Holm ... Istilah \textit{bermakna} hanya dipakai untuk hasil uji pada taraf 0,05." §Ablasi: "Efek utama γ, efek bobot kelas, dan interaksinya diuji tanpa koreksi."
- **Masalah:** Makalah melaporkan 27 perbandingan berpasangan (S-12), tetapi hanya 14 yang masuk keluarga Holm (9 lengan ablasi dan 5 perbandingan ST). Sisanya, yaitu CNN − GBDT di SC-20 dan SC-78, SC-20 di dalam SC-78 (E-17), kelompok usia (E-13), kanal kedua (A-19), dan kontras 2×2, tidak dikoreksi. Alasannya tidak diberikan. Definisi "bermakna" juga tidak menyebut apakah yang dimaksud *p* mentah atau *p* terkoreksi. Akibatnya:
  1. P1 dijawab dengan tiga perbandingan CNN − GBDT (SC-20, SC-78, ST). Bila ketiganya dianggap satu keluarga, SC-78 tetap bermakna (Holm ≈ 0,016), tetapi hal itu tidak dinyatakan.
  2. Kontras 2×2 dilaporkan tanpa koreksi, padahal tiga sel yang membentuknya ada di keluarga Holm ablasi. Ini sah bila kontras itu direncanakan sebelumnya sebagai uji utama P2 tentang *loss*, tetapi perlu disebut.
  3. *p* = 0,030 tanpa koreksi (E-17) dipakai untuk menarik kesimpulan kausal (R1-16).
- **Alasan/bukti:** DEF-04, S-12, S-13; K7 butir 4 (SC-78 CNN − GBDT sebagai "pembanding utama" yang direncanakan).
- **Usulan perbaikan:** Tambahkan satu paragraf atau tabel kecil di §Protokol: "Hipotesis konfirmatori adalah (i) CNN − GBDT pada SC-78 (satu uji, ditetapkan sebelum SC-78 dijalankan), (ii) sembilan lengan ablasi terhadap referensi (Holm), dan (iii) lima perbandingan ST (Holm). Kontras 2×2 *loss* direncanakan sebagai dekomposisi lengan *loss* dan dilaporkan tanpa koreksi. Semua perbandingan lain (SC-20 sebagai data pengembangan, kelompok usia, ukuran data latih, kanal kedua) bersifat eksploratif. Istilah \textit{bermakna} dipakai untuk *p* < 0,05 sesudah koreksi bila perbandingan termasuk dalam keluarga, dan untuk *p* mentah hanya pada uji konfirmatori tunggal."

### R1-06. Ablasi "tanpa Bi-LSTM" mencampurkan konteks waktu dengan kapasitas model

- **Tingkat:** sedang
- **Lokasi:**
  - `04_hasil.tex`: "Hanya satu lengan yang berbeda bermakna setelah koreksi Holm: tanpa Bi-LSTM ..."
  - `05_diskusi.tex`: "Mengapa Konteks Waktu Dominan"; abstrak: "hanya konteks waktu yang terbukti berkontribusi".
- **Masalah:** Menghapus Bi-LSTM membuang konteks dan juga 757.760 parameter (69,6% dari model; C-01, A-20: lengan tanpa Bi-LSTM memiliki 331.557 parameter). Yang terbukti secara ketat adalah kontribusi modul Bi-LSTM, bukan konteks waktu murni. Lengan jendela 10/30 tidak memisahkan keduanya, karena kapasitasnya sama dan konteksnya tetap ada. Bukti tidak langsung memang mendukung tafsiran konteks: pergantian tahap 19,5 kali per jam (A-16), penurunan terbesar pada N1 dan REM, dan temuan CMT. Namun hubungan sebabnya belum diisolasi.
- **Alasan/bukti:** A-05, A-16, A-17, A-20; K-42 (T untuk lengan), K-56 (D untuk penjelasan).
- **Usulan perbaikan:**
  - Hasil dan abstrak: "membuang Bi-LSTM, yang menyediakan konteks antar-*epoch*, menurunkan \MF{} 2,34 poin".
  - Keterbatasan, tambahkan: "Lengan tanpa Bi-LSTM juga kehilangan sekitar 70% parameter, sehingga efek konteks tidak sepenuhnya terpisah dari efek kapasitas. Pola kesalahannya (hipnogram lebih terpecah, penurunan terbesar pada N1 dan REM) lebih sesuai dengan hilangnya konteks."
  - Pekerjaan lanjutan: lengan dengan kapasitas setara tanpa konteks, misalnya MLP per *epoch* dengan jumlah parameter sama atau Bi-LSTM dengan jendela 1.

### R1-07. Eksperimen kebocoran: mekanisme kebocoran CNN belum dijelaskan dan memberi penjelasan alternatif

- **Tingkat:** sedang
- **Lokasi:**
  - `03_metode.tex`: "Pada pembagian ini \eng{epoch} latih, validasi, dan uji berasal dari malam yang sama."
  - `05_diskusi.tex`: "Dugaan penyebabnya, model yang lebih besar lebih mampu menghafal ciri khas satu malam rekaman"
- **Masalah:** Di kode (`sleep_dl.run_cv`, cabang `epochwise`), rekaman latih dipakai utuh dan hanya label *epoch* uji serta validasi yang disamarkan (`_masked`). Akibatnya, sinyal *epoch* uji ikut masuk sebagai konteks di jendela latih 20 *epoch*, dan Bi-LSTM melihatnya saat pelatihan. Pada GBDT, kebocoran konteks hanya ±2 *epoch*. Jadi selisih penggelembungan CNN (+10,2) dan GBDT (+7,0) dapat berasal dari jangkauan konteks yang berbeda, bukan dari ukuran model. Mekanisme ini tidak disebut di Metode, padahal pembaca perlu tahu persis apa yang bocor. Selain itu, penghentian dini pada pembagian bocor memakai validasi dari malam yang sama, sehingga titik hentinya juga ikut bocor. Ini wajar sebagai bagian skenario bocor, tetapi perlu dinyatakan.
- **Alasan/bukti:** L-01–L-06; K-58 (T untuk selisih, D untuk penyebab); `src/sleep_dl.py` baris 412–417.
- **Usulan perbaikan:**
  - Metode: "Pada pembagian ini, label *epoch* validasi dan uji disamarkan dari *loss*, tetapi sinyalnya tetap berada di dalam jendela latih sebagai konteks; penghentian dini memakai *epoch* validasi dari malam yang sama."
  - Diskusi: "Dua penjelasan belum dapat dipisahkan: kapasitas model yang lebih besar, dan jangkauan konteks CNN (20 *epoch*) yang lebih luas daripada GBDT (±2), sehingga lebih banyak sinyal uji terlihat saat pelatihan."
  - Penggelembungan cukup dilaporkan sebagai besaran deskriptif. Karena satu *seed*, kalimat "lebih besar pada CNN" perlu disertai catatan bahwa selisih +3,2 antar-model tidak diuji.

### R1-08. *Trimming* dan normalisasi bergantung pada label pakar, termasuk pada data uji

- **Tingkat:** sedang
- **Lokasi:**
  - `03_metode.tex`: "setiap rekaman dipotong dari 30 menit sebelum \eng{epoch} tidur pertama sampai 30 menit sesudah \eng{epoch} tidur terakhir" dan "dinormalkan per rekaman sesudah \eng{trimming}"
  - `05_diskusi.tex` (Keterbatasan): "Normalisasi memakai statistik seluruh malam, yang baru tersedia setelah rekaman selesai."
- **Masalah:** Batas *trimming* ditentukan oleh hipnogram pakar, dan aturan ini juga diterapkan pada rekaman uji (SC dan ST). Artinya, (i) himpunan *epoch* Wake yang dinilai dipilih dengan label, dan (ii) median dan IQR normalisasi dihitung atas jendela yang batasnya ditentukan label. Ini konvensi yang lazim dan membuat angka sebanding dengan literatur (K-21), tetapi tetap merupakan informasi label yang masuk ke pipeline uji. Keterbatasan saat ini hanya menyebut aspek waktu nyata, bukan ketergantungan pada label. Dampaknya kemungkinan kecil, tetapi tidak nol untuk Wake, yang paling dipengaruhi *trimming*.
- **Alasan/bukti:** P-03–P-05, P-10, P-16; DEF-01.
- **Usulan perbaikan:** Perluas butir keterbatasan: "Jendela analisis ditentukan dari hipnogram pakar (±30 menit dari tidur pertama dan terakhir), dan statistik normalisasi dihitung di dalam jendela itu. Konvensi ini mengikuti literatur dan membuat angka sebanding, tetapi pada pemakaian nyata batas tidur belum diketahui; kinerja pada rekaman utuh, terutama untuk Wake, dapat berbeda." Pekerjaan lanjutan: evaluasi dengan jendela berbasis waktu lampu mati/nyala atau rekaman utuh.

### R1-09. Ketergantungan antarpengamatan: subjek dalam satu *fold* berbagi model, dan *seed* berbagi pembagian data

- **Tingkat:** sedang
- **Lokasi:**
  - `04_hasil.tex`: "Ketiga kegagalan muncul pada ketiga \eng{seed}, sehingga bukan kebetulan pelatihan."
  - `03_metode.tex` §Protokol (uji Wilcoxon dan *bootstrap* atas subjek).
- **Masalah:**
  1. Pada SC-78 (10 *fold*), 7–8 subjek uji dalam satu *fold* dinilai oleh model yang sama, dan himpunan latih antar-*fold* saling tumpang tindih. Wilcoxon dan *bootstrap* atas subjek mengasumsikan selisih per subjek saling bebas. Asumsi ini lazim dilanggar dalam validasi silang dan cenderung membuat IK terlalu sempit. Hal ini perlu diakui.
  2. Di kode, subjek validasi dipilih dengan `random_state = seed_global + fold` yang sama untuk ketiga *seed* (K7 butir 2; `group_kfold_folds`). Ketiga *seed* hanya berbeda pada inisialisasi dan urutan data, bukan pada himpunan latih atau validasi. Jadi kegagalan yang muncul di ketiga *seed* membuktikan bahwa kegagalan itu bukan kebetulan inisialisasi, tetapi masih bisa khas *fold* (komposisi himpunan latih atau subjek validasi untuk penghentian dini).
  3. Simpangan baku "± 0,6" dihitung dari tiga *seed*, sehingga ketidakpastiannya sendiri besar. Ini wajar, tetapi sebaiknya tidak ditafsirkan sebagai batas variasi model.
- **Alasan/bukti:** E-01, E-06 (SD antar-*fold* CNN 3,1), E-08, DEF-03, S-09.
- **Usulan perbaikan:**
  - Hasil: "Ketiga kegagalan muncul pada ketiga *seed*, sehingga bukan akibat inisialisasi acak; karena ketiga *seed* memakai pembagian *fold* yang sama, pengaruh komposisi *fold* belum dapat disingkirkan."
  - Keterbatasan, tambahkan: "Uji per subjek memperlakukan subjek sebagai saling bebas, padahal subjek dalam satu *fold* dinilai oleh model yang sama; IK dan nilai *p* karena itu mungkin sedikit optimistis." Opsional: laporkan sebaran selisih per *fold* (10 nilai) sebagai pemeriksaan kepekaan.

### R1-10. SC-20 dipakai untuk pengembangan sekaligus dilaporkan di dalam SC-78; urutan kronologis belum dinyatakan

- **Tingkat:** sedang
- **Lokasi:**
  - `03_metode.tex`: "Konfigurasi CNN dibekukan berdasarkan SC-20 sebelum SC-78 dijalankan"
  - `03_metode.tex` §Pelatihan: "CE dipertahankan karena lebih sederhana dan lebih stabil antar-\eng{seed}."
- **Masalah:**
  1. Ke-20 subjek SC-20 (26% subjek SC-78, dan kelompok termuda yang paling mudah) ikut dinilai di SC-78, padahal hasil uji SC-20 (C-09–C-13) sudah dilihat saat konfigurasi dibekukan. Pemilihan CE dilakukan dengan MF1 validasi (`SELECTED = idxmax(val MF1)`, nb04 s26), jadi tidak ada pemilihan berdasarkan data uji. Namun kalimat "dibekukan berdasarkan SC-20" dapat dibaca sebagai pemilihan dengan hasil uji SC-20.
  2. Alasan "lebih stabil antar-*seed*" justru berasal dari simpangan baku MF1 **uji** (CE 0,4 vs *focal* 0,9; C-09, C-10). Pada validasi, *focal* malah lebih stabil (0,1 vs 0,2). Alasan tambahan ini memakai data uji, walaupun keputusan otomatisnya tidak.
  3. Makalah tidak menyebut bahwa ablasi (22 November) dijalankan **sesudah** SC-78 dibekukan dan dijalankan (19–20 November). Urutan ini adalah kekuatan protokol, karena hasil ablasi tidak mungkin memengaruhi angka SC-78.
- **Alasan/bukti:** K7 alasan 1; K8 butir 6; C-09, C-10; nb04 s26–s27.
- **Usulan perbaikan:**
  - Metode: "*Loss* dipilih secara otomatis berdasarkan \MF{} validasi tertinggi (CE 82,5 vs *focal loss* 82,4, praktis seri); data uji SC-20 tidak dipakai untuk memilih. Ablasi dijalankan sesudah konfigurasi SC-78 dibekukan dan hasilnya diperoleh, sehingga tidak memengaruhi angka SC-78." Hapus "lebih stabil antar-*seed*", atau ganti dengan "lebih sederhana".
  - Opsional (analisis ulang dari prediksi tersimpan): laporkan CNN − GBDT pada 58 subjek SC-78 di luar SC-20 sebagai uji kepekaan.

### R1-11. MF1 dan F1 per kelas antar-data dipengaruhi komposisi kelas

- **Tingkat:** sedang
- **Lokasi:** `04_hasil.tex`: "Satu-satunya penurunan yang jelas terjadi pada Wake (F1 83,9 di ST vs 93,2 di SC-78); Wake hanya 9,8\% dari \eng{epoch} ST." dan "Angka ST tidak lebih rendah daripada SC-78".
- **Masalah:** F1 bergantung pada prevalensi. Dengan sensitivitas dan spesifisitas yang sama, F1 suatu kelas turun bila porsinya turun, karena positif palsu dari kelas lain bobotnya relatif lebih besar. Porsi Wake di ST 9,8% (vs 33,7% di SC-78) dan N3 15,1% (vs 6,7%) (P-25, P-05). Sebagian "penurunan Wake" dan sebagian kenaikan F1-N3 bisa jadi hanya akibat aritmetika komposisi, bukan perubahan kemampuan model. Kalimat sekarang menyebut porsi Wake tetapi tidak menarik implikasinya.
- **Alasan/bukti:** P-05, P-25, ST-09, ST-27 (sensitivitas Wake CNN di ST 89,8–91,4%, tidak jauh dari 92,0% di SC-78; E-10).
- **Usulan perbaikan:** "F1-Wake lebih rendah di ST (83,9 vs 93,2), tetapi sensitivitas Wake hampir sama (sekitar 90% vs 92,0%). Karena Wake hanya 9,8% dari *epoch* ST, penurunan F1 sebagian besar mencerminkan prevalensi yang lebih rendah, bukan penurunan kemampuan mengenali Wake." Tambahkan satu kalimat di Diskusi bahwa perbandingan \MF{} antar-data dengan komposisi kelas berbeda harus dibaca hati-hati, dan bahwa κ serta sensitivitas per kelas lebih tahan terhadap perbedaan ini.

### R1-12. Pergeseran REM → N2 di bawah temazepam: dinyatakan sebagai fakta di abstrak, tanpa sebaran per subjek, dan dengan atribusi "berasal dari data"

- **Tingkat:** sedang
- **Lokasi:**
  - `00_abstrak.tex`: "tetapi di bawah temazepam REM lebih sering terbaca N2."
  - `05_diskusi.tex`: "Pola yang sama pada GBDT dan model EEG saja menunjukkan bahwa masalah ini berasal dari data, bukan khas arsitektur tertentu."
  - `05_diskusi.tex`: "Pada dewasa muda sehat, temazepam juga tidak mengubah porsi REM secara bermakna (16,0\% ke 15,6\%)"
- **Masalah:**
  1. K-52 berkekuatan **K** (deskriptif, tanpa uji formal). Hasil sudah menulis "deskriptif dan tidak diuji", tetapi abstrak menyajikannya tanpa penanda.
  2. Persentase dihitung atas *epoch* gabungan (rerata matriks per *seed*), sehingga dapat didominasi oleh beberapa subjek dengan REM banyak atau subjek sulit (ST-31: subjek 18). Jumlah subjek yang mengalami kenaikan REM → N2 tidak dilaporkan.
  3. "Berasal dari data" terlalu kuat. Ketiga model dilatih pada data SC dan label yang sama, sehingga kesamaan pola hanya menunjukkan bahwa masalahnya tidak khas satu arsitektur. Penjelasan alternatif juga belum disingkirkan: pakar menilai dengan aturan R&K, yang memakai kontinuitas REM, sehingga *epoch* REM dengan aktivitas sigma tetap dinilai REM oleh pakar. Ini adalah ketidaksesuaian model–pakar, bukan semata pergeseran sinyal.
  4. Rujukan Plante dkk. (dewasa 18–29 tahun, 15 mg, *open-label*; LIT-12) tidak sepadan dengan populasi ST (18–79 tahun, kesulitan memulai tidur, dosis tidak diketahui). Kata "juga" menyiratkan kesamaan populasi.
- **Alasan/bukti:** ST-24–ST-29, ST-31; K-52, K-60 (D untuk mekanisme); LIT-12.
- **Usulan perbaikan:**
  - Abstrak: "tetapi secara deskriptif, di bawah temazepam REM lebih sering terbaca N2 pada ketiga model."
  - Diskusi: "Pola yang sama pada GBDT dan model EEG saja menunjukkan bahwa pergeseran ini tidak khas satu arsitektur. Pergeseran ini konsisten dengan perubahan sinyal EEG di bawah temazepam, tetapi dapat juga mencerminkan aturan R&K yang membuat pakar mempertahankan label REM."
  - Plante: "Pada dewasa muda sehat dengan 15 mg (*open-label*), temazepam tidak mengubah porsi REM secara bermakna; populasi dan dosis ST berbeda."
  - Opsional (dari `st_pred_per_seed.npz`): laporkan berapa dari 22 subjek yang porsi REM → N2-nya naik, lalu uji Wilcoxon berpasangan per subjek atas porsi itu sebagai analisis eksploratif.

### R1-13. Kecukupan pelaporan untuk replikasi

- **Tingkat:** sedang
- **Lokasi:** `03_metode.tex` §Arsitektur, §Pelatihan, §Protokol; `07_pernyataan.tex`: "Kode pengolahan, pelatihan, dan evaluasi tersedia atas permintaan kepada penulis."
- **Masalah:** Yang sudah baik: hiperparameter optimisasi, jendela, inferensi, jumlah *fold*, jumlah *seed*, definisi MF1 per subjek, dan fitur GBDT. Yang belum dilaporkan:
  1. Jumlah filter per blok konvolusi, ukuran *max pooling*, dan letak *dropout* pada cabang CNN, juga bentuk cabang EMG selain ukuran kernel.
  2. Nilai *seed* (0, 1, 2) dan cara *seed* diturunkan per *fold* (`1000·seed + fold`).
  3. Cara memilih subjek validasi: `GroupShuffleSplit`, `random_state` = indeks *fold*, sama untuk semua *seed*. Untuk ST, daftar 8 subjek validasi ada di ST-01 tetapi tidak di makalah.
  4. Horizon jadwal *cosine*, presisi campuran (AMP `float16`), dan penyimpanan *cache* `float16`.
  5. Rincian uji: Wilcoxon dua sisi, penanganan selisih nol, metode eksak atau aproksimasi (`scipy.stats.wilcoxon` bawaan), IK *bootstrap* persentil dengan `seed` 0, dan rerata MF1 per subjek atas *seed* sebelum diuji (DEF-02). Rerata atas *seed* sebelum diuji sudah disebut, tetapi perlu ditegaskan bahwa uji dilakukan atas nilai rerata itu.
  6. Ambang pemeriksaan mutu EMG (17 rekaman bertanda) dan ambang EEG datar ST.
  7. Versi perangkat lunak (PyTorch, scikit-learn, SciPy) dan perangkat keras.
  8. "Tersedia atas permintaan" adalah bentuk ketersediaan terlemah dan sering dikritik penelaah.
- **Alasan/bukti:** C-01–C-05, DEF-02, DEF-03, E-01, ST-01, P-14, P-17, S-11.
- **Usulan perbaikan:** Tambahkan tabel hiperparameter ringkas (dapat ditaruh di lampiran atau dalam satu tabel kecil), yang memuat arsitektur per cabang, pelatihan, *seed*, pemilihan validasi, uji statistik, dan versi perangkat lunak. Ganti pernyataan ketersediaan dengan tautan repositori publik dan *hash commit*, misalnya: "Kode ... tersedia di <URL> (*commit* <hash>)". Bila belum dapat dipublikasikan, sebutkan alasannya.

---

## Temuan kecil

### R1-14. "Obat tidur tidak menurunkan akurasi" sebaiknya dirumuskan dengan IK; urutan malam belum dibahas

- **Tingkat:** kecil
- **Lokasi:** `05_diskusi.tex` (P4): "Obat tidur tidak menurunkan akurasi keseluruhan"; `06_kesimpulan.tex`: "Di bawah temazepam, akurasi tidak turun".
- **Masalah:** Hasil yang tidak bermakna (*p* Holm 0,529, n = 22) bukan bukti tidak adanya efek. Namun IK di sini memang informatif: batas bawah −1,06 poin.
- **Alasan/bukti:** ST-15–ST-17; D-15 (urutan *crossover* plasebo/temazepam 12/10 dan 10/12).
- **Usulan perbaikan:** "Di bawah temazepam, \MF{} per subjek tidak turun (+2,33 poin, IK 95% [−1,06; 5,68]); penurunan lebih dari sekitar 1 poin tidak didukung data." Tambahkan satu kalimat bahwa urutan kondisi hampir seimbang (D-15), sehingga efek malam pertama kecil kemungkinannya mendistorsi selisih.

### R1-15. "Arah keunggulan konsisten di tiga data" melebihkan independensi replikasi

- **Tingkat:** kecil
- **Lokasi:** `05_diskusi.tex` (P1): "Arah keunggulan CNN + Bi-LSTM konsisten di tiga data: +0,64 ... SC-20, +1,06 di SC-78, dan +1,91 di ST."
- **Masalah:** SC-20 adalah bagian dari SC-78, sehingga dua dari tiga "data" tumpang tindih. Angka ST juga berasal dari model akhir yang berbeda.
- **Alasan/bukti:** D-08, C-11, E-05, ST-01, ST-18; K-55.
- **Usulan perbaikan:** "Arah keunggulan sama pada SC-78 (+1,06; SC-20 adalah bagiannya, +0,64) dan pada data eksternal ST (+1,91)."

### R1-16. Kesimpulan kausal dari uji eksploratif tanpa koreksi (SC-20 di dalam SC-78)

- **Tingkat:** kecil
- **Lokasi:** `04_hasil.tex`: "Penurunan berasal dari subjek uji SC-78 yang lebih sulit."
- **Masalah:** Pernyataan ini didasarkan pada *p* = 0,030 tanpa koreksi (E-17) dan pada penalaran tidak langsung. Selain jumlah subjek latih, model SC-78 juga berbeda dalam keragaman usia data latih dan jumlah subjek validasi (7–8 vs 2). K-41 berkekuatan K (eksploratif) dan menyebut bahwa "jumlah dan keragaman data tidak dapat dipisahkan".
- **Usulan perbaikan:** "Hal ini konsisten dengan dugaan bahwa \MF{} SC-78 yang lebih rendah berasal dari subjek uji yang lebih sulit, bukan dari model yang memburuk; efek jumlah dan keragaman data latih tidak dapat dipisahkan."

### R1-17. "Manfaat konteks ... sudah tercapai pada 5 menit" menguatkan kembali klaim yang sudah dilemahkan

- **Tingkat:** kecil
- **Lokasi:** `05_diskusi.tex`: "Karena jendela 10 dan 30 \eng{epoch} tidak berbeda dari 20, manfaat konteks dalam rentang yang diuji sudah tercapai pada 5 menit."
- **Masalah:** Peta klaim (bagian "Kalimat yang dilemahkan") mengganti "Lima menit konteks sudah cukup" dengan "jendela 10, 20, dan 30 *epoch* tidak berbeda". Kalimat Diskusi pada dasarnya mengembalikan klaim lama. Hasil yang tidak berbeda bermakna bukan bukti kesetaraan, tetapi IK yang sempit memang dapat dipakai.
- **Alasan/bukti:** A-09, A-10 (IK ±0,75); K-43.
- **Usulan perbaikan:** "Jendela 10 dan 30 *epoch* tidak berbeda dari 20 (selisih +0,01 dan −0,03; IK kira-kira ±0,8 poin), sehingga dalam rentang yang diuji, memperpanjang konteks di atas 5 menit tidak memberi tambahan yang terdeteksi."

### R1-18. Tangga modalitas: pembanding yang tidak sepadan, klaim EMG tanpa uji, dan ketidaksesuaian tentang EOG ST

- **Tingkat:** kecil
- **Lokasi:**
  - `04_hasil.tex`: "Tangga yang sama pada GBDT tanpa konteks jauh lebih curam (68,4 ke 76,6)."
  - `04_hasil.tex`: "EMG tidak menaikkan \MF{} keseluruhan, tetapi menaikkan F1-REM dari 85,4 menjadi 87,2."
  - `04_hasil.tex` (ST): "EOG dan EMG ST diolah dengan tiruan perangkat dan skalanya bergeser"
- **Masalah:**
  1. Tangga CNN memakai Bi-LSTM (konteks), sedangkan tangga GBDT tidak memakai konteks. K8 butir 3 sendiri menyebut perbandingan ini "tidak sepadan".
  2. "Menaikkan F1-REM" adalah perbandingan F1 gabungan tanpa uji. Selisihnya 1,8 poin, padahal simpangan baku antar-*seed* F1 per kelas dapat mencapai 1–3 poin (ST-07b, E-03).
  3. Menurut §Pre-processing, hanya EMG yang ditiru; EOG ST diproses dengan fungsi yang sama tanpa tiruan.
- **Usulan perbaikan:**
  1. "Tangga yang sama pada GBDT tanpa fitur konteks jauh lebih curam (68,4 ke 76,6), tetapi perbandingan ini tidak sepadan karena tangga CNN memakai konteks."
  2. "F1-REM gabungan lebih tinggi dengan EMG (87,2 vs 85,4; tanpa uji)."
  3. "EMG ST diolah dengan tiruan perangkat, dan skala EOG maupun EMG ST bergeser dibandingkan SC."

### R1-19. Perbandingan per kelas CNN vs GBDT: atribusi terlalu tegas

- **Tingkat:** kecil
- **Lokasi:** `04_hasil.tex`: "Perbedaan sensitivitas ini karena itu konsisten dengan bobot kelas pada \eng{baseline}, bukan dengan kelemahan arsitektur" dan "sedikit lebih rendah pada N3 (73,7 vs 74,6)".
- **Masalah:** "Bukan dengan kelemahan arsitektur" menyingkirkan penjelasan alternatif tanpa uji (K-39 berkekuatan K). Selisih F1-N3 −0,9 berada di dalam simpangan baku antar-*seed* (±1,8; E-03).
- **Usulan perbaikan:** "Perbedaan sensitivitas ini lebih sesuai dengan efek bobot kelas pada *baseline* daripada dengan kelemahan arsitektur; ablasi *loss* menunjukkan pergeseran serupa ketika bobot kelas ditambahkan ke CNN." Untuk N3: "hampir sama (73,7 ± 1,8 vs 74,6)".

### R1-20. Argumen ketimpangan kelas memakai distribusi SC-78, padahal ablasi *loss* dijalankan pada SC-20

- **Tingkat:** kecil
- **Lokasi:** `05_diskusi.tex`: "Setelah \eng{trimming}, ketimpangan pada SC-78 hanya sedang: kelas terbesar (N2, 35,4\%) sekitar lima kali kelas terkecil (N3, 6,7\%)."
- **Masalah:** Ablasi *loss* dijalankan pada SC-20, dengan N2 42,1% dan N1 6,6% (rasio sekitar 6,4 : 1; `tab_data`). Argumennya tetap berlaku, tetapi angkanya harus dari data tempat efek diukur.
- **Usulan perbaikan:** "Setelah *trimming*, ketimpangan pada SC-20, tempat ablasi dijalankan, hanya sedang: kelas terbesar (N2, 42,1%) sekitar enam kali kelas terkecil (N1, 6,6%)."

### R1-21. Perbandingan literatur: inkonsisten dengan aturan "di bawah 2 poin", dan perbedaan masukan perlu disebut di abstrak

- **Tingkat:** kecil
- **Lokasi:**
  - `04_hasil.tex`: "serta sedikit di atas MMASleepNet (77,6)"
  - `00_abstrak.tex`: "Model ini setara dengan model terbitan"
- **Masalah:**
  1. Diskusi menyatakan bahwa selisih di bawah sekitar 2 poin tidak dapat ditafsirkan, tetapi Hasil menyebut 0,4 poin sebagai "sedikit di atas".
  2. Sebagian besar pembanding memakai Fpz-Cz saja, sedangkan model ini memakai empat kanal. Setara dengan model satu kanal, sementara masukannya lebih kaya, adalah informasi penting bagi pembaca abstrak. Jumlah *fold* (5/10/20) juga berbeda, dan lebih banyak *fold* berarti data latih lebih banyak per *fold*.
- **Alasan/bukti:** K-54, K-59 (K); `tab_literatur`.
- **Usulan perbaikan:**
  - Hasil: "setara dengan AttnSleep tiga *epoch* (78,1), TinySleepNet (78,1), dan MMASleepNet (77,6), yang memakai masukan sama".
  - Abstrak: "Kinerjanya setara dengan model terbitan, termasuk model EEG satu kanal; nilai utamanya ..."

### R1-22. Rumusan kontribusi dan tabel skala melebihkan cakupan statistik dan protokol

- **Tingkat:** kecil
- **Lokasi:**
  - `01_pendahuluan.tex`: "Semua hasil dinilai per subjek dengan tiga \eng{seed}, IK \eng{bootstrap}, uji Wilcoxon, dan koreksi Holm, termasuk hasil negatif."
  - `01_pendahuluan.tex`: "dengan pembanding EEG saja untuk mengendalikan perbedaan perangkat dan pembanding seusia untuk mengendalikan perbedaan usia."
  - `tab_skala.tex`: "validasi bersarang"
- **Masalah:**
  1. Tidak semua hasil diperlakukan demikian. Eksperimen kebocoran memakai satu *seed* tanpa uji per subjek, perbandingan literatur tanpa uji, dan sebagian besar perbandingan tidak dikoreksi (R1-05).
  2. "Mengendalikan" terlalu kuat untuk stratifikasi deskriptif dan pembanding parsial (R1-01).
  3. "Validasi bersarang" (*nested CV*) biasanya berarti penyetelan hiperparameter di lingkar dalam. Di sini lingkar dalamnya hanya satu pembagian *hold-out* untuk penghentian dini.
- **Usulan perbaikan:**
  1. "Perbandingan model dinilai per subjek dengan tiga *seed*, IK *bootstrap*, dan uji Wilcoxon, dengan koreksi Holm untuk keluarga perbandingan ablasi dan uji eksternal; hasil negatif ikut dilaporkan."
  2. "... pembanding EEG saja untuk memisahkan pengaruh pergeseran EOG/EMG, dan pembanding seusia untuk memperhitungkan perbedaan usia."
  3. Di `tab_skala`, ganti dengan "subjek validasi terpisah di setiap *fold* untuk penghentian dini".

### R1-23. IK *bootstrap* persentil pada n = 20–22 dan variasi *seed* yang tidak masuk IK

- **Tingkat:** kecil
- **Lokasi:** `03_metode.tex`: "interval kepercayaan (IK) 95\% dari \eng{bootstrap} persentil atas subjek (\num{10000} ulangan)"
- **Masalah:** IK persentil cenderung terlalu sempit pada sampel kecil (n = 20 pada ablasi, 22 pada ST). Karena MF1 per subjek dirata-ratakan atas *seed* sebelum di-*bootstrap*, ketidakpastian akibat *seed* tidak ikut masuk ke IK. Pada SC-78, sebaran MF1 per subjek antar-*seed* sekitar 1,8 poin (E-07), sebanding dengan efek yang diuji. Ini tidak mengubah kesimpulan utama, tetapi perlu disebut.
- **Usulan perbaikan:** Tambahkan ke Keterbatasan: "IK *bootstrap* persentil pada 20–22 subjek dapat sedikit terlalu sempit, dan tidak memasukkan variasi antar-*seed* karena MF1 per subjek dirata-ratakan atas *seed* sebelum diuji." Opsional: IK BCa.

### R1-24. Analisis usia dan EMG bertanda: tanpa ukuran ketidakpastian, dan satuan analisisnya bercampur

- **Tingkat:** kecil
- **Lokasi:** `04_hasil.tex`: "keunggulan CNN tidak berkorelasi dengan usia ($r$ = 0,07)" dan "keunggulan CNN tidak hilang pada rekaman dengan EMG bertanda (+3,3 poin, 11 subjek) dibandingkan rekaman tanpa tanda (+1,1 poin, 26 subjek)"; `tab_st.tex`: baris "18--39 tahun" untuk SC.
- **Masalah:**
  1. Untuk n = 78, IK 95% dari *r* = 0,07 kira-kira [−0,15; 0,29] (transformasi Fisher), jadi "tidak berkorelasi" sebaiknya diganti dengan "korelasinya mendekati nol".
  2. Kalimat EMG menyebut "rekaman" tetapi menghitung "subjek", dan perbandingan subkelompok 11 vs 26 tidak diuji.
  3. Kelompok SC "18–39" sebenarnya berisi usia 25–39 (catatan ST-13).
- **Usulan perbaikan:**
  1. "korelasinya dengan usia mendekati nol ($r$ = 0,07, IK 95% kira-kira [−0,15; 0,29])".
  2. "pada subjek berusia 60 tahun ke atas, keunggulan CNN tidak lebih kecil pada subjek dengan EMG bertanda (+3,3 poin, 11 subjek) dibandingkan subjek tanpa tanda (+1,1 poin, 26 subjek; deskriptif)".
  3. Tambahkan catatan kaki di `tab_st`: "Kelompok 18–39 di SC-78 berisi usia 25–39 tahun."

### R1-25. Pemilihan transformasi EMG dan tanda mutu memakai label seluruh SC-78

- **Tingkat:** kecil
- **Lokasi:** `03_metode.tex`: "Dari empat cara yang dibandingkan, cara ini memberi distribusi paling simetris (kemiringan −0,874) dan daya pisah Wake–REM tertinggi (AUC 0,850 ...)."
- **Masalah:** AUC Wake vs REM dihitung atas label seluruh 153 rekaman, termasuk rekaman yang kemudian menjadi data uji di setiap *fold*. Ini adalah keputusan pemrosesan yang memakai label data uji. Dampaknya hampir pasti dapat diabaikan: pilihannya hanya di antara empat transformasi, selisih AUC terhadap data mentah 0,008, dan alasan utama pemilihan adalah simetri distribusi (K4, "Catatan jujur"). Namun pembaca yang teliti akan menandainya.
- **Usulan perbaikan:** Tambahkan setengah kalimat: "Perbandingan ini dihitung atas seluruh SC-78, termasuk labelnya. Karena selisih AUC kecil (0,008 terhadap data mentah) dan alasan utama pemilihan adalah simetri distribusi, pengaruhnya terhadap evaluasi diperkirakan dapat diabaikan."

---

## Catatan untuk penulis (bukan temuan)

- Kekuatan protokol yang layak ditonjolkan lebih eksplisit: *fold* dan subjek validasi identik antara CNN dan GBDT, urutan "bekukan SC-78, baru ablasi" (R1-10), uji kewarasan *focal* γ = 0 dan uji menghafal, serta pemeriksaan kesetaraan pengolahan ST pada SC4001E.
- Gambar G5 (kiri): label legenda "GBDT lebih baik (30)" bertumpuk dengan label titik S36. Ini perlu dirapikan, tetapi bukan masalah metodologi.
