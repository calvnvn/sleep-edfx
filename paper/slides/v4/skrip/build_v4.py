"""Build slide_v4.pptx from slide_v3.pptx: Revisi R1 structure (1 Pendahuluan, 2 Metode, 3 Hasil, 4 Diskusi, 5 Kesimpulan).

Stage 1 (structure): duplicate slides 6, 9, 15, 15 with the skill's add_slide.py, then reorder <p:sldIdLst>.
Stage 2 (content): python-pptx edits by new slide index; new shapes are deep copies of existing deck shapes,
so fonts (embedded Arimo/Roboto) and colours stay consistent.
Usage: python build_v4.py SRC.pptx OUT.pptx
"""
import copy, re, shutil, subprocess, sys, zipfile, os
from pathlib import Path
from lxml import etree
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

SKILL = Path(r"C:/Users/calvin/.claude/skills/synced/0e50ae5d-b746-43a4-96d3-b3cc57af339d_f0ac9b5a-cf17-4021-9871-0e1a2a4f5634/pptx/scripts")
SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
WORK = OUT.parent / "work_v4"
sys.path.insert(0, str(Path(__file__).parent))
from notes_v4 import NOTES, HEADERS  # noqa: E402

# ------------------------------------------------------------------ stage 1: structure
shutil.rmtree(WORK, ignore_errors=True)
zipfile.ZipFile(SRC).extractall(WORK)
created = {}
for key, src in [("A", "slide6.xml"), ("D1", "slide9.xml"), ("E", "slide15.xml"), ("D2", "slide15.xml")]:
    r = subprocess.run([sys.executable, str(SKILL / "add_slide.py"), str(WORK), src], capture_output=True, text=True)
    m = re.search(r"(slide\d+\.xml)", r.stdout + r.stderr)
    assert r.returncode == 0 and m, r.stdout + r.stderr
    created[key] = m.group(1)
print("created", created)

pres_xml = WORK / "ppt/presentation.xml"
rels = (WORK / "ppt/_rels/presentation.xml.rels").read_text(encoding="utf-8")
rid_of = {Path(t).name: rid for rid, t in re.findall(r'Id="(rId\d+)"[^>]*Target="(slides/slide\d+\.xml)"', rels)}
rid_of.update({Path(t).name: rid for t, rid in re.findall(r'Target="(slides/slide\d+\.xml)"[^>]*Id="(rId\d+)"', rels)})
order = ["slide1.xml", created["A"], "slide12.xml", created["E"], "slide2.xml",
         "slide3.xml", "slide4.xml", "slide5.xml", "slide6.xml", "slide7.xml", "slide8.xml",
         "slide9.xml", "slide10.xml", "slide11.xml", "slide13.xml", "slide14.xml", "slide15.xml",
         "slide16.xml", "slide17.xml", created["D1"], created["D2"], "slide18.xml", "slide19.xml"] + \
        [f"slide{i}.xml" for i in range(20, 28)]
px = pres_xml.read_text(encoding="utf-8")
entries = dict((rid, el) for el, rid in re.findall(r'(<p:sldId [^>]*r:id="(rId\d+)"[^>]*/>)', px))
assert len(entries) == 31, len(entries)
new_lst = "".join(entries[rid_of[s]] for s in order)
px = re.sub(r"(<p:sldIdLst>).*?(</p:sldIdLst>)", lambda m: m.group(1) + new_lst + m.group(2), px, flags=re.S)
pres_xml.write_text(px, encoding="utf-8")
tmp = OUT.with_suffix(".struct.pptx")
if tmp.exists():
    tmp.unlink()
with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
    for f in WORK.rglob("*"):
        if f.is_file():
            z.write(f, f.relative_to(WORK).as_posix())

# ------------------------------------------------------------------ stage 2: content
prs = Presentation(tmp)
S = lambda n: prs.slides[n - 1]  # noqa: E731
EMU = 914400


def shape(slide, sid):
    for sh in slide.shapes:
        if sh.shape_id == sid:
            return sh
    raise KeyError(sid)


def find(slide, text):
    for sh in slide.shapes:
        if sh.has_text_frame and sh.text_frame.text.startswith(text):
            return sh
    raise KeyError(text)


def delete(sh):
    sh._element.getparent().remove(sh._element)


def next_id(slide):
    return max(int(e.get("id")) for e in slide.shapes._spTree.iter() if e.tag.endswith("}cNvPr")) + 1


def clone(src, slide, x, y, w, h):
    """Deep-copy a shape (from any slide) onto slide at (x, y, w, h) inches; returns the new shape."""
    el = copy.deepcopy(src._element)
    for c in el.iter():
        if c.tag.endswith("}cNvPr"):
            c.set("id", str(next_id(slide)))
    slide.shapes._spTree.append(el)
    sh = slide.shapes[-1]
    if sh.shape_type == 6:  # group: scale children via chOff/chExt untouched, move/resize the group frame
        xfrm = el.find(".//{http://schemas.openxmlformats.org/drawingml/2006/main}xfrm")
        off, ext = xfrm[0], xfrm[1]
        off.set("x", str(int(x * EMU))); off.set("y", str(int(y * EMU)))
        ext.set("cx", str(int(w * EMU))); ext.set("cy", str(int(h * EMU)))
    else:
        sh.left, sh.top, sh.width, sh.height = int(x * EMU), int(y * EMU), int(w * EMU), int(h * EMU)
    return sh


def set_text(sh, lines, size=None, bold=None, color=None, italic=None):
    """Replace the text of sh. lines: list of str or (str, {opts}); paragraph i reuses the style of
    source paragraph min(i, n-1) (so a bulleted box keeps its bullets). Only the first run of the template
    paragraph is kept."""
    tf = sh.text_frame
    ps = list(tf.paragraphs)
    templates = [copy.deepcopy(p._p) for p in ps]
    txBody = tf._txBody
    for p in ps:
        txBody.remove(p._p)
    for i, line in enumerate(lines):
        text, opt = (line, {}) if isinstance(line, str) else line
        tpl = copy.deepcopy(templates[min(opt.get("tpl", i), len(templates) - 1)])
        runs = [r for r in tpl if r.tag.endswith("}r")]
        for r in runs[1:]:
            tpl.remove(r)
        for br in [b for b in tpl if b.tag.endswith("}br")]:
            tpl.remove(br)
        txBody.append(tpl)
    for p, line in zip(tf.paragraphs, lines):
        text, opt = (line, {}) if isinstance(line, str) else line
        r = p.runs[0]
        r.text = text
        f = r.font
        for k, v in (("size", opt.get("size", size)), ("bold", opt.get("bold", bold)),
                     ("italic", opt.get("italic", italic))):
            if v is not None:
                setattr(f, k, Pt(v) if k == "size" else v)
        c = opt.get("color", color)
        if c:
            f.color.rgb = RGBColor.from_string(c)
    return sh


A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"


def no_bullet(shp, first_only=False):
    """Remove bullets from paragraphs, inserting <a:buNone> in schema order (before tabLst/defRPr/extLst)."""
    paras = shp.text_frame.paragraphs[:1] if first_only else shp.text_frame.paragraphs
    for p in paras:
        pPr = p._p.get_or_add_pPr()
        for e in list(pPr):
            if e.tag.split("}")[1].startswith("bu"):
                pPr.remove(e)
        pPr.set("marL", "0"); pPr.set("indent", "0")
        bn = etree.Element(A + "buNone")
        later = [e for e in pPr if e.tag.split("}")[1] in ("tabLst", "defRPr", "extLst")]
        if later:
            later[0].addprevious(bn)
        else:
            pPr.append(bn)


def recolor_group(g, hexcol):
    for sf in g._element.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}srgbClr"):
        sf.set("val", hexcol)
        break


def kicker(slide, text):
    for sh in slide.shapes:
        if sh.has_text_frame and re.match(r"^\d\s+·|^CADANGAN|^PENUTUP", sh.text_frame.text):
            set_text(sh, [text])
            return
    raise KeyError("kicker")


NAVY, TEXT, GRAY, ACC, ACC2, LIGHT = "14284B", "1E2633", "5B6677", "4FA3E0", "2F6DB5", "EEF2F7"
v3_15 = S(17)  # original slide 15 (kebocoran) after reorder
DARK_BOX = shape(v3_15, 10)
LABEL = shape(v3_15, 15)   # "ARTINYA"
BOXTXT = shape(v3_15, 16)  # white bold text in dark box
BULLETS = shape(v3_15, 14)  # dark bulleted body text

# ---- kickers (old numbering -> paper numbering)
for i, sl in enumerate(prs.slides, start=1):
    for sh in sl.shapes:
        if not sh.has_text_frame:
            continue
        t = sh.text_frame.text
        new = None
        if re.match(r"^3\s+·\s+METODE", t) or re.match(r"^2\s+·\s+DATA", t):
            new = "2  ·  METODE"
        elif re.match(r"^4\s+·\s+HASIL", t):
            new = "3" + t[1:]
        if new:
            set_text(sh, [new])

# ---- slide 2: masalah dan risiko (copy of baseline slide)
s = S(2)
kicker(s, "1  ·  PENDAHULUAN")
set_text(find(s, "Baseline sengaja"), ["Penilaian manual lambat dan tidak konsisten, dan ketidaksepakatan itu terbawa ke model"])
set_text(shape(s, 16), ["82,6%"], size=66)
set_text(shape(s, 17), ["63,0%"], size=66)
set_text(shape(s, 18), ["kesepakatan antarpakar secara umum"])
set_text(shape(s, 19), ["kesepakatan untuk N1, tahap tersulit (Rosenberg & Van Hout, 2013)"])
set_text(shape(s, 20), [
    "Tahap tidur (Wake, N1, N2, N3, REM) dinilai manual per epoch 30 detik; dasar penapisan dan diagnosis gangguan tidur.",
    "Satu malam rekaman dinilai lama oleh tenaga terlatih: padat karya dan mahal.",
    "κ antarpakar 0,76; untuk N1 hanya 0,24 (Lee dkk., 2022).",
])
delete(shape(s, 8))
set_text(shape(s, 21), ["Sumber: Phan & Mikkelsen (2022); Rosenberg & Van Hout (2013); Lee dkk. (2022)."])
shape(s, 21).top = int(10.2 * EMU)
y = 3.65
for lab, body in [("RISIKO 1  ·  TIDAK DAPAT DIPERLUAS",
                   "Penilaian manual tidak dapat melayani jutaan penderita gangguan tidur; jumlah pemeriksaan bergantung pada tenaga penilai."),
                  ("RISIKO 2  ·  BIAS TERBAWA KE MODEL",
                   "Rekaman yang sama dapat dinilai berbeda, dan subjektivitas penilai ikut terbawa ke model yang dilatih dari label pakar.")]:
    clone(DARK_BOX, s, 9.62, y, 9.38, 2.55)
    set_text(clone(LABEL, s, 10.05, y + 0.38, 8.6, 0.3), [lab])
    set_text(clone(BOXTXT, s, 10.05, y + 0.8, 8.6, 1.6), [body], size=20)
    y += 2.85
lt = clone(DARK_BOX, s, 9.62, y, 9.38, 0.62)
recolor_group(lt, LIGHT)
no_bullet(set_text(clone(BULLETS, s, 9.95, y + 0.13, 8.8, 0.4),
                   ["Kesepakatan antarpakar menjadi acuan yang wajar bagi model otomatis."],
                   size=17, bold=True, color=NAVY))

# ---- slide 3: solusi yang ada (old literature slide)
s = S(3)
kicker(s, "1  ·  PENDAHULUAN")
set_text(find(s, "Setara dengan model"), ["Solusi deep learning yang ada setara satu sama lain, dan N1 tetap tahap terlemah"])
set_text(shape(s, 16), ["71,8–79,5"], size=54)
set_text(shape(s, 17), ["macro-F1 model terbitan di SC-78, dinilai per subjek"])
set_text(shape(s, 18), ["40,4–54,3"], size=54)
set_text(shape(s, 19), ["F1-N1: jauh di bawah macro-F1 pada semua model"])
shape(s, 19).height = int(0.68 * EMU)
set_text(shape(s, 20), ["EEG saja (DeepSleepNet, AttnSleep) maupun multimodal (MMASleepNet, CMT). Baris disorot: hasil penelitian ini, dibahas di Hasil. Angka antarbaris tidak sepenuhnya sebanding."])

# ---- slide 4: lima celah (copy of kebocoran slide, emptied)
s = S(4)
kicker(s, "1  ·  PENDAHULUAN")
set_text(find(s, "Membagi data acak"), ["Perbandingan itu memperlihatkan lima celah, masing-masing dengan risikonya"])
for sid in (8, 9, 10, 14, 15, 16):
    delete(shape(s, sid))
gaps = [
    ("01  ·  MODALITAS", "Sebagian besar studi memakai EEG saja; EEG, EOG, dan EMG sekaligus baru pada sedikit studi.",
     "Tanpa penanda gerak mata dan tonus otot, REM mirip N1 dan Wake.", "→ P2"),
    ("02  ·  KELAS MINORITAS", "F1-N1 tetap rendah apa pun cara penanganan ketimpangan kelasnya.",
     "Keluaran otomatis paling tidak andal pada N1.", "→ P2"),
    ("03  ·  ARSITEKTUR", "Kontribusi tiap komponen jarang diisolasi; loss diubah bersamaan dengan arsitektur.",
     "Tidak diketahui komponen mana yang perlu dipertahankan.", "→ P2"),
    ("04  ·  VALIDASI", "Data dibagi per epoch atau per rekaman, sehingga informasi uji bocor ke pelatihan.",
     "Model tampak lebih siap dipakai; angkanya tidak sebanding.", "→ P1, P3"),
    ("05  ·  GENERALISASI", "Belum ada uji zero-shot pada rekaman di bawah obat tidur yang memperhitungkan perangkat dan usia.",
     "Kinerja pada pasien yang memakai obat tidur belum diketahui.", "→ P4"),
]
cw, gap, x0 = 3.36, 0.3, 1.0
for k, (lab, celah, risiko, tag) in enumerate(gaps):
    x = x0 + k * (cw + gap)
    card = clone(DARK_BOX, s, x, 3.65, cw, 3.55)
    recolor_group(card, LIGHT)
    set_text(clone(LABEL, s, x + 0.25, 3.9, cw - 0.4, 0.3), [lab], color=ACC2, size=15)
    set_text(clone(BULLETS, s, x + 0.25, 4.35, cw - 0.45, 2.7), [celah], size=17.5)
    clone(DARK_BOX, s, x, 7.4, cw, 2.55)
    set_text(clone(LABEL, s, x + 0.25, 7.62, cw - 0.4, 0.3), ["RISIKO"], size=15)
    set_text(clone(BOXTXT, s, x + 0.25, 8.0, cw - 0.45, 1.85), [risiko], size=17.5)
    set_text(clone(LABEL, s, x + 0.25, 10.12, cw - 0.4, 0.3), [tag], color=ACC2, size=15)
for sh in list(s.shapes)[-35:]:
    if sh.has_text_frame and sh.text_frame.text and not sh.text_frame.text.startswith(("0", "RISIKO", "→")):
        no_bullet(sh)

# ---- slide 5: rumusan masalah, tujuan, kontribusi (old slide 2)
s = S(5)
kicker(s, "1  ·  PENDAHULUAN")
set_text(find(s, "Pakar hanya sepakat"), ["Rancangan yang lazim, dievaluasi terkontrol: empat pertanyaan, empat tujuan"])
set_text(shape(s, 36), ["CNN + Bi-LSTM"], size=54)
set_text(shape(s, 37), ["CNN multi-cabang (EEG, EOG, EMG) + Bi-LSTM. Bukan arsitektur baru: penekanannya pada cara evaluasi."])
set_text(shape(s, 38), [
    ("Kontribusi yang diharapkan:", {"bold": True, "tpl": 0}),
    "Ablasi terkontrol 9 lengan, termasuk 2×2 focal loss × bobot kelas.",
    "Kebocoran diukur langsung pada model dan data yang sama.",
    "Uji eksternal zero-shot; separuh malam di bawah temazepam.",
    "Per subjek: 3 seed, IK bootstrap, Wilcoxon, koreksi Holm.",
])
no_bullet(shape(s, 38), first_only=True)
shape(s, 38).top = int(6.2 * EMU); shape(s, 38).height = int(2.5 * EMU)
set_text(shape(s, 39), ["TUJUAN UMUM"])
set_text(shape(s, 40), ["Mengukur kinerja model, komponen penentunya, penggelembungan akibat kebocoran, dan ketahanannya di luar data latih."])
for hid, sid, head, sub in [
    (6, 31, "Tujuan 1 · Bandingkan dengan baseline", "Apakah model lebih baik daripada baseline fitur buatan tangan, dinilai per subjek (SC-20, SC-78, ST)?"),
    (8, 32, "Tujuan 2 · Ukur kontribusi komponen", "Konteks waktu, panjang jendela, fungsi loss, bobot kelas, atau himpunan sinyal: mana yang berkontribusi?"),
    (10, 33, "Tujuan 3 · Ukur kebocoran", "Seberapa besar skor menggelembung bila data dibagi acak per epoch?"),
    (12, 34, "Tujuan 4 · Uji tanpa penyetelan", "Apakah model tetap akurat di perangkat lain dan di bawah pengaruh obat tidur?"),
]:
    set_text(shape(s, hid), [head]); set_text(shape(s, sid), [sub])

# ---- slide 14 (konfusi SC-78): soften the causal wording
s = S(14)
sh = find(s, "CNN lebih sering membaca N3")
set_text(sh, ["CNN lebih sering membaca N3 sebagai N2 (14% → 26%); kemungkinan penyebabnya dibahas di Diskusi."])

# ---- slide 20: diskusi, kegagalan per subjek (copy of hasil-utama slide)
s = S(20)
kicker(s, "4  ·  DISKUSI")
set_text(find(s, "CNN + Bi-LSTM lebih baik pada 48"), ["Tiga kegagalan terpusat pada pasangan kelas tertentu, sehingga penyebabnya dapat dipersempit"])
set_text(shape(s, 18), ["1,1–3,5%"], size=60)
set_text(shape(s, 19), ["0%"])
set_text(shape(s, 20), ["36,8%"])
set_text(shape(s, 21), ["N3 dikenali CNN pada subjek 25 dan 36", "(baseline 87,5% dan 79,2%); sisanya terbaca N2"])
set_text(shape(s, 22), ["REM diprediksi pada subjek 36", "43,6% REM terbaca N2"])
set_text(shape(s, 23), ["Wake dikenali pada subjek 17", "36,9% Wake terbaca REM"])
delete(shape(s, 24))
src_cap = shape(s, 21)
causes = [
    "Normalisasi per rekaman menghapus amplitudo absolut gelombang lambat. CE tanpa bobot kurang meyakinkan: CNN menebak N3 hampir sesering porsi sebenarnya (6,6% vs 6,7%).",
    "REM dengan sedikit gerak mata atau tonus otot yang belum turun, atau masalah kanal EOG: amplitudo EOG rekaman ini terkecil dari 153 rekaman SC.",
    "Terjaga yang tenang menyerupai REM pada EOG dan EMG. Model SC-20 masih mengenali 72,4% Wake subjek ini, jadi susunan data latih belum dapat disingkirkan.",
]
for k, txt in enumerate(causes):
    x = 1.12 + k * 6.17
    card = clone(DARK_BOX, s, x - 0.12, 6.35, 5.66, 2.95)
    recolor_group(card, LIGHT)
    set_text(clone(LABEL, s, x + 0.15, 6.6, 5.2, 0.3), ["KEMUNGKINAN PENYEBAB"], color=ACC2, size=15)
    set_text(clone(src_cap, s, x + 0.15, 7.0, 5.15, 2.2), [txt], size=18, color=TEXT)
set_text(clone(src_cap, s, 1.12, 9.6, 17.8, 0.45),
         ["Semua penyebab di atas belum diuji. Kinerja kedua model menurun bersamaan seiring usia, sehingga penurunan itu lebih mungkin berasal dari data daripada arsitektur."],
         size=14, italic=True, color=GRAY)

# ---- slide 21: diskusi, kemungkinan penyebab hasil lain (copy of kebocoran slide, emptied)
s = S(21)
kicker(s, "4  ·  DISKUSI")
set_text(find(s, "Membagi data acak"), ["Hasil lain punya penjelasan yang masuk akal, tetapi sebagian besar belum diuji langsung"])
for sid in (8, 9, 10, 14, 15, 16):
    delete(shape(s, sid))
cards = [
    ("KONTEKS WAKTU PENTING  ·  P2", "Pakar sendiri memakai epoch tetangga: epoch tanpa spindle tetap dinilai N2 bila didahului N2. Tanpa Bi-LSTM, informasi itu hilang; efek kapasitas belum terpisah."),
    ("FOCAL LOSS TIDAK MEMBANTU  ·  P2", "Ketimpangan kelas hanya sedang (sekitar 5–6 kali). N1 sulit karena labelnya ambigu (κ antarpakar 0,24), bukan karena jumlahnya sedikit."),
    ("KEBOCORAN LEBIH BESAR PADA CNN  ·  P3", "Kapasitas CNN lebih besar untuk menghafal ciri satu malam, atau konteksnya lebih panjang (20 epoch berbanding ±2 epoch). Keduanya belum dipisahkan."),
    ("REM → N2 DI BAWAH TEMAZEPAM  ·  P4", "Daya sigma (12–15 Hz) saat N2 naik dari 3,1% ke 5,5%. Spindle khas N2, sehingga REM dengan aktivitas sigma kuat diduga terbaca N2."),
]
for k, (lab, body) in enumerate(cards):
    x = 1.0 + (k % 2) * 9.15
    y = 3.6 + (k // 2) * 2.95
    card = clone(DARK_BOX, s, x, y, 8.85, 2.7)
    recolor_group(card, LIGHT)
    set_text(clone(LABEL, s, x + 0.35, y + 0.3, 8.2, 0.3), [lab], color=ACC2, size=15)
    no_bullet(set_text(clone(BULLETS, s, x + 0.35, y + 0.72, 8.15, 1.85), [body], size=18))
clone(DARK_BOX, s, 1.0, 9.55, 18.0, 1.05)
set_text(clone(LABEL, s, 1.35, 9.72, 3.2, 0.3), ["ST TIDAK TURUN  ·  P4"])
set_text(clone(BOXTXT, s, 4.6, 9.68, 14.1, 0.8),
         ["Kemungkinan karena basis data, montase, dan aturan penilaian ST masih sama dengan data latih."], size=19)

# ---- slide 22: kesimpulan
s = S(22)
set_text(find(s, "Ablasi hanya pada 20"), ["Ablasi hanya pada 20 subjek muda.",
                                          "Kemungkinan penyebab tiga kegagalan per subjek belum diuji.",
                                          "ST masih berasal dari basis data yang sama."])
set_text(find(s, "Ablasi pada 78"), ["Ablasi pada 78 subjek.",
                                    "Latih ulang CNN dengan bobot kelas; periksa sinyal mentah subjek yang gagal.",
                                    "Menguji dugaan spindle dan basis data lain."])

# ---- backup: usia dan kegagalan
s = S(30)
set_text(find(s, "Penyebabnya (artefak"), ["Kemungkinan penyebabnya (normalisasi, bobot kelas, kanal EOG) dibahas di Diskusi; belum diuji langsung."])

# ---- notes
assert len(prs.slides) == 31
WPM = 117  # speaking rate used by naskah_pembicara.md (115-120 words per minute)
clock = 0
timing = []
for i, sl in enumerate(prs.slides, start=1):
    old = sl.notes_slide.notes_text_frame.text if sl.has_notes_slide else ""
    body = NOTES.get(i)
    if body is None:
        if i in HEADERS:  # main slide: drop the old header line, keep the spoken text
            body = old.split("\n", 1)[1].lstrip("\n") if "\n" in old else old
        else:             # backup slide: keep its notes as they are
            body = old
        for a, b in NOTES.get(("edit", i), []):
            assert a in body, (i, a)
            body = body.replace(a, b)
    if i in HEADERS:
        words = len(re.sub(r"\([^)]*\)|\[[^\]]*\]", " ", body).split())
        secs = max(15, int(round(words / WPM * 60 / 5.0)) * 5) + 5  # +5 s for slide change and pointing
        clock += secs
        who, title = HEADERS[i]
        timing.append((i, who, title, words, secs, clock))
        body = f"{who} · {title} [{clock // 60}:{clock % 60:02d}]\n\n{body}"
    sl.notes_slide.notes_text_frame.text = body
assert clock <= 13 * 60, f"durasi {clock} s melebihi 13 menit"
for t in timing:
    print("%2d %s %-45s %4d w %3d s  end %d:%02d" % (t[0], t[1], t[2][:45], t[3], t[4], t[5] // 60, t[5] % 60))

prs.save(OUT)
tmp.unlink()
shutil.rmtree(WORK, ignore_errors=True)
print("saved", OUT)
