"""Spesifikasi dek v2 (navy, tata letak bebas) -> operasi edit-design Canva per halaman.
Keluaran: paper/slides/v2/ops/pNN_add.json (operasi tambah) dan pNN_fmt.json (format teks,
berurutan sesuai teks yang ditambahkan). Juga paper/slides/v2/isi_slide_v2.md."""
import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASET = ROOT / "slides" / "v2" / "aset"
OPS = ROOT / "slides" / "v2" / "ops"
OPS.mkdir(parents=True, exist_ok=True)
IDS = dict(l.split(" ", 1) for l in (ROOT / "slides" / "v2" / "canva_id.txt").read_text().splitlines())
IDS = {k: json.loads(v)["mediaId"] for k, v in IDS.items()}

NAVY, AKSEN, TEKS, ABU, MUDA, MUDA2 = "#14284B", "#2F6DB5", "#1E2633", "#5B6677", "#EEF3FA", "#C9D8EE"
PAGE = {1: "PB3mnMRYZ868Rs1H", 2: "PB0Cnfn2zws6hm8Y", 3: "PBKxbKF4DYnrYd3q", 4: "PB5JXpqsyLHJ1s4z",
        5: "PBfrmLWFbRYbq07z", 6: "PB18MjPtrB77rJDY", 7: "PBVTLJ6X6BH2ZYq5", 8: "PBVXXBBgdyylMcqX",
        9: "PBKBsNnc5pZQSt2y", 10: "PBC3pkvDLz7dfnj1", 11: "PBgr4hSfCBYGcBl2", 12: "PBHrYGyTydJVHtWp",
        13: "PBzmmlk7BQ9mz9wr", 14: "PBhw0GsmgQ6r9Kgb", 15: "PBdmQylYWjCRsmRg", 16: "PBGPjdydYVH3d8mt",
        17: "PBDrrSfdsQcx7Trf", 18: "PBRhtPvzgmqTcbq5", 19: "PBQPm7bNFTrjdj99", 20: "PBQJcYvznRYCHd5B",
        21: "PBYbz0gtnSD6By1w", 22: "PBDGnlWJP3RrsrLR", 23: "PBN3K33Zkq6NZtbN", 24: "PBVX36VXYR4ff0XS",
        25: "PBY5j6lTtRVqp68R", 26: "PB4KB1qqD74cpBjT", 27: "PBptbBzHpPKYgsxX"}
NUTAMA = 19
RECT = "M0 0 H100 V100 H0 Z"


class Hal:
    def __init__(self, n):
        self.n, self.pid, self.add, self.fmt, self.md, self.notes = n, PAGE[n], [], [], [], ""

    def kotak(self, x, y, w, h, warna):
        self.add.append({"type": "insert_shape", "page_id": self.pid, "top": y, "left": x, "width": w,
                         "height": h, "path": RECT, "view_box_width": 100, "view_box_height": 100,
                         "color": warna})

    def teks(self, x, y, w, t, size=26, warna=TEKS, bold=False, italic=False, lh=1.3, align="start",
             daftar=False):
        self.add.append({"type": "add_text", "page_id": self.pid, "text": t, "top": y, "left": x, "width": w})
        f = {"font_size": size, "color": warna, "font_weight": "bold" if bold else "normal",
             "font_style": "italic" if italic else "normal", "line_height": lh, "text_align": align}
        if daftar:
            f.update(list_level=1, list_marker="disc")
        self.fmt.append({"teks": t[:30], "formatting": f})

    def gambar(self, nama, x, y, w=None, h=None, alt=""):
        W, H = Image.open(ASET / nama).size
        if w is None:
            w = round(h * W / H)
        if h is None:
            h = round(w * H / W)
        self.add.append({"type": "insert_fill", "page_id": self.pid, "asset_type": "image",
                         "asset_id": IDS[nama], "alt_text": alt or nama, "left": x, "top": y,
                         "width": w, "height": h})
        self.md.append(f"- Visual: `aset/{nama}` ({w} × {h} px di slide)")
        return y + h

    def catatan(self, t):
        self.add.append({"type": "replace_speaker_notes", "page_id": self.pid, "notes": t})
        self.notes = t

    def kepala(self, bagian, judul):
        self.teks(96, 50, 1400, bagian, 22, AKSEN, bold=True, lh=1.2)
        self.teks(96, 82, 1728, judul, 44, NAVY, bold=True, lh=1.15)
        self.kotak(96, 152, 1728, 3, NAVY)
        self.teks(96, 1026, 1400, "Kelompok 8 · Klasifikasi Tahap Tidur Otomatis · (IF542-F) Deep Learning", 18, ABU, lh=1.2)
        self.teks(1624, 1026, 200, f"{self.n}" if self.n <= NUTAMA else "Cadangan", 18, ABU, lh=1.2, align="end")
        self.md.append(f"## Slide {self.n} · {judul}\n\n_{bagian}_\n")

    def sumber(self, x, y, w, t):
        self.teks(x, y, w, t, 19, ABU, italic=True, lh=1.3)
        self.md.append(f"- Keterangan: {t}")

    def poin(self, x, y, w, butir, size=26, warna=TEKS, lh=1.35):
        self.teks(x, y, w, "\n".join(butir), size, warna, lh=lh, daftar=True)
        self.md += [f"- {b}" for b in butir]

    def sorot(self, x, y, w, h, t, size=25):
        self.kotak(x, y, w, h, MUDA)
        self.kotak(x, y, 8, h, NAVY)
        self.teks(x + 32, y + 22, w - 56, t, size, NAVY, bold=True, lh=1.3)
        self.md.append(f"- **Sorotan:** {t}")

    def kartu(self, x, y, w, h, angka, ket, size=60):
        self.kotak(x, y, w, h, MUDA)
        self.teks(x + 32, y + 26, w - 64, angka, size, NAVY, bold=True, lh=1.1)
        self.teks(x + 32, round(y + 40 + size * 1.2), w - 64, ket, 23, TEKS, lh=1.3)
        self.md.append(f"- **{angka}**: {ket}")

    def simpan(self):
        (OPS / f"p{self.n:02d}_add.json").write_text(json.dumps(self.add, ensure_ascii=False), encoding="utf-8")
        (OPS / f"p{self.n:02d}_fmt.json").write_text(json.dumps(self.fmt, ensure_ascii=False), encoding="utf-8")


H = []

# ---------------------------------------------------------------- 2 Latar belakang dan pertanyaan
h = Hal(2); h.kepala("1 · PENDAHULUAN", "Latar Belakang dan Pertanyaan Penelitian")
h.teks(96, 196, 800, "Latar belakang", 30, NAVY, bold=True)
h.poin(96, 256, 800, [
    "Tahap tidur (Wake, N1, N2, N3, REM) dinilai manual oleh pakar untuk setiap epoch 30 detik: padat karya dan lambat.",
    "Kesepakatan antarpakar terbatas: 82,6% secara umum, hanya 63,0% untuk N1 (Rosenberg & Van Hout, 2013).",
    "Banyak model deep learning melaporkan skor tinggi, tetapi sebagian dievaluasi dengan pembagian data yang bocor dan jarang diuji pada data dari perangkat lain."])
h.teks(980, 196, 844, "Pertanyaan penelitian", 30, NAVY, bold=True)
h.sorot(96, 600, 800, 160, "Tujuan: membangun model CNN multi-cabang + Bi-LSTM untuk lima tahap tidur dan mengevaluasinya secara terkontrol, per subjek, serta pada data eksternal.", size=24)
qs = [("P1", "Apakah CNN + Bi-LSTM lebih baik daripada baseline fitur buatan tangan bila dinilai per subjek?"),
      ("P2", "Komponen mana yang berpengaruh: konteks waktu, fungsi loss, bobot kelas, atau jumlah sinyal?"),
      ("P3", "Seberapa besar skor menggelembung bila data dibagi acak per epoch (kebocoran data)?"),
      ("P4", "Apakah model tetap akurat pada data dari perangkat lain dan di bawah obat tidur?")]
for i, (k, q) in enumerate(qs):
    y = 256 + i * 172
    h.kotak(980, y, 844, 150, MUDA); h.kotak(980, y, 8, 150, NAVY)
    h.teks(1012, y + 48, 90, k, 40, NAVY, bold=True, lh=1.1)
    h.teks(1110, y + 30, 690, q, 25, TEKS, lh=1.35)
    h.md.append(f"- **{k}** {q}")
h.catatan("Penilaian tahap tidur memberi satu label untuk setiap potongan 30 detik rekaman tidur, yang disebut epoch. "
          "Di klinik pekerjaan ini manual, lambat, dan tidak sepenuhnya konsisten: pada program reliabilitas AASM dengan lebih dari 2.500 penilai, "
          "kesepakatan dengan skor mayoritas 82,6%, dan untuk N1 hanya 63%. Itu plafon realistis untuk model otomatis. "
          "Literatur deep learning melaporkan skor tinggi, tetapi protokol evaluasinya sering berbeda atau bocor. "
          "Karena itu kami merumuskan empat pertanyaan: P1 apakah model lebih baik per subjek, P2 komponen apa yang berpengaruh, "
          "P3 seberapa besar efek kebocoran, dan P4 apakah model tahan pada perangkat lain dan obat tidur.")
H.append(h)

# ---------------------------------------------------------------- 3 Data
h = Hal(3); h.kepala("2 · DATA", "Data: PhysioNet Sleep-EDF Expanded (notebook 01)")
y = h.gambar("t_data.png", 96, 190, w=1728, alt="Tabel himpunan data SC-78, SC-20, ST")
h.poin(96, y + 40, 760, [
    "Sinyal: EEG Fpz-Cz dan Pz-Oz, EOG horizontal, EMG dagu.",
    "Label pakar per epoch 30 detik (aturan R&K), dipetakan ke 5 tahap AASM.",
    "Sleep Cassette (SC): evaluasi utama. Sleep Telemetry (ST): perangkat lain, plasebo dan temazepam.",
    "ST tidak pernah dipakai untuk melatih atau memilih model."], size=25)
y2 = h.gambar("nb01_class_share_before_after.png", 930, y + 30, w=894, alt="Porsi kelas sebelum dan sesudah trimming")
h.sorot(96, 720, 760, 190, "Rekaman SC ±22 jam, sebagian besar terjaga. Kami hanya menyimpan ±30 menit sebelum dan sesudah periode tidur: porsi Wake turun dari 68,8% menjadi 33,7%.")
h.sumber(930, y2 + 8, 894, "Notebook 01_eda: porsi kelas SC-78 sebelum (abu-abu) dan sesudah trimming ±30 menit (biru).")
h.catatan("Kami memakai Sleep-EDF Expanded dari PhysioNet. Tabel ini sama dengan Tabel 1 di makalah. "
          "SC-78 berisi 153 rekaman dari 78 subjek berusia 25 sampai 101 tahun dan dipakai untuk evaluasi utama. "
          "SC-20 adalah 20 subjek pertama, dipakai untuk pengembangan dan ablasi. "
          "ST berisi 22 subjek dari perangkat lain, masing-masing satu malam plasebo dan satu malam temazepam; data ini hanya dipakai sekali di akhir sebagai uji eksternal. "
          "Grafik di kanan adalah keluaran notebook EDA: rekaman SC berdurasi sekitar 22 jam sehingga didominasi Wake; setelah trimming, porsi Wake turun dari 68,8% ke 33,7%.")
H.append(h)

# ---------------------------------------------------------------- 4 Alur penelitian
h = Hal(4); h.kepala("3 · METODE", "Alur Penelitian")
y = h.gambar("g1_pipeline.png", 96, 200, w=1728, alt="Diagram alur penelitian dari data ke evaluasi")
h.sorot(96, y + 40, 1728, 110, "Semua pilihan model dikunci pada data SC. Data ST baru dibuka sekali di akhir, tanpa penyetelan apa pun (zero-shot).")
h.sumber(96, y + 165, 1728, "Diagram alur penelitian (Gambar 1 makalah). Notebook 01–06: SC; notebook 07–08: ST.")
h.catatan("Ini alur kerja kami, sama dengan Gambar 1 di makalah. Baris atas: data Sleep Cassette diberi label per epoch, di-trimming, difilter, dan dinormalisasi, "
          "lalu dipakai untuk baseline GBDT dan CNN + Bi-LSTM, dievaluasi dengan validasi silang per subjek. "
          "Baris bawah: data Sleep Telemetry diolah dengan cara yang identik, lalu model akhir yang konfigurasinya sudah beku diuji tanpa penyetelan. "
          "Delapan notebook mengikuti urutan ini.")
H.append(h)

# ---------------------------------------------------------------- 5 Pre-processing
h = Hal(5); h.kepala("3 · METODE", "Pre-processing Sinyal (notebook 02)")
h.poin(96, 196, 760, [
    "Label R&K → AASM (N3 + N4 → N3); epoch tak dinilai diberi −1 dan tidak dihitung.",
    "Trimming ±30 menit di sekitar periode tidur: porsi Wake turun dari 68,8% ke 33,7%.",
    "Filter 0,3–35 Hz untuk EEG dan EOG.",
    "Robust scaling per rekaman; EMG ditransformasi arcsinh.",
    "Pemeriksaan mutu sinyal: tersisa 195.469 epoch berlabel di SC-78."], size=25)
h.sorot(96, 540, 760, 170, "Saat REM, EMG hampir datar (atonia otot), sedangkan EEG mirip N1/N2. Itu sebabnya model memakai EOG dan EMG, bukan EEG saja.", size=24)
y = h.gambar("nb02_normalised_signals_by_stage_SC4001E.png", 900, 180, w=924, alt="Sinyal satu epoch Wake, N3, REM setelah pre-processing")
h.sumber(900, y + 8, 924, "Notebook 02_preprocessing: satu epoch Wake, N3, dan REM (SC4001E) sesudah pre-processing. Baris: EEG Fpz-Cz, EEG Pz-Oz, EOG, EMG.")
h.catatan("Notebook 02 mengubah rekaman mentah menjadi epoch yang siap dipakai. Label lama R&K dipetakan ke AASM, N3 dan N4 digabung. "
          "Rekaman di-trimming 30 menit sebelum dan sesudah periode tidur. Sinyal difilter 0,3 sampai 35 hertz dan dinormalisasi per rekaman, karena skala mentah antar-rekaman bisa berbeda beberapa kali lipat. "
          "Hasilnya 195.469 epoch berlabel. Grafik kanan adalah keluaran notebook: perhatikan EMG di baris paling bawah, hampir datar saat REM. "
          "Pola inilah yang membuat EOG dan EMG penting untuk membedakan REM.")
H.append(h)

# ---------------------------------------------------------------- 6 Baseline
h = Hal(6); h.kepala("3 · METODE", "Baseline: Gradient Boosting dengan Fitur Buatan Tangan (notebook 03)")
h.poin(96, 196, 840, [
    "33 fitur per epoch: 12 per kanal EEG (daya relatif enam pita, Hjorth, kurtosis), 5 fitur EOG, 4 fitur EMG.",
    "Fitur ±2 epoch tetangga ditambahkan: 165 kolom (konteks pendek)."], size=25)
h.poin(984, 196, 840, [
    "HistGradientBoosting dengan bobot kelas; fold per subjek sama dengan CNN.",
    "Macro-F1: 79,2 (SC-20) dan 76,5 (SC-78). Baseline ini sengaja dibuat kuat."], size=25)
y = h.gambar("nb03_feature_importance.png", 165, 420, w=1590, alt="Kepentingan fitur baseline GBDT")
h.sumber(165, y + 8, 1590, "Notebook 03_baseline: penurunan macro-F1 bila fitur diacak. Kiri: per sinyal; kanan: 12 fitur terpenting.")
h.catatan("Sebagai pembanding, kami membangun baseline yang kuat, bukan yang lemah. Ada 33 fitur buatan tangan per epoch, ditambah fitur dua epoch sebelum dan sesudahnya, sehingga baseline juga punya sedikit konteks. "
          "Model gradient boosting ini mencapai macro-F1 79,2 di SC-20 dan 76,5 di SC-78. "
          "Grafik dari notebook 03 menunjukkan sinyal yang paling diandalkan: EEG Fpz-Cz dan Pz-Oz, lalu EOG, dan terakhir EMG.")
H.append(h)

# ---------------------------------------------------------------- 7 Arsitektur
h = Hal(7); h.kepala("3 · METODE", "Arsitektur CNN Multi-Cabang + Bi-LSTM (notebook 04)")
y = h.gambar("g2_arsitektur.png", 96, 180, h=820, alt="Diagram arsitektur CNN multi-cabang dan Bi-LSTM")
h.teks(1000, 196, 824, "Cara kerja", 30, NAVY, bold=True)
h.poin(1000, 256, 824, [
    "Setiap sinyal punya cabang CNN sendiri. EEG dan EOG memakai dua ukuran kernel (50 dan 400 sampel) untuk pola cepat dan lambat.",
    "Keluaran tiga cabang digabung: 224 fitur per epoch.",
    "Bi-LSTM dua arah membaca 20 epoch berurutan (10 menit), lalu memberi label untuk setiap epoch.",
    "1.089.477 parameter; 69,6% di Bi-LSTM.",
    "Pelatihan: AdamW, cross-entropy tanpa bobot, penghentian dini pada macro-F1 subjek validasi."], size=25)
h.catatan("Model kami punya dua bagian. Bagian pertama tiga cabang CNN, satu untuk setiap jenis sinyal. Cabang EEG dan EOG memakai dua ukuran kernel: kernel kecil menangkap pola cepat seperti spindle, kernel besar menangkap gelombang lambat. "
          "Hasilnya 224 angka per epoch. Bagian kedua Bi-LSTM, yang membaca 20 epoch berturut-turut atau sekitar 10 menit dari dua arah, mirip pakar yang melihat epoch sebelum dan sesudahnya. "
          "Total sekitar 1,09 juta parameter. Model dilatih dengan AdamW dan dihentikan dini berdasarkan subjek validasi, bukan subjek uji.")
H.append(h)

# ---------------------------------------------------------------- 8 Protokol evaluasi
h = Hal(8); h.kepala("3 · METODE", "Protokol Evaluasi")
y = h.gambar("s5_fold.png", 96, 190, w=1728, alt="Skema satu fold validasi silang per subjek")
h.sumber(96, y + 6, 1728, "Skema satu fold SC-78: setiap kotak = satu subjek. Subjek uji tidak pernah terlihat saat pelatihan.")
h.poin(96, y + 70, 860, [
    "Validasi silang per subjek: 10 fold (SC-78), 20 fold (SC-20).",
    "Subjek validasi terpisah untuk penghentian dini; fold uji tidak dipakai untuk memilih apa pun.",
    "Setiap konfigurasi diulang dengan 3 seed.",
    "Metrik: macro-F1 (utama), κ Cohen, F1 per kelas.",
    "Uji per subjek: IK bootstrap 95% (10.000 ulangan), Wilcoxon berpasangan, koreksi Holm."], size=25)
h.teks(1000, y + 70, 824, "Skala eksperimen", 30, NAVY, bold=True)
h.gambar("t_skala.png", 1000, y + 126, w=824, alt="Tabel skala eksperimen")
h.sorot(96, 790, 1728, 140, "Mengapa per subjek? Epoch berurutan dari orang yang sama sangat mirip. Bila tersebar ke data latih dan uji, model bisa mengenali orangnya, bukan tahap tidurnya (dibuktikan di slide 15).")
h.catatan("Cara menilai menentukan angka, jadi kami menilai per subjek. Pada setiap fold, subjek uji tidak pernah terlihat saat pelatihan, dan penghentian dini memakai subjek validasi yang terpisah. "
          "Setiap konfigurasi diulang tiga seed. Selain angka gabungan, kami membandingkan model per subjek dengan interval kepercayaan bootstrap, uji Wilcoxon, dan koreksi Holm untuk perbandingan ganda. "
          "Totalnya 787 model dilatih dan sekitar 238 ribu epoch dinilai.")
H.append(h)

# ---------------------------------------------------------------- 9 Hasil utama
h = Hal(9); h.kepala("4 · HASIL", "Hasil Utama: CNN + Bi-LSTM vs Baseline (notebook 04 dan 05)")
y = h.gambar("t_hasil_utama.png", 96, 190, w=1728, alt="Tabel hasil utama SC-20 dan SC-78")
yy = y + 50
h.kartu(96, yy, 544, 250, "78,0 vs 76,5", "Macro-F1 SC-78 (CNN vs GBDT); κ 0,774 vs 0,739")
h.kartu(688, yy, 544, 250, "48 dari 78", "subjek lebih baik dengan CNN (Wilcoxon p = 0,005)")
h.kartu(1280, yy, 544, 250, "+1,06", "rerata selisih per subjek; IK 95% [−0,26; 2,29] memuat nol, jadi belum terbukti")
h.teks(96, yy + 290, 1728, "Jawaban P1: CNN + Bi-LSTM unggul secara gabungan dan pada mayoritas subjek, tetapi beberapa kegagalan besar membuat rerata per subjek belum bermakna.", 25, NAVY, bold=True)
h.catatan("Tabel ini sama dengan Tabel 2 di makalah. Di SC-78, CNN + Bi-LSTM mencapai macro-F1 78,0 dibanding 76,5, dan kappa 0,774 dibanding 0,739. "
          "Dinilai per subjek, CNN lebih baik pada 48 dari 78 subjek, bermakna dengan uji Wilcoxon. Namun rerata selisih per subjek +1,06 dengan interval yang masih memuat nol, jadi kami tidak mengklaim unggul pasti. "
          "Penyebabnya beberapa subjek dengan kegagalan besar, yang akan terlihat di slide berikutnya.")
H.append(h)

# ---------------------------------------------------------------- 10 Per subjek
h = Hal(10); h.kepala("4 · HASIL", "SC-78: Macro-F1 per Subjek (notebook 05)")
y = h.gambar("nb05_cnn_sc78_per_subject.png", 96, 180, w=1728, alt="Macro-F1 per subjek CNN vs baseline dan selisih terhadap usia")
h.sumber(96, y + 6, 1728, "Notebook 05_cnn_bilstm_sc78. Kiri: titik di atas garis = CNN lebih baik untuk subjek itu (warna = kelompok usia). Kanan: selisih CNN − GBDT terhadap usia.")
h.sorot(96, y + 60, 1728, 100, "Tiga subjek gagal besar (36, 17, 25: −25,0; −15,4; −15,3 poin) menarik rerata ke bawah. Skor kedua model menurun pada subjek lebih tua.", size=24)
h.catatan("Ini keluaran notebook 05. Setiap titik adalah satu subjek. Di grafik kiri, titik di atas garis diagonal berarti CNN lebih baik untuk subjek itu; sebagian besar titik ada di atas garis. "
          "Tetapi ada beberapa titik jauh di bawah, misalnya subjek 36 yang turun 25 poin. Kegagalan seperti ini yang membuat rerata per subjek belum bermakna. "
          "Grafik kanan menunjukkan selisihnya terhadap usia; tidak ada pola usia yang jelas pada selisih, tetapi skor absolut kedua model menurun pada subjek yang lebih tua.")
H.append(h)

# ---------------------------------------------------------------- 11 Konfusi
h = Hal(11); h.kepala("4 · HASIL", "SC-78: Matriks Konfusi (notebook 05)")
y = h.gambar("nb05_cnn_sc78_confusion.png", 96, 180, w=1728, alt="Matriks konfusi SC-78 GBDT, CNN, dan selisih")
h.sumber(96, y + 6, 1728, "Notebook 05_cnn_bilstm_sc78. Kiri: GBDT; tengah: CNN + Bi-LSTM (rerata 3 seed); kanan: selisih. Nilai = % per baris (label pakar).")
h.poin(96, y + 66, 1728, [
    "CNN lebih baik pada N2 (77% → 87%) dan Wake (89% → 92%).",
    "CNN lebih sering membaca N3 sebagai N2 (14% → 26%); GBDT memakai bobot kelas, CNN tidak.",
    "N1 tetap tersulit untuk kedua model: tertukar dengan Wake dan N2, pola yang sama dengan ketidaksepakatan pakar."], size=25)
h.catatan("Matriks konfusi dari notebook 05, dibaca per baris: dari semua epoch yang menurut pakar N2, berapa persen yang ditebak N2. "
          "CNN lebih baik pada N2 dan Wake. Sebaliknya CNN lebih sering menebak N3 sebagai N2, karena baseline memakai bobot kelas sedangkan CNN tidak. "
          "N1 tetap paling sulit untuk kedua model, dan kesalahannya mirip ketidaksepakatan antarpakar.")
H.append(h)

# ---------------------------------------------------------------- 12 Literatur
h = Hal(12); h.kepala("4 · HASIL", "Posisi terhadap Literatur (SC-78, validasi per subjek)")
h.gambar("t_literatur.png", 96, 200, w=1190, alt="Tabel perbandingan dengan literatur")
h.teks(1340, 196, 484, "Temuan", 30, NAVY, bold=True)
h.poin(1340, 256, 484, [
    "Macro-F1 78,0: setara dengan model terbitan, tidak jelas unggul.",
    "F1-N1 52,7: termasuk kelompok atas.",
    "Angka antarbaris tidak sepenuhnya sebanding: jumlah fold, sinyal masukan, dan cara memilih titik henti berbeda."], size=25)
h.catatan("Tabel ini sama dengan Tabel 6 di makalah, diurutkan menurut macro-F1, hanya studi yang memakai validasi per subjek pada SC-78. "
          "Model kami di 78,0, setara dengan model terbitan. Untuk N1, kelas tersulit, F1 kami 52,7 dan termasuk kelompok atas. "
          "Kami tidak mengklaim unggul karena protokolnya berbeda: beberapa studi memakai lima fold, sebagian hanya EEG, dan beberapa memilih titik henti dengan fold uji, yang ditandai huruf c.")
H.append(h)

# ---------------------------------------------------------------- 13 Ablasi tabel
h = Hal(13); h.kepala("4 · HASIL", "Ablasi pada SC-20 (notebook 06)")
h.gambar("t_ablasi.png", 96, 190, w=1200, alt="Tabel ablasi SC-20")
h.teks(1350, 196, 474, "Temuan", 30, NAVY, bold=True)
h.poin(1350, 256, 474, [
    "Hanya menghapus Bi-LSTM yang bermakna: −2,34 poin; 3 dari 20 subjek lebih baik tanpanya.",
    "Jendela 10, 20, atau 30 epoch: hasil sama.",
    "Focal loss dan bobot kelas tidak membantu.",
    "EEG saja −1,75; tidak bermakna setelah Holm."], size=23)
h.catatan("Notebook 06 menguji sembilan variasi di SC-20, masing-masing tiga seed, dibandingkan per subjek dengan model referensi. "
          "Hanya satu yang bermakna setelah koreksi Holm: tanpa Bi-LSTM skor turun 2,34 poin, dan hanya 3 dari 20 subjek yang lebih baik tanpanya. "
          "Panjang jendela 10, 20, atau 30 epoch hasilnya sama. Focal loss dan bobot kelas tidak membantu. Memakai EEG saja turun 1,75 poin, tetapi tidak bermakna setelah koreksi. "
          "Jawaban P2: komponen kuncinya adalah konteks waktu.")
H.append(h)

# ---------------------------------------------------------------- 14 Ablasi gambar
h = Hal(14); h.kepala("4 · HASIL", "Ablasi: Peran Konteks Waktu (notebook 06)")
y = h.gambar("nb06_ablation_context.png", 140, 180, w=1640, alt="Macro-F1 terhadap panjang konteks dan fragmentasi hipnogram")
h.sumber(140, y + 6, 1640, "Notebook 06_ablasi_sc20. Kiri: macro-F1 uji terhadap jumlah epoch yang dilihat model (garis putus: GBDT). Kanan: pergantian tahap per jam (cnn_only = tanpa Bi-LSTM; ce = referensi 20 epoch).")
h.sorot(96, y + 90, 1728, 110, "Tanpa konteks, model berganti tahap 19,5 kali per jam (pakar 12,3). Dengan Bi-LSTM 20 epoch: 10,6. Jawaban P2: konteks waktu adalah kunci.", size=24)
h.catatan("Grafik dari notebook 06 ini menjelaskan mengapa konteks penting. Kiri: dengan satu epoch, tanpa Bi-LSTM, skor 77,6; dengan 10 epoch naik ke 80,1, dan lebih panjang tidak menambah. "
          "Kanan: tanpa konteks, hipnogram berganti tahap 19,5 kali per jam, jauh lebih gelisah daripada pakar yang 12,3. Dengan Bi-LSTM menjadi 10,6, lebih tenang dan lebih mirip pakar.")
H.append(h)

# ---------------------------------------------------------------- 15 Kebocoran
h = Hal(15); h.kepala("4 · HASIL", "Kebocoran Data: per Subjek vs Acak per Epoch (notebook 06)")
y = h.gambar("s1_kebocoran.png", 96, 180, w=900, alt="Macro-F1 per subjek vs acak per epoch")
h.poin(1040, 196, 784, [
    "Data (SC-20), model, dan hiperparameter sama; yang berbeda hanya cara membagi data uji.",
    "Pembagian acak per epoch: epoch tetangga dari malam yang sama masuk ke data latih dan data uji.",
    "Skor naik palsu: CNN +10,2 poin, GBDT +7,0 poin."], size=25)
h.gambar("t_kebocoran.png", 1040, 590, w=784, alt="Tabel kebocoran data")
h.sumber(96, y + 8, 900, "Dari hasil notebook 06 (06_ablation_leakage). CNN: satu seed.")
h.sorot(96, 800, 1728, 130, "Jawaban P3: pembagian acak per epoch menggelembungkan skor sekitar 7–10 poin. Angka dari protokol seperti itu tidak bisa dibandingkan langsung dengan evaluasi per subjek.")
h.catatan("Kami sengaja membuat kesalahan yang umum di literatur: membagi data secara acak per epoch, bukan per subjek. "
          "Data, model, dan hiperparameter sama persis. Hasilnya, skor CNN naik dari 80,4 ke 90,6, lebih dari 10 poin, padahal modelnya tidak menjadi lebih pintar. "
          "Penyebabnya, epoch tetangga dari malam yang sama sangat mirip, sehingga model seolah sudah melihat soal ujian. "
          "Jawaban P3: angka dari pembagian per epoch tidak bisa dibandingkan dengan evaluasi per subjek.")
H.append(h)

# ---------------------------------------------------------------- 16 ST
h = Hal(16); h.kepala("4 · HASIL", "Uji Eksternal Zero-Shot pada Sleep Telemetry (notebook 07 dan 08)")
y = h.gambar("t_st_metrik.png", 96, 180, w=1728, alt="Tabel metrik ST")
y = h.gambar("t_st_uji.png", 96, y + 24, w=1728, alt="Tabel uji berpasangan ST")
yy = y + 30
h.kartu(96, yy, 544, 220, "79,0", "macro-F1 di ST; usia 18–39: 80,4, sama dengan SC", size=56)
h.kartu(688, yy, 544, 220, "+3,17", "EOG + EMG vs EEG saja; naik pada 20 dari 22 subjek", size=56)
h.kartu(1280, yy, 544, 220, "+1,91", "CNN vs GBDT; tidak bermakna setelah Holm (0,144)", size=56)
h.catatan("Untuk P4, model akhir dilatih ulang pada 70 subjek SC dan diuji langsung di ST, tanpa penyetelan. Notebook 07 mengolah ST secara identik; notebook 08 menjalankan ujinya. "
          "Macro-F1 di ST 79,0, dan pada kelompok usia yang sama skornya sama dengan SC, 80,4. "
          "Memakai semua sinyal lebih baik 3,17 poin daripada EEG saja, naik pada 20 dari 22 subjek. "
          "Selisih CNN dan GBDT di ST +1,91, tetapi tidak bermakna setelah koreksi Holm. Temazepam tidak menurunkan macro-F1.")
H.append(h)

# ---------------------------------------------------------------- 17 Temazepam
h = Hal(17); h.kepala("4 · HASIL", "Plasebo vs Temazepam (notebook 08)")
y = h.gambar("nb08_st_confusion.png", 96, 180, w=1728, alt="Matriks konfusi ST plasebo, temazepam, dan selisih")
h.sumber(96, y + 6, 1728, "Notebook 08_uji_eksternal_st. Kiri: plasebo; tengah: temazepam; kanan: selisih (poin). Nilai = % per baris (label pakar).")
h.poin(96, y + 66, 1728, [
    "Macro-F1 tidak turun (+2,33; p Holm 0,529), tetapi pola kesalahannya bergeser.",
    "REM yang terbaca N2 naik 11% → 21% (sensitivitas REM 85% → 77%); naik pada 16 dari 22 subjek (p Holm 0,008; eksploratif).",
    "Dugaan, belum diuji: temazepam menambah aktivitas spindle sehingga REM tampak seperti N2."], size=25)
h.catatan("Ini temuan yang tidak terlihat dari skor rata-rata. Macro-F1 di malam temazepam tidak turun. Tetapi matriks konfusi dari notebook 08 menunjukkan pergeseran: "
          "REM yang dibaca sebagai N2 naik dari 11 ke 21 persen, sehingga sensitivitas REM turun dari 85 ke 77 persen. Ini terjadi pada 16 dari 22 subjek. "
          "Porsi REM menurut pakar tidak berubah, jadi pergeseran ini berasal dari model. Dugaan kami, temazepam menambah aktivitas spindle yang khas N2; ini belum kami uji.")
H.append(h)

# ---------------------------------------------------------------- 18 Kesimpulan
h = Hal(18); h.kepala("5 · KESIMPULAN", "Kesimpulan")
ans = [("P1", "Lebih baik secara gabungan (macro-F1 78,0 vs 76,5) dan pada 48 dari 78 subjek; rerata per subjek +1,06 belum terbukti."),
       ("P2", "Konteks waktu (Bi-LSTM) satu-satunya komponen yang terbukti penting (−2,34 poin tanpanya); focal loss dan bobot kelas tidak membantu."),
       ("P3", "Pembagian acak per epoch menaikkan skor secara palsu hingga +10,2 poin; evaluasi per subjek wajib."),
       ("P4", "Model bertahan di perangkat lain tanpa penyetelan (ST 79,0), tetapi di bawah temazepam REM lebih sering terbaca N2.")]
for i, (k, a) in enumerate(ans):
    y = 190 + i * 140
    h.kotak(96, y, 1728, 120, MUDA); h.kotak(96, y, 8, 120, NAVY)
    h.teks(128, y + 36, 90, k, 40, NAVY, bold=True, lh=1.1)
    h.teks(228, y + 43, 1560, a, 25, TEKS, lh=1.35)
    h.md.append(f"- **{k}** {a}")
h.teks(96, 770, 840, "Keterbatasan", 28, NAVY, bold=True)
h.poin(96, 820, 840, ["Ablasi hanya pada 20 subjek muda.", "Tiga kegagalan besar per subjek belum diselidiki.",
                      "ST masih berasal dari basis data yang sama."], size=23)
h.teks(984, 770, 840, "Pekerjaan lanjutan", 28, NAVY, bold=True)
h.poin(984, 820, 840, ["Ablasi pada 78 subjek.", "Analisis subjek yang gagal.",
                       "Menguji dugaan spindle dan basis data lain."], size=23)
h.catatan("Kami rangkum jawaban keempat pertanyaan. P1: model lebih baik secara gabungan dan pada mayoritas subjek, tetapi rerata per subjek belum terbukti. "
          "P2: konteks waktu satu-satunya komponen yang terbukti penting. P3: pembagian acak per epoch menambah lebih dari 10 poin palsu, jadi evaluasi per subjek wajib. "
          "P4: model bertahan di perangkat lain, tetapi temazepam menggeser kesalahan dari REM ke N2. "
          "Keterbatasan kami: ablasi hanya di 20 subjek muda, kegagalan per subjek belum diselidiki, dan data eksternal masih dari basis data yang sama.")
H.append(h)

# ---------------------------------------------------------------- 19 Terima kasih (latar navy)
h = Hal(19)
h.kotak(112, 300, 140, 8, "#6F9BD8")
h.teks(112, 330, 1600, "Terima kasih", 96, "#FFFFFF", bold=True, lh=1.1)
h.teks(112, 460, 1600, "Pertanyaan dan diskusi", 40, MUDA2, lh=1.2)
h.teks(112, 700, 1700, "Data: PhysioNet Sleep-EDF Expanded (ODC-By 1.0)\nKode dan notebook 01–08: tersedia atas permintaan\nMakalah lengkap: format IEEE", 26, "#E3EAF5", lh=1.5)
h.teks(112, 1010, 1700, "Kelompok 8 · (IF542-F) Deep Learning · Informatika UMN", 20, "#9DB8E0", lh=1.2)
h.md.append("## Slide 19 · Terima kasih\n")
h.catatan("Terima kasih. Kami siap menerima pertanyaan. Slide cadangan berisi hiperparameter, contoh hipnogram, kurva pelatihan, ablasi sinyal, spektrum SC vs ST, REM ke N2 per subjek, usia, dan kegagalan per subjek.")
H.append(h)


# ---------------------------------------------------------------- Cadangan
def cad(n, judul, nama, cap, notes, w=None, hh=None, x=96):
    h = Hal(n); h.kepala("CADANGAN", judul)
    if w is None and hh is None:
        w = 1728
    y = h.gambar(nama, x, 180, w=w, h=hh, alt=judul)
    h.sumber(x, y + 8, 1728 - (x - 96) if w is None else w, cap)
    h.catatan(notes)
    H.append(h)
    return h


h = Hal(20); h.kepala("CADANGAN", "Hiperparameter dan Pengaturan Pelatihan")
h.gambar("t_hiperparameter.png", 96, 200, w=1728, alt="Tabel hiperparameter")
h.catatan("Pengaturan pelatihan CNN + Bi-LSTM dan baseline. Cross-entropy tanpa bobot dipilih dari validasi SC-20 sebelum SC-78 dijalankan.")
H.append(h)
cad(21, "Contoh Hipnogram SC4001E (notebook 04)", "nb04_cnn_sc20_hypnogram.png",
    "Notebook 04_cnn_bilstm_sc20: hipnogram pakar (atas), GBDT (tengah), dan CNN + Bi-LSTM (bawah) pada jendela sesudah trimming.",
    "Contoh satu malam: hipnogram CNN + Bi-LSTM lebih tenang dan lebih mirip pakar daripada GBDT.", hh=780, x=190)
cad(22, "Kurva Pelatihan SC-78 (notebook 05)", "nb05_cnn_sc78_training.png",
    "Notebook 05_cnn_bilstm_sc78. Kiri: macro-F1 validasi per putaran latih (seed 0, satu garis per fold). Kanan: putaran terbaik yang disimpan oleh penghentian dini.",
    "Kebanyakan fold mencapai titik terbaik sebelum putaran ke-10; penghentian dini memakai subjek validasi, bukan subjek uji.")
cad(23, "Ablasi Sinyal Masukan (notebook 06)", "nb06_ablation_modality.png",
    "Notebook 06_ablasi_sc20: menambah satu sinyal setiap langkah. Biru: CNN + Bi-LSTM; abu-abu: GBDT tanpa konteks; garis putus: GBDT dengan konteks.",
    "Menambah sinyal menaikkan skor bertahap; pada CNN selisih EEG saja terhadap semua sinyal tidak bermakna setelah Holm di SC-20, tetapi bermakna di ST.", hh=760, x=150)
cad(24, "Spektrum Daya SC vs ST (notebook 07)", "nb07_st_vs_sc_spectra.png",
    "Notebook 07_preprocessing_st: spektrum daya median EEG (atas) dan EOG (bawah) per tahap untuk SC, ST plasebo, dan ST temazepam.",
    "Spektrum EEG ST mirip SC sesudah pre-processing identik; di bawah temazepam puncak 12–15 Hz (spindle) menguat.")
cad(25, "REM yang Terbaca N2 per Subjek (notebook 08)", "s3_rem_n2.png",
    "Dari prediksi notebook 08: porsi REM pakar yang ditebak N2 oleh CNN + Bi-LSTM, plasebo vs temazepam (garis tebal: median).",
    "Naik pada 16 dari 22 subjek; median 5,7% ke 13,5%; p Holm 0,008. Analisis ini eksploratif.", hh=760, x=420)
h = Hal(26); h.kepala("CADANGAN", "Kelompok Usia dan Kegagalan per Subjek (notebook 05 dan 08)")
y = h.gambar("t_st_usia.png", 96, 190, w=1728, alt="Tabel macro-F1 per kelompok usia")
h.gambar("t_gagal.png", 96, y + 62, w=1400, alt="Tabel tiga kegagalan besar per subjek")
h.catatan("Pada usia yang sama, skor ST tidak lebih rendah daripada SC. Tiga subjek SC-78 dengan kegagalan besar belum diselidiki penyebabnya.")
H.append(h)
h = Hal(27); h.kepala("CADANGAN", "Rujukan Utama")
h.poin(96, 196, 840, [
    "Kemp dkk. (2000). Sleep-EDF; IEEE TBME.",
    "Rosenberg & Van Hout (2013). AASM inter-scorer reliability; JCSM.",
    "Lee dkk. (2022). Meta-analisis kesepakatan antarpakar.",
    "Supratak dkk. (2017). DeepSleepNet.",
    "Eldele dkk. (2021). AttnSleep.",
    "Phan dkk. (2022). SleepTransformer; XSleepNet."], size=24)
h.poin(984, 196, 840, [
    "Zheng dkk. (2022). MMASleepNet.",
    "Pradeepkumar dkk. (2024). CMT.",
    "Jia dkk. (2021). SalientSleepNet.",
    "Saeb dkk. (2017). Validasi per subjek vs per rekaman.",
    "Plante dkk. (2015). Temazepam dan spindle tidur.",
    "Daftar lengkap ada di makalah."], size=24)
h.catatan("Rujukan utama yang dikutip di slide; daftar lengkap di makalah.")
H.append(h)

for h in H:
    h.simpan()
md = ["# Isi slide v2 (navy, tata letak bebas)\n",
      "Dibangkitkan oleh `paper/tools/canva_v2.py`. Desain Canva: DAHcvfcjwGY. Grafik hasil berasal dari keluaran notebook "
      "(`results/figures`, latar dibuat putih, judul-kalimat bahasa Inggris dipotong oleh `siapkan_aset_v2.py`); tabel dibangun "
      "dari angka `paper/latex/tabel` (Tabel 1–6 makalah) oleh `buat_tabel_slide_v2.py`.\n",
      "## Slide 1 · Judul\n"]
for h in sorted(H, key=lambda x: x.n):
    md += h.md + ["", f"**Catatan pembicara:** {h.notes}", ""]
(ROOT / "slides" / "v2" / "isi_slide_v2.md").write_text("\n".join(md), encoding="utf-8")
print("ok", len(H))
