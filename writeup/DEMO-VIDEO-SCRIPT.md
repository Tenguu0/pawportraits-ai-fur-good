# PawPortraits — Demo Video Script (YouTube, ≤ 3:00)

Target runtime: **2:50** (10 detik buffer di bawah batas 3:00).
Video ini alat screening Top 100: 5 detik pertama harus menjual masalah + solusi + biaya.
Narasi bahasa Inggris, subtitle Inggris dibakar (burned-in) agar tetap terbaca tanpa suara.
Rekam layar demo live asli (mobile viewport), bukan mockup. Kredit foto starter dataset
tampil di layar saat foto contoh dipakai. Semua nominal diberi label "simulated / sandbox".

---

## Hook — 0:00–0:05 (wajib kuat)

**Shot:** Layar HP. Foto kucing gelap/blur memenuhi frame, lalu dalam 2 detik berubah
menjadi kartu portrait cerah bertuliskan "Sponsor me — $5/month". Zoom punch-in ringan.

**Narasi (cepat, percaya diri):**
> "This photo gets ignored. This one gets a monthly sponsor. PawPortraits turns shelter
> photos into recurring support — for almost zero running cost."

**Teks layar:** `PawPortraits — Story-to-Sponsor`

---

## Shot list + narasi per timestamp

### 0:05–0:20 — Masalahnya
**Shot:** Montase 3 foto hewan starter dataset (dengan kredit kecil di pojok): gelap,
blur, hewan kecil di pojok frame. Tiap foto diberi label singkat.
**Narasi:**
> "Shelters don't just need adopters. They need steady support for the animals who wait
> longest. But a dark, blurry photo gets scrolled past — and staff rarely learn what to fix."
**Teks layar:** `Bad photo = no attention = no sponsor`

### 0:20–0:45 — Upload + skor foto (model 1)
**Shot:** Rekaman layar demo: tap upload, pilih foto, skor kualitas muncul dengan animasi
angka, lalu 3 tips konkret tampil satu per satu. Tunjukkan indikator "runs in your browser".
**Narasi:**
> "Upload a photo, and our browser-side ML model scores its quality instantly — a
> Pawpularity-style proxy learned from 9,912 starter-dataset photos. No server, no waiting,
> no inference bill. And it doesn't just give a number: it tells you exactly what to fix —
> more light, move closer, centre the face."
**Teks layar:** `Photo score + concrete tips · inference in your browser`

### 0:45–1:05 — Perbaiki + kartu portrait premium
**Shot:** Foto yang sama diperbaiki mengikuti tips, skor naik, lalu berubah menjadi kartu
sponsor/portrait premium yang rapi. Tombol "$3 premium portrait" terlihat.
**Narasi:**
> "Fix the photo, watch the score rise, and turn it into a shareable portrait card — our
> three-dollar digital premium. The animal stops being a listing and starts being a story."
**Teks layar:** `Premium portrait card — $3 (simulated)`

### 1:05–1:30 — Rekomendasi ask donasi (model 2)
**Shot:** Layar sponsor: pilihan $3 / $5 / $10, dengan $5 ter-highlight sebagai rekomendasi.
Sinyal engagement (share, vote, waktu di kartu) ditampilkan singkat sebagai alasan.
**Narasi:**
> "Then a second model recommends the monthly ask — three, five, or ten dollars — based on
> engagement signals, instead of showing everyone the same number. A three-dollar sponsor
> who stays beats a visitor who leaves. Payment here is sandbox-simulated; in production it
> settles to the shelter."
**Teks layar:** `Recommended ask: $5/month · sandbox payment`

### 1:30–1:50 — Community share + vote anti-bot
**Shot:** Kartu dibagikan, galeri portrait community, vote masuk, badge "verified vote".
Satu vote bot ditolak/diturunkan bobotnya (animasi sederhana).
**Narasi:**
> "Supporters share cards and vote for favourite portraits, so visitors come back.
> Votes are verified, rate-limited, and deduplicated — bots don't get to pick the winner."
**Teks layar:** `Verified community votes · anti-bot`

### 1:50–2:15 — Bukti ML + kejujuran data
**Shot:** Notebook Kaggle publik: sel training, baseline vs model, metrik final tercetak.
Lalu label "synthetic" pada dataset konversi. Angka di layar = angka notebook final persis.
**Narasi:**
> "Everything is reproducible in our public Kaggle notebook: baseline versus model, held-out
> validation, and a clearly labelled synthetic dataset for the donation-ask logic — because
> we won't invent real conversion data. No live PetFinder.my scraping, ever."
**Teks layar:** `Public notebook · honest synthetic data · Photo MAE 5.79 R² 0.643 · Conversion AUC 0.648 · Anti-bot AUC 0.986 (synthetic)`

### 2:15–2:40 — Biaya + dampak konservatif
**Shot:** Tabel sederhana di layar: 1.000 user → biaya $0–$0,50; skenario konversi
1% / 3% / 5% → dana bersih $38,75 / $116,25 / $193,76 per bulan (simulated).
**Narasi:**
> "Because inference runs in the browser and hosting is static, one thousand users cost us
> between zero and fifty cents a month. Even if only one percent become sponsors, simulated
> net support is about thirty-nine dollars a month — recurring, predictable, and far above
> running cost. That's Budget Deployment."
**Teks layar:** `Cost: $0–$0.50 / 1,000 users · even 1% conversion stays positive`

### 2:40–2:50 — Penutup
**Shot:** Kembali ke kartu portrait dari hook, sekarang dengan badge sponsor dan vote.
Logo/nama entry + URL demo live + "public notebook + GitHub" tampil.
**Narasi:**
> "PawPortraits: story to sponsor, at almost zero cost. Try the live demo — link below."
**Teks layar:** `PawPortraits — Story-to-Sponsor · live demo + public notebook`

---

## Checklist produksi
- [ ] Durasi final ≤ 3:00 (target 2:50), cek di YouTube setelah upload
- [ ] 5 detik pertama: transformasi foto → kartu sponsor terlihat tanpa narasi pun
- [ ] Subtitle Inggris burned-in, terbaca di HP
- [ ] Kredit foto starter dataset tampil saat foto contoh dipakai
- [ ] Label "simulated / sandbox" pada semua nominal uang
- [ ] Angka metrik di 1:50 = output notebook final persis (isi dari placeholder writeup)
- [ ] Tidak ada raw dataset download, tidak ada klaim kontak shelter, tidak ada scraping
- [ ] URL demo live tampil di penutup dan deskripsi YouTube
- [ ] Thumbnail YouTube = cover image entry (konsisten dengan Kaggle)
