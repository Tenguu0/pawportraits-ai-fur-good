# Kaggle PetFinder.my AI Fur Good — Rules, Research & Strategy

Entry kita: **PawPortraits — Story-to-Sponsor**
Target utama: **Budget Deployment ($5k)** · Sekunder: Premium + Community (masing-masing $5k)
Pool total $50k — Main: $20k / $10k / $5k; Category @ $5k: Budget Deployment, Community, Premium.

> Dokumen ini disusun dari fakta resmi yang sudah diverifikasi koordinator (31 Des 2026).
> Angka performa model final TIDAK ditulis di sini — tunggu output notebook final, lalu
> salin persis ke placeholder `[METRICS]` di writeup. Jangan mengarang angka.

---

## 1. Fakta resmi (ringkasan)

| Item | Ketentuan |
|---|---|
| Tim | Maks. 5 orang, solo boleh |
| Entry / team merger deadline | **21 Feb 2027, 23:59 UTC** |
| Final submission deadline | **28 Feb 2027, 23:59 UTC** |
| Pemenang diumumkan | ~30 Apr 2027 |
| Writeup | ≤ 1.500 kata |
| Demo video | YouTube, ≤ 3 menit |
| Media | Cover image + screenshots wajib |
| Notebook | Public Kaggle notebook, end-to-end, bisa dijalankan ulang |
| Live demo | Online dan bisa diakses selama masa judging |
| Kode di luar notebook | Public GitHub repo wajib |
| Sifat produk | Purely digital |
| Data PetFinder.my live | **DILARANG scrape / query live PetFinder.my** |
| Starter datasets | Adoption Prediction (14.993 profil) + Pawpularity (9.912 foto, 12 flag) — boleh dipakai |
| Data eksternal / synthetic | Boleh, dengan syarat lisensi di bawah |
| Payment | Sandbox payment cukup (tidak perlu transaksi uang asli) |
| Rubric | Data Science 30 · Impact 30 · UX 20 · Cost 10 · Writeup 10 |
| Screening | Video discreen untuk Top 100 |
| Lisensi pemenang | Kode OSI (Apache/MIT) + dokumentasi CC BY 4.0 |
| Data/model eksternal | Wajib lisensi komersial: CC0 / CC BY / MIT / Apache — **bukan NC** |
| AMLT | Boleh bila lisensinya patuh |
| Generative AI coding assistant | Boleh, tapi writeup harus menjelaskannya + tim siap menjelaskan kode |
| Eligibility | 18+ (13–17 dengan consent orang tua/wali) |
| Pengecualian wilayah | Crimea / DNR / LNR / Cuba / Iran / Korea Utara / wilayah sanksi AS. **Indonesia tidak dikecualikan** |
| Submission | Satu submission per tim, satu akun per orang |
| Sharing antar tim | No private sharing antar tim |
| Kewajiban pemenang | Deliver code + weights + docs |
| Pajak | W-8BEN |
| Dokumen hadiah | Diserahkan dalam 2 minggu setelah diminta |

### FAQ penting
- Foto dari starter dataset boleh dipakai di demo **dengan kredit**.
- **Jangan** menawarkan raw dataset untuk di-download di demo/repo.
- **Jangan** menghubungi shelter Malaysia untuk pengujian.

---

## 2. Checklist submisi (centang sebelum 28 Feb 2027 23:59 UTC)

### Akun & tim
- [ ] Entry dibuat sebelum **21 Feb 2027 23:59 UTC** (jangan tunggu final deadline untuk entry)
- [ ] Team merger (bila ada) selesai sebelum 21 Feb 2027 23:59 UTC
- [ ] Satu akun, satu submission; tidak ada private sharing dengan tim lain
- [ ] Eligibility terpenuhi (18+, Indonesia tidak dikecualikan)

### Writeup (≤1.500 kata — draft kita target ≤1.400)
- [ ] Struktur: problem → product flow → ML models → validation → anti-abuse → money flow (simulated) → cost → limitations → deployment
- [ ] Jujur soal synthetic data: mana yang asli (starter datasets), mana yang synthetic, kenapa
- [ ] Semua placeholder `[METRICS]` sudah diganti angka persis dari notebook final
- [ ] Penjelasan penggunaan generative AI coding assistant ada (wajib)
- [ ] Lisensi semua data/model eksternal disebut (CC0/CC BY/MIT/Apache)
- [ ] Klaim biaya per 1.000 user konsisten dengan tabel §6 dokumen ini
- [ ] Tidak ada klaim dampak yang tidak bisa dibuktikan (tidak ada "terbukti menaikkan adopsi X%")

### Demo video (YouTube ≤3 menit)
- [ ] Durasi ≤ 3:00 persis, bukan 3:01
- [ ] Hook 5 detik pertama kuat (video ini alat screening Top 100)
- [ ] Menunjukkan alur produk end-to-end, bukan slide saja
- [ ] Kredit foto starter dataset tampil bila foto itu dipakai
- [ ] Tidak menampilkan raw dataset download, tidak menyebut kontak shelter Malaysia
- [ ] Link YouTube bisa dibuka publik (bukan private; unlisted hanya bila aturan mengizinkan — cek ulang saat submit)

### Cover + screenshots
- [ ] Cover image terbaca di thumbnail kecil (judul + visual hewan + satu kalimat nilai)
- [ ] Screenshots: upload foto → skor + tips → kartu sponsor/portrait → rekomendasi donasi → community vote
- [ ] Screenshot sama persis dengan demo live (tidak ada fitur fiktif di gambar)

### Notebook publik (Kaggle, end-to-end)
- [ ] Run All dari nol berhasil di environment Kaggle publik
- [ ] Tidak ada path lokal, API key, atau file pribadi yang dibutuhkan
- [ ] Starter datasets diakses lewat jalur resmi Kaggle
- [ ] Output metrik yang dikutip writeup benar-benar tercetak di notebook
- [ ] Seed ditetapkan, hasil reproduksibel
- [ ] Tidak ada scraping/query live PetFinder.my di sel mana pun

### Live demo
- [ ] URL publik online, tanpa login, tanpa password
- [ ] Tetap online selama judging (sampai pengumuman ~30 Apr 2027) — hosting statis gratis, tidak ada server yang bisa mati diam-diam
- [ ] Inference jalan di browser pengunjung (classical ML browser-side) — tidak ada biaya per request
- [ ] Payment dalam mode sandbox, diberi label jelas "simulated / sandbox"
- [ ] Fallback bila foto gagal diproses: pesan error yang manusiawi, bukan crash
- [ ] Mobile-friendly (juri kemungkinan membuka dari HP)

### GitHub publik (karena kode demo di luar notebook)
- [ ] Repo publik, README menjelaskan cara menjalankan
- [ ] Lisensi kode Apache-2.0 atau MIT (OSI) sejak awal — jangan tunggu menang
- [ ] Dokumentasi berlisensi CC BY 4.0
- [ ] Tidak ada secret/token/.env ter-commit (cek history, bukan cuma file saat ini)
- [ ] Tidak ada raw starter dataset di repo (link ke sumber resmi saja)
- [ ] Kredit foto starter dataset di README/demo

### Kesiapan menang (siapkan sebelum submit, bukan sesudah)
- [ ] Code + weights + docs siap diserahkan (winner obligations)
- [ ] W-8BEN siap diisi
- [ ] Dokumen hadiah bisa diserahkan dalam 2 minggu
- [ ] Setiap baris kode bisa dijelaskan lisan (syarat AI coding assistant)

---

## 3. Risiko diskualifikasi & mitigasi

| # | Risiko | Kenapa fatal | Mitigasi kita |
|---|---|---|---|
| 1 | Scrape/query live PetFinder.my | Larangan eksplisit | Hanya starter datasets + synthetic; tidak ada request ke PetFinder.my di notebook/demo/repo |
| 2 | Data/model eksternal berlisensi NC | Syarat lisensi komersial | Hanya CC0/CC BY/MIT/Apache; catat lisensi tiap aset di writeup + README |
| 3 | Foto demo tanpa kredit | FAQ mewajibkan kredit starter photos | Kredit tampil di demo + caption video + README |
| 4 | Menawarkan raw dataset download | Dilarang FAQ | Link ke halaman dataset resmi Kaggle saja |
| 5 | Menghubungi shelter Malaysia untuk tes | Dilarang FAQ | Tidak ada outreach; validasi offline/synthetic, dinyatakan jujur |
| 6 | Writeup >1.500 kata / video >3 menit | Batas keras | Draft ≤1.400 kata; video target 2:50 |
| 7 | Notebook tidak jalan end-to-end | Syarat publik + reproduksibel | Run All bersih sebelum submit; tanpa dependensi lokal |
| 8 | Live demo mati saat judging | Syarat online selama judging | Static hosting + inference browser-side; tidak ada backend yang perlu dirawat |
| 9 | Kode di luar notebook tanpa GitHub publik | Syarat eksplisit | Repo publik berlisensi OSI sejak awal |
| 10 | Tidak menjelaskan AI coding assistant | Kewajiban disclosure | Paragraf khusus di writeup; siap jelaskan kode |
| 11 | Klaim metrik tidak cocok dengan notebook | Integritas; juri bisa cek | Satu sumber angka: output notebook final → placeholder `[METRICS]` |
| 12 | Mengarang dampak (adopsi/donasi asli) | Klaim palsu | Semua uang = simulated/sandbox; synthetic data dilabeli synthetic |
| 13 | Private sharing antar tim / multi-akun | Larangan eksplisit | Satu akun, satu submission, tidak berbagi privat |
| 14 | Lewat entry deadline 21 Feb | Entry tertutup sebelum final | Entry dibuat jauh sebelum 21 Feb 2027 |
| 15 | Secret bocor di repo/notebook | Keamanan + diskualifikasi praktis | Scan repo sebelum publik; sandbox key pun jangan di-commit bila tidak perlu |
| 16 | Produk tidak purely digital | Syarat kategori | Semua digital: kartu portrait digital, sponsor digital, tidak ada barang fisik |
| 17 | Vote community bisa dibot | Merusak kredibilitas Impact/UX | Vote terverifikasi + anti-bot (rate limit, dedupe, sinyal abuse) — dijelaskan di writeup |
| 18 | Lisensi pemenang tidak siap | Kewajiban pemenang | Apache/MIT + CC BY 4.0 sejak hari pertama |

---

## 4. Pola pemenang menurut rubric (100 poin)

Rubric: **Data Science 30 · Impact 30 · UX 20 · Cost 10 · Writeup 10.**
Video adalah gerbang Top 100 — produk bagus dengan video lemah tidak sampai ke juri rubric.

### Data Science (30) — yang dicari juri
- Masalah ML dirumuskan jelas: input, target, dan kenapa target itu masuk akal sebagai proxy.
- Baseline sederhana dibandingkan dengan model pilihan (bukan langsung model rumit).
- Validasi jujur: split yang benar, metrik yang sesuai, kebocoran (leakage) dihindari dan disebut.
- Feature engineering yang bisa dijelaskan, bukan black box tanpa alasan.
- Batasan model diakui (proxy ≠ kebenaran; bias dataset disebut).
- Notebook reproduksibel end-to-end — ini bukti DS, bukan hiasan.

### Impact (30) — yang dicari juri
- Rantai sebab yang masuk akal: foto lebih baik → perhatian lebih besar → sponsor/donasi berulang → shelter terbantu. Tiap mata rantai diberi alasan, bukan lompatan klaim.
- Uang mengalir ke hewan/shelter secara berulang (recurring), bukan sekali klik.
- Siapa yang diuntungkan dan berapa, dengan skenario konservatif (lihat §6), bukan angka fantastis.
- Tidak bergantung pada perilaku yang dilarang (scraping, kontak shelter, data live).

### UX (20) — yang dicari juri
- Alur ≤ 1 menit dari upload sampai kartu sponsor jadi.
- Feedback yang bisa ditindaklanjuti (tips foto konkret), bukan skor misterius saja.
- Community loop yang membuat orang kembali (share/vote), dengan anti-bot agar adil.
- Mobile-first, tanpa login untuk mencoba.

### Cost (10) — yang dicari juri
- Biaya per 1.000 user dihitung eksplisit dengan asumsi tertulis.
- Arsitektur yang biayanya tidak naik linear dengan user (browser-side inference = $0 marginal).
- Jujur soal fee pembayaran: dipotong dari donasi, bukan biaya hosting — tapi tetap mengurangi dana bersih, jadi ditampilkan.

### Writeup (10) — yang dicari juri
- ≤1.500 kata, padat, tiap paragraf menjawab satu pertanyaan juri.
- Angka konsisten di writeup, notebook, video, dan demo.
- Disclosure AI assistant + lisensi + synthetic data — transparansi adalah poin, bukan pengakuan dosa.

**Pola umumnya:** pemenang bukan yang modelnya paling rumit, tapi yang rantai
"data → model → produk → uang/dampak → biaya" paling utuh, jujur, dan bisa diverifikasi
dalam 3 menit video + notebook yang jalan.

---

## 5. Kompetitor publik yang sudah terlihat — dan pembeda kita

Dua arah entry publik yang sudah terlihat (dari pengamatan koordinator; detailnya tidak
disalin dan tidak ditiru):

1. **Birthday post** — konsep merayakan ulang tahun hewan sebagai momen berbagi/donasi.
2. **Photo ranker** — konsep memberi peringkat/skor pada foto hewan.

### Cara kita berbeda (bukan meniru)
| Aspek | Birthday post | Photo ranker | **PawPortraits (kita)** |
|---|---|---|---|
| Momen pemicu | Tanggal ulang tahun | Penilaian foto | Foto yang baru diupload shelter/pendukung |
| Output utama | Postingan perayaan | Skor/peringkat | Skor + tips perbaikan + **kartu sponsor/portrait premium $3** |
| Model uang | Donasi momen sesaat | Tidak jelas | **Donasi berulang $3/$5/$10** dengan ask yang direkomendasikan model konversi |
| Peran ML | Minim | Skor foto saja | Dua model: kualitas foto/Pawpularity proxy **dan** rekomendasi ask konversi |
| Community | Share postingan | Peringkat | Share + **vote terverifikasi anti-bot** |
| Biaya jalan | — | — | Inference browser-side ~$0, static hosting |

Aturan main kita: jangan menyalin nama, visual, teks, atau fitur khas mereka.
Pembeda yang dipertahankan di semua materi: **"Story-to-Sponsor"** — foto menjadi
cerita, cerita menjadi sponsor berulang, dengan biaya jalan mendekati nol.

---

## 6. Biaya & skenario dana per 1.000 user (asumsi konservatif)

### Asumsi (tertulis agar bisa diaudit juri)
- 1.000 user mencoba demo dalam sebulan.
- Konversi menjadi sponsor berulang: skenario **1% / 3% / 5%** (konservatif untuk produk donasi).
- Distribusi ask yang dipilih sponsor: 60% memilih $3, 30% memilih $5, 10% memilih $10
  → ask rata-rata = 0,6×3 + 0,3×5 + 0,1×10 = **$4,30/bulan**.
- Kartu portrait premium $3 adalah upsell sekali bayar; **tidak dihitung** dalam tabel
  konservatif di bawah (bonus bila terjadi).
- Hosting statis: **$0–$0,50 per 1.000 user/bulan** (tier gratis / static hosting murah;
  diambil batas atas $0,50 untuk margin).
- Inference: **$0** — model classical ML jalan di browser user, tidak ada server inference.
- Fee pembayaran (sandbox, disimulasikan seperti tarif kartu umum 2,9% + $0,30/transaksi)
  **dipotong dari donasi**, bukan biaya hosting — tapi ditampilkan agar dana bersih jujur.
  Fee per sponsor ≈ 0,029 × $4,30 + $0,30 ≈ **$0,42/bulan** (~9,9% dari ask rata-rata,
  karena komponen tetap $0,30 berat di donasi kecil).

### Tabel skenario (per 1.000 user, per bulan)

| Skenario konversi | Sponsor berulang | Dana kotor/bulan | Fee pembayaran | Dana bersih ke shelter | Biaya hosting+inference | Margin bersih* |
|---|---|---|---|---|---|---|
| 1% | 10 | $43,00 | −$4,25 | $38,75 | −$0,50 | **$38,25** |
| 3% | 30 | $129,00 | −$12,75 | $116,25 | −$0,50 | **$115,75** |
| 5% | 50 | $215,00 | −$21,24 | $193,76 | −$0,50 | **$193,26** |

\* Margin bersih = dana bersih ke shelter dikurangi biaya jalan platform.
Karena donasi berulang, nilai 12 bulan tinggal dikali 12 bila sponsor bertahan
(skenario 3%: ±$1.389/tahun per 1.000 user awal, sebelum churn — churn tidak
dimodelkan dan harus disebut sebagai batasan, bukan disembunyikan).

### Bacaan jujur untuk juri
- **Biaya per 1.000 user ≈ $0–$0,50/bulan** — inilah klaim Budget Deployment kita,
  dan ia benar karena inference dipindah ke browser, bukan karena biaya disembunyikan.
- Musuh margin bukan hosting, tapi **fee tetap $0,30** pada donasi kecil.
  Mitigasi yang kita tawarkan di produk: opsi "donor menutup fee", penggabungan
  (batching) pembayaran, dan ask $5 sebagai default yang direkomendasikan model
  bila sinyal konversi kuat — semua disimulasikan, bukan dijanjikan.
- Bahkan skenario terburuk 1% tetap positif: platform tidak perlu subsidi agar
  shelter menerima dana bersih. Itu kalimat Budget yang paling kuat.
- Angka di atas adalah **simulasi** (sandbox payment, synthetic conversion model),
  bukan donasi asli. Tulis persis begitu di writeup dan video.

---

## 7. Kenapa konsep kita bisa menang, per rubric

- **Data Science (30):** Dua model classical ML yang terpisah dan bisa dijelaskan —
  (a) kualitas foto / Pawpularity proxy dari 12 flag Pawpularity + fitur gambar,
  dilatih/validasi pada starter dataset; (b) model rekomendasi ask donasi dari
  synthetic conversion data yang dilabeli jujur. Browser-side inference memaksa model
  kecil dan interpretable — itu keunggulan, bukan keterbatasan. Baseline vs model,
  metrik, dan batasan proxy semuanya di notebook publik.
- **Impact (30):** Rantai foto → cerita → sponsor berulang. Recurring $3/$5/$10
  memberi shelter arus dana yang bisa direncanakan, bukan donasi sekali lewat.
  Skenario konservatif 1% pun positif (§6). Tidak butuh data live PetFinder.my,
  tidak butuh kontak shelter — dampak tidak bergantung pada izin pihak ketiga.
- **UX (20):** Upload → skor + tips konkret → kartu sponsor/portrait premium $3 →
  ask donasi yang sudah dipilihkan model → share/vote community. Satu alur,
  tanpa login untuk mencoba, mobile-friendly, feedback yang bisa langsung dipakai
  untuk memperbaiki foto.
- **Cost (10):** ~$0–$0,50 per 1.000 user/bulan; inference $0 karena browser-side;
  static hosting; fee pembayaran transparan dipotong dari donasi. Ini inti
  Budget Deployment dan sulit dikalahkan arsitektur server-side.
- **Writeup (10):** Draft ≤1.400 kata, angka satu sumber dari notebook, disclosure
  AI assistant, lisensi, dan synthetic data eksplisit. Juri tidak perlu menebak.

### Pemetaan kategori
- **Budget Deployment (utama):** biaya mendekati nol yang terbukti arsitektural.
- **Premium (sekunder):** kartu portrait premium $3 sebagai produk digital berbayar.
- **Community (sekunder):** share/vote terverifikasi anti-bot yang membuat pendukung kembali.

---

## 8. Yang tidak boleh berubah tanpa cek ulang aturan

1. Tidak ada scrape/query live PetFinder.my — dalam bentuk apa pun, termasuk "cuma sekali untuk demo".
2. Tidak ada aset NC; semua eksternal CC0/CC BY/MIT/Apache.
3. Synthetic data selalu dilabeli synthetic; uang selalu simulated/sandbox.
4. Angka writeup = angka notebook final, persis.
5. Video ≤3:00, writeup ≤1.500 kata, entry sebelum 21 Feb 2027 23:59 UTC.
6. Demo tetap online selama judging; repo publik berlisensi OSI; docs CC BY 4.0.
