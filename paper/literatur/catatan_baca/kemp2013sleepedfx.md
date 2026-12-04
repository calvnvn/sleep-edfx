# kemp2013sleepedfx

- **Rujukan (gaya IEEE):** B. Kemp, A. Zwinderman, B. Tuk, H. Kamphuisen, dan J. Oberyé, "Sleep-EDF Database Expanded (version 1.0.0)," PhysioNet, 2013. [Daring]. Tersedia: https://physionet.org/content/sleep-edfx/1.0.0/, doi: 10.13026/C2X676.
- **DOI:** 10.13026/C2X676 | **Crossref:** tidak berlaku. DOI ini terdaftar di DataCite, bukan Crossref (API Crossref tidak mengembalikan rekaman). Metadata DataCite: judul "The Sleep-EDF Database [Expanded]"; pencipta Kemp, Bastiaan; Zwinderman, Aeilko; Tuk, Bert; Kamphuisen, Hilbert; Oberyé, Josefien; penerbit physionet.org; jenis *Dataset*; `publicationYear` 2018; URL https://physionet.org/content/sleep-edfx/. Halaman PhysioNet sendiri menulis judul "Sleep-EDF Database Expanded", *creator* Bob Kemp, "Published Oct. 24, 2013", "Version 1.0.0".
- **Akses yang dibaca:** halaman dataset PhysioNet https://physionet.org/content/sleep-edfx/1.0.0/ (dibaca 3 Desember 2026); halaman https://physionet.org/about/content/ untuk sitasi standar PhysioNet; API DataCite untuk metadata DOI.
- **Status:** [B] dibaca dari sumber asli.
- **Data dan protokol:** (semua dari halaman dataset)
  - Total 197 PSG semalam penuh beserta hipnogram: 153 berkas SC dan 44 berkas ST.
  - **Sleep Cassette (SC):** diperoleh dari studi 1987–1991 tentang efek usia pada tidur, pada orang Kaukasia sehat berusia 25–101 tahun tanpa obat terkait tidur. Dua PSG masing-masing sekitar 20 jam direkam selama dua periode siang–malam berturut-turut di rumah subjek, dengan perekam kaset portabel sementara subjek menjalani aktivitas normal. Jumlah subjek SC **tidak** dinyatakan di halaman (rincian ada di berkas lembar kerja subjek yang tidak dibaca). Malam pertama subjek 36 dan 52 serta malam kedua subjek 13 hilang karena kaset atau *laserdisk* rusak. Pola nama berkas SC4ssNEO-PSG.edf (ss = nomor subjek, N = malam).
  - **Sleep Telemetry (ST):** diperoleh dari studi 1994 tentang efek temazepam pada tidur, pada 22 laki-laki dan perempuan Kaukasia tanpa obat lain. Kalimat halaman: subjek mengalami kesulitan ringan untuk mulai tidur tetapi selain itu sehat. PSG sekitar 9 jam direkam di rumah sakit selama dua malam, satu malam sesudah asupan temazepam dan satu malam sesudah plasebo. **Dosis temazepam tidak disebutkan** di halaman. Usia subjek ST tidak disebutkan di halaman.
  - **Penilaian tahap:** hipnogram dinilai manual oleh teknisi terlatih (huruf kedelapan nama berkas hipnogram menandai teknisi) menurut manual Rechtschaffen dan Kales 1968, tetapi berdasarkan EEG Fpz-Cz/Pz-Oz, bukan C4-A1/C3-A2. Label: W, R, 1, 2, 3, 4, M (*movement time*), dan ? (tidak dinilai).
  - **Riwayat versi:** versi 0 (2002, subset kecil); versi 1 (2013, 61 PSG); versi 2 (Maret 2018, 197 PSG). Label halaman tetap "Version 1.0.0" meskipun isinya 197 PSG; tahun 2018 di DataCite kemungkinan mencerminkan perluasan ini.
  - **Lisensi dan akses:** Open Data Commons Attribution License v1.0 (ODC-By 1.0); siapa pun boleh mengakses berkas selama mematuhi lisensi. Ukuran total tak terkompresi 8,1 GB.
- **Masukan:** SC: EEG Fpz-Cz dan Pz-Oz serta EOG horizontal disampel 100 Hz; EMG submental diproses (*high-pass*, rektifikasi, *low-pass*) menjadi *envelope* dalam µV rms dan disampel 1 Hz; respirasi oronasal, suhu rektal, dan penanda kejadian 1 Hz (respirasi dan suhu disebut "sering" ada). ST: EOG, EMG, dan EEG disampel 100 Hz; penanda kejadian 1 Hz (tekanan tombol menghasilkan defleksi dua detik untuk identifikasi unit telemetri atau galat tautan); sinyal yang tidak direkam dihapus dari berkas ST*PSG.edf. Halaman tidak menyebut EMG ST berupa *envelope*.
- **Arsitektur:** tidak berlaku.
- **Ketimpangan kelas:** tidak berlaku.
- **Hasil (dengan lokasi):** tidak berlaku (halaman deskripsi data).
- **Sitasi yang diminta halaman:**
  1. Publikasi asli: Kemp, Zwinderman, Tuk, Kamphuisen, Oberyé (2000), *IEEE-BME* 47(9):1185–1194 (lihat `kemp2000analysis`).
  2. Sitasi standar PhysioNet: per 3 Desember 2026 halaman dataset menampilkan Pollard, Moody, Lehman, Gow, Fernandes, Xie, Johnson, Mark, Heldt (2026), "PhysioNet as a global platform for biomedical research," *Nature Health*, doi 10.1038/s44360-026-00096-z (Crossref: vol. 1, no. 8, hlm. 792–795, terbit 26 Maret 2026). Kata "Goldberger" tidak muncul di halaman dataset. Halaman umum *Suggested Citation* PhysioNet masih menyebut Goldberger dkk. 2000 (lihat `goldberger2000physiobank`).
  3. Halaman juga mencantumkan rujukan latar: Mourtazaev dkk. 1995, Rechtschaffen dan Kales 1968, van Sweden dkk. 1990, Kemp dkk. 1992, Kemp dan Olivan (*Clin. Neurophysiol.* 114), Kemp 1987 (disertasi), Kemp dkk. 1993; tidak satu pun diberi DOI di halaman.
- **Klaim yang dapat dipakai makalah:** deskripsi subjek SC dan ST, lama rekaman, kanal dan laju sampel, EMG SC berupa *envelope* 1 Hz, penilaian R&K oleh teknisi berdasarkan Fpz-Cz/Pz-Oz, dan lisensi ODC-By 1.0, semuanya dengan rujukan ke halaman ini. Kutipan langsung: "mild difficulty falling asleep but were otherwise healthy".
- **Perbedaan dengan dokumen kelompok:**
  1. P3 menyebut subjek ST "pasien insomnia"; halaman hanya menyatakan kesulitan ringan memulai tidur dan selain itu sehat. Jangan menulis "insomnia".
  2. P3 menyebut "temazepam 20 mg"; dosis tidak dinyatakan di halaman ini (dan tidak di abstrak Kemp 2000). Hapus angka dosis atau cari sumber primer lain.
  3. Lisensi ODC-By 1.0: cocok.
  4. Sitasi standar PhysioNet di halaman dataset kini Pollard dkk. 2026, bukan Goldberger dkk. 2000; matriks literatur perlu diperbarui.
  5. Jumlah subjek SC (mis. "78") tidak ada di halaman; rujuk ke berkas subjek atau hitungan proyek, bukan ke halaman ini.
  6. Tahun: halaman menulis 2013 (v1.0.0), DataCite menulis 2018. Kunci memakai 2013; pakai satu tahun secara konsisten dan sebutkan tanggal akses.
  7. Daftar pustaka halaman menulis judul van Sweden dkk. dengan "C4-A1/C3-A2", padahal judul terbit hanya "C4-A1" (lihat `vansweden1990alternative`).
- **BibTeX:**
  ```bibtex
  @misc{kemp2013sleepedfx, author={Kemp, Bastiaan and Zwinderman, Aeilko and Tuk, Bert and Kamphuisen, Hilbert and Obery{\'e}, Josefien}, title={{Sleep-EDF} Database Expanded (version 1.0.0)}, howpublished={PhysioNet, \url{https://physionet.org/content/sleep-edfx/1.0.0/}}, year={2013}, doi={10.13026/C2X676}, note={Lisensi ODC-By 1.0; diakses 3 Desember 2026}}
  ```
