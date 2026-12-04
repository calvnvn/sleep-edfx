# Antisipasi tanya-jawab

Berkas ini berisi 19 pertanyaan yang mungkin diajukan. Setiap jawaban terdiri atas 2–4 kalimat dan mencantumkan penjawab yang ditunjuk serta slide pendukungnya. Nomor slide mengikuti dek v4: S1–S23 slide utama, S24–S31 cadangan.

Penjawab mengikuti bagian yang dibawakan:
- **P1:** pendahuluan, data, dan pengolahan;
- **P2:** model, evaluasi, hasil utama, dan ablasi;
- **P3:** konteks waktu, kebocoran, uji eksternal, temazepam, Diskusi, dan kesimpulan.

Bila penjawab yang ditunjuk ragu, presenter lain boleh melengkapi.

---

## A. Data dan pengolahan (P1)

**1. Mengapa tidak memakai ke-197 rekaman untuk melatih?** · P1 · S6

Sleep Telemetry berbeda dalam perangkat, subjek, dan kondisi obat. Bila dicampur ke data latih, tidak ada lagi data yang bisa menguji generalisasi secara jujur. Karena itu ST hanya dipakai sekali, sebagai uji eksternal tanpa penyetelan.

**2. Mengapa rekaman dipotong ±30 menit?** · P1 · S6, S8

Rekaman SC rata-rata 22,7 jam, dan sebagian besar berisi kondisi terjaga. Tanpa pemotongan, porsi Wake mencapai 68,8%, sehingga model bisa tampak bagus hanya dengan menebak Wake. Batas 30 menit mengikuti konvensi literatur, sehingga angka kami bisa dibandingkan dengan model lain.

**3. Sinyal EMG di ST berbeda dari SC. Bagaimana menanganinya?** · P1 · S18, S28

Di SC, EMG sudah berbentuk *envelope* satu nilai per detik, sedangkan di ST masih mentah 100 Hz. Kami meniru pengolahan SC: *high-pass* 16 Hz, nilai mutlak, lalu *low-pass* 0,7 Hz sesuai keterangan di *header* SC. Hasilnya tidak identik dengan perangkat aslinya, dan hal ini kami catat sebagai keterbatasan.

**4. Mengapa N1 begitu sulit?** · P1 · S2, S14

N1 adalah tahap peralihan yang singkat dan cirinya mirip Wake maupun N2. Pakar sendiri hanya sepakat 63% untuk N1, dengan κ antarpakar 0,24. F1-N1 model kami 52,7, sehingga jaraknya ke kesepakatan antarpakar tidak terlalu jauh.

## B. Model dan evaluasi (P2)

**5. Mengapa *macro-F1*, bukan akurasi?** · P2 · S11

Kelas tidak seimbang. Akurasi bisa tinggi hanya dengan benar pada Wake dan N2, sedangkan *macro-F1* memberi bobot yang sama pada kelima tahap, termasuk N1 yang sulit. Kami tetap melaporkan akurasi dan κ sebagai pendamping.

**6. Apakah ada kebocoran data di eksperimen kalian sendiri?** · P2 · S11, S17

Kami mencegahnya dengan tiga cara:
- semua rekaman satu subjek selalu berada di satu sisi pembagian, dan ini diperiksa otomatis;
- jendela 20 *epoch* tidak pernah melintasi dua rekaman;
- semua pemilihan, termasuk *loss* dan titik henti, memakai subjek validasi, bukan subjek uji.

Besarnya efek kebocoran pun kami ukur langsung sebagai pembanding (S17).

**7. Mengapa harus tiga *seed*?** · P2 · S11, S26

Hasil satu kali pelatihan bisa berubah hanya karena nilai awal acak. Sebaran *macro-F1* per subjek antar-*seed* sekitar 1,8 poin, sebesar selisih model dengan *baseline*. Tanpa pengulangan, selisih kecil tidak bisa ditafsirkan.

**8. Kalau keunggulan atas *baseline* belum terbukti, apa nilai *deep learning* di sini?** · P2 · S12, S16, S25

Model lebih baik pada 48 dari 78 subjek, dan uji Wilcoxon bermakna; yang belum terbukti hanya rerata selisihnya, karena ada beberapa kegagalan besar. Model juga memberi hipnogram yang lebih tenang: 10,6 pergantian tahap per jam, dibandingkan 15,1 pada GBDT dan 12,3 pada pakar. Kami sengaja tidak mengklaim lebih dari itu.

**9. Apa yang terjadi pada subjek yang gagal, misalnya subjek 36?** · P3 · S20, S30

Pada subjek 36, skor turun dari 67,1 menjadi 42,1: REM tidak pernah diprediksi dan N3 hampir semuanya terbaca N2. Ada dua kemungkinan penyebab. Normalisasi per rekaman dapat menghapus amplitudo absolut gelombang lambat, dan kanal EOG rekaman ini amplitudonya paling kecil dari 153 rekaman. Keduanya belum kami uji; memeriksa sinyal mentah dan melatih ulang CNN dengan bobot kelas adalah langkah pertama penelitian lanjutan.

**10. Apakah perbandingan dengan literatur adil?** · P2 · S3

Tidak sepenuhnya, dan karena itu kami hanya menyebut "setara". Protokol, jumlah kanal, aturan *trimming*, dan sumber angka berbeda antarbaris. Sebagai contoh, AttnSleep melaporkan 78,1 pada SC-20, tetapi saat diuji ulang oleh penulis lain hasilnya 71,35. Yang bisa kami pastikan adalah perbandingan dengan *baseline* sendiri, karena memakai *fold* yang identik.

**11. Mengapa GBDT memakai bobot kelas, sedangkan CNN tidak?** · P2 / P3 · S14, S20, S24

Untuk CNN, pilihan *loss* diputuskan dari data validasi SC-20, dan *cross-entropy* tanpa bobot praktis seri dengan alternatifnya. Bobot kelas menggeser profil kesalahan, misalnya sensitivitas N1 naik dari 50,5 ke 60,4, tetapi *precision*-nya turun. Akibatnya, perbandingan per kelas seperti N3 antara CNN dan GBDT tidak sepenuhnya setara, dan hal ini kami sebutkan di makalah. Sebagai penyebab kegagalan N3, perbedaan ini kurang meyakinkan, karena secara keseluruhan CNN menebak N3 hampir sesering porsi sebenarnya (6,6% berbanding 6,7%).

**12. Apakah model ini bisa dipakai di klinik?** · P3 · S22

Belum. Model sesekali gagal besar pada subjek tertentu, belum diuji di pusat tidur dan basis data lain, dan normalisasinya memerlukan rekaman satu malam penuh. Paling realistis, model ini menjadi alat bantu yang hasilnya tetap diperiksa pakar.

## C. Ablasi, kebocoran, dan uji eksternal (P3)

**13. Bi-LSTM memuat sekitar 70% parameter. Bukankah turunnya skor hanya karena kapasitas model berkurang?** · P3 · S15, S16

Kekhawatiran ini sah, dan kami mencatatnya sebagai keterbatasan, karena lengan tanpa Bi-LSTM memang jauh lebih kecil (331.557 parameter). Ada petunjuk bahwa konteks itu sendiri berperan: pada GBDT, yang kapasitasnya tidak berubah, menambahkan fitur ±2 *epoch* tetangga menaikkan skor dari 76,6 ke 79,2. Uji yang tuntas adalah lengan tanpa konteks dengan jumlah parameter yang disamakan, dan ini ada di daftar langkah berikutnya.

**14. Mengapa *focal loss* tidak membantu, padahal kelasnya tidak seimbang?** · P3 · S15, S21

Sesudah *trimming*, ketimpangan kelas jauh berkurang. Pada desain 2×2, γ = 2 justru −0,44 (*p* = 0,231). Yang menggeser profil kesalahan adalah bobot kelas, bukan γ.

**15. Mengapa ablasi hanya pada 20 subjek?** · P2 · S15, S22

Satu lengan ablasi pada SC-20 sudah memerlukan 60 model (3 *seed* × 20 *fold*), dan seluruh ablasi menghabiskan sekitar 13,6 jam GPU. Konsekuensinya, hasil ablasi berlaku untuk 20 subjek muda, dan efek di bawah sekitar 1 poin tidak terdeteksi. Mengulang ablasi pada 78 subjek adalah langkah pertama penelitian lanjutan.

**16. Apakah ST benar-benar "eksternal"?** · P3 · S18, S21

Hanya sebagian. ST berasal dari basis data yang sama, tetapi perangkat, subjek, dan kondisinya berbeda, dan model tidak disetel sama sekali pada data itu. Uji di pusat tidur lain dengan montase dan pakar yang berbeda masih diperlukan.

**17. Mengapa skor pada malam temazepam justru sedikit naik?** · P3 · S19

Kenaikan +2,33 tidak bermakna (*p* Holm = 0,529). Salah satu kemungkinannya adalah komposisi tahap: pada malam temazepam, porsi Wake dan N1, dua kelas yang sulit, sedikit lebih rendah, dan N3 lebih mudah dikenali (sensitivitas N3 80,8% → 88,8%). Karena itu yang lebih penting dilihat adalah pergeseran jenis kesalahan, bukan skor rata-rata.

**18. Pergeseran REM → N2: apakah modelnya yang salah, atau pakarnya?** · P3 · S19, S21, S29

Menurut pakar, porsi REM per subjek tidak berubah (+0,38 poin persentase, *p* = 0,750), sedangkan porsi REM yang dibaca model sebagai N2 naik pada 16 dari 22 subjek. Pola ini juga muncul pada GBDT dan model EEG saja, sehingga kemungkinan besar terkait perubahan sinyal di bawah obat, bukan kekhasan satu model. Analisis ini eksploratif, dan dugaan mekanisme lewat aktivitas *spindle* belum kami uji.

**19. Mengapa pembagian acak menaikkan skor CNN lebih besar daripada GBDT?** · P3 · S17, S21

Kenaikannya +10,2 pada CNN dan +7,0 pada GBDT, tetapi kebocoran hanya diukur dengan satu *seed*, sehingga selisih keduanya tidak diuji. Ada dua penjelasan yang belum bisa dipisahkan: kapasitas CNN yang lebih besar untuk mengingat, atau jangkauan konteksnya (20 *epoch*, dibandingkan ±2 pada GBDT).

---

## Pertanyaan tentang pembagian kerja

Bila ditanya siapa mengerjakan apa, jawab sesuai pembagian peran yang ditetapkan kelompok di Tahap 7. Bagian ini dilengkapi setelah data peran tersedia.
