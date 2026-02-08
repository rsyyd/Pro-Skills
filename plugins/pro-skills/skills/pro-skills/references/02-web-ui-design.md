# 02 - Web, UI, dan desain visual

Terakhir ditinjau: 22 November 2026. Detail yang cepat berubah (versi, harga, lisensi, API) dicek ke sumber resmi sebelum dipakai.

## Daftar isi

- 1. Masalahnya
- 2. Proses sebelum menulis kode UI
- 3. Tipografi
- 4. Warna dan tema
- 5. Latar belakang dan kedalaman
- 6. Motion
- 7. Layout dan komposisi
- 8. Komponen dan state
- 9. Gambar, ikon, ilustrasi
- 10. Copy antarmuka
- 11. Responsif, aksesibilitas, performa
- 12. Membangun design system dari referensi (salah satu alur)
- 13. Template ringkasan keputusan desain
- 14. Audit slop UI (jalankan sebelum menyerahkan)
- 15. Catatan khusus lingkungan artifact claude.ai
- 16. Skill pendukung (alfabetis, tanpa peringkat; pilih satu sesuai kebutuhan)
- 17. UX research dan product interface validation
- 18. Design system dan accessibility engineering
- 19. Visual validation dan responsive testing
- 20. Netralitas art direction dan metode desain
- 21. Creative direction engine: eksplorasi banyak gaya website


Sumber: artikel Anthropic "Improving frontend design through Skills" (12 Nov 2025), deskripsi skill frontend-design, taste-skill, web-design-skill, frontend-design-deslop (samber), Impeccable, dan panduan desain umum. Bagian [PEDOMAN] adalah praktik desain umum, bukan kutipan repo.

## 1. Masalahnya

Tanpa arahan, model mengarah ke tengah distribusi data latihnya. Untuk UI itu berarti: font Inter atau sejenisnya, gradient ungu atau indigo di atas putih, kartu bulat dengan bayangan lembut, layout simetris yang bisa ditebak, animasi minim. Hasilnya langsung terbaca sebagai buatan AI.

Temuan penting dari Anthropic: model sangat bisa diarahkan, dan satu perintah soal tipografi saja sudah memperbaiki aspek desain lain juga. Tapi ada jebakan kedua: setelah dilarang memakai satu default, model pindah ke default lain (contohnya Space Grotesk yang jadi pilihan "tidak biasa" yang justru sering muncul). Jadi larangan harus disertai keputusan aktif dan variasi antar hasil.

## 2. Proses sebelum menulis kode UI

Jangan mulai dari komponen. Mulai dari keputusan. Tulis ringkas (boleh internal, boleh ditampilkan sebagai catatan singkat bila user menginginkan):

1. **Siapa penggunanya dan tugas utamanya?** Satu tugas utama per layar.
2. **Identitas dan nada:** tiga sampai lima kata sifat yang spesifik (misalnya "arsip, hangat, presisi"), bukan "modern, clean, profesional".
3. **Referensi nyata:** screenshot, brand docs, komponen repo, design token, mockup lama. Kalau user punya referensi, itu jadi acuan utama. Kalau belum ada, tanyakan satu kali atau pilih arah dan nyatakan sebagai asumsi.
4. **Arah visual tunggal.** Maksimalis berani dan minimalis rapi sama-sama bisa berhasil. Kuncinya kesengajaan, bukan intensitas. Pilih satu dan jalankan konsisten.
5. **Sistem:** tipografi, warna, spacing, radius, bayangan, motion, semuanya sebagai token (CSS variables).
6. **Baru layout dan komponen.**
7. **Motion, lalu aksesibilitas, lalu QA.**

Pendekatan "strategy-first" (frontend-design-deslop dari samber/cc-skills) mengikuti urutan yang sama: identitas brand, tipografi, sistem warna, baru layout, komponen, motion, aksesibilitas. Skill itu menegaskan bahwa tema yang khas di atas komponen yang ceroboh atau layout yang lemah tetap terlihat amatir: de-slop dan desain yang baik adalah dua pekerjaan sekaligus.

## 3. Tipografi

Dari panduan Anthropic (diparafrasekan):

- Tipografi langsung menandakan kualitas. Masalahnya bukan pada satu font tertentu, melainkan pada font default yang dipakai tanpa keputusan. Font populer sah bila dipilih sengaja untuk konteksnya (misalnya brand guideline sudah menetapkannya, atau kebutuhan keterbacaan). Tanpa alasan seperti itu, pilih yang berkarakter sesuai identitas produk.
- Contoh arah dari artikel itu (contoh, bukan daftar wajib): nuansa kode (JetBrains Mono, Fira Code, Space Grotesk), editorial (Playfair Display, Crimson Pro), teknis (keluarga IBM Plex, Source Sans 3), khas (Bricolage Grotesque, Newsreader).
- Prinsip pasangan: kontras tinggi itu menarik. Display dengan monospace, serif dengan sans geometris, satu variable font lintas bobot.
- Pakai ekstrem: bobot 100/200 melawan 800/900, bukan 400 melawan 600. Lompatan ukuran 3x atau lebih, bukan 1,5x.
- Pilih satu font khas dan pakai dengan tegas. Muat dari sumber yang sesuai kebutuhan (layanan font, self-host, atau font brand), dengan memeriksa lisensi dan pertimbangan privasi.

[PEDOMAN] Tambahan:

- Jumlah keluarga font mengikuti identitas, keterbacaan, dukungan bahasa, lisensi, dan kebutuhan desain; batasi hanya bila konsistensi atau performa memerlukannya.
- Atur skala tipografi (misalnya rasio konsisten) dan pakai token, jangan ukuran acak.
- `line-height` teks bacaan sekitar 1,5 sampai 1,7; judul besar lebih rapat. Panjang baris bacaan sekitar 50 sampai 75 karakter.
- Pakai `font-display: swap` dan sediakan fallback stack yang nyata.
- Untuk bahasa target, pastikan font mendukung karakternya (diakritik, skrip non-Latin) dan uji pada panjang teks nyata bahasa itu, yang bisa jauh lebih panjang atau pendek dari bahasa sumber desain, termasuk di ukuran sempit. Untuk bahasa dengan arah tulis kanan-ke-kiri, periksa layout dan ikon yang berarah.
- Jangan memakai font yang baru saja kamu pakai di hasil sebelumnya hanya karena aman. Variasikan.

## 4. Warna dan tema

Dari panduan Anthropic dan skill terkait:

- Komit pada satu estetika yang kohesif. Pakai CSS variables.
- Warna dominan dengan aksen tajam mengalahkan palet yang malu-malu dan merata.
- Ambil inspirasi dari tema IDE dan estetika budaya.
- Evaluasi palet berdasarkan brand, audiens, aksesibilitas, dan konteks. Gradient ungu, warna netral, atau palet populer tidak otomatis salah; tinjau bila dipilih tanpa alasan atau tidak mendukung tujuan desain.
- Variasikan antara tema terang dan gelap antar proyek.

[PEDOMAN]

- Definisikan warna dengan ruang warna perseptual (misalnya `oklch`) agar terang-gelap konsisten; web-design-skill memakai oklch.
- Palet: 1 warna dasar (latar), 1 warna teks, 1 warna dominan, 1 aksen, plus netral bertingkat. Aksen dipakai hemat agar tetap mencolok.
- Kontras teks minimal 4,5:1 untuk teks biasa, 3:1 untuk teks besar dan elemen UI (WCAG AA).
- Jangan mengandalkan warna saja untuk menyampaikan status; tambahkan ikon, teks, atau pola.
- Definisikan token untuk mode terang dan gelap bila keduanya didukung. Uji keduanya.

## 5. Latar belakang dan kedalaman

Ciptakan atmosfer, bukan warna solid polos: lapis gradient CSS, pola geometris, tekstur halus, efek kontekstual yang cocok dengan estetika. Syarat: efeknya punya alasan (mendukung tema), tidak mengganggu keterbacaan, dan ringan secara performa.

## 6. Motion

Dari panduan Anthropic:

- Pakai animasi untuk efek dan mikro-interaksi. Prioritaskan solusi CSS saja untuk HTML. Pakai library animasi yang sudah ada di project bila ada.
- Fokus pada momen berdampak tinggi: satu pemuatan halaman yang diorkestrasi dengan reveal bertahap (`animation-delay`) lebih memikat daripada mikro-interaksi yang tersebar.

[PEDOMAN]

- Satu bahasa easing untuk seluruh produk. Masuk: ease-out. Keluar: ease-in. Durasi UI umumnya sekitar 150 sampai 500 ms; transisi besar boleh lebih lama.
- Gerakan harus menjelaskan sesuatu (asal elemen, hubungan, urutan), bukan sekadar hiasan.
- Hormati `prefers-reduced-motion`: kurangi atau matikan gerak besar.
- Animasi hanya pada `transform` dan `opacity` bila memungkinkan agar halus.
- Jangan animasi setiap elemen. Hierarki gerak: satu fokus per momen.

## 7. Layout dan komposisi

[PEDOMAN]

- Mulai dari grid yang jelas, lalu patahkan dengan sengaja di satu atau dua tempat (asimetri, elemen yang keluar bingkai, skala kontras). Simetri sempurna di mana-mana terlihat algoritmik.
- Hierarki visual: satu hal paling penting per layar, ukurannya jelas paling dominan.
- Whitespace adalah alat. Beri ruang di sekitar elemen penting, padatkan elemen yang berhubungan.
- Pola section kartu tiga kolom dapat digunakan bila cocok dengan informasi dan kebutuhan pengguna. Tinjau pengulangan bila mengurangi hierarki atau membuat konten sulit dibedakan.
- Tentukan radius, bentuk, dan kedalaman berdasarkan sistem visual dan fungsi. Konsistensi penting, tetapi variasi dapat digunakan bila menyampaikan hierarki atau fungsi yang berbeda.
- Gunakan shadow, glass, blur, dan glow sesuai art direction, performa, keterbacaan, dan fungsi; evaluasi efek yang tidak memberi kontribusi.
- Dashboard: tampilkan data nyata atau placeholder yang jelas berlabel. Jangan menampilkan grafik palsu yang terlihat seperti data asli.

## 8. Komponen dan state

Setiap komponen interaktif punya state lengkap: default, hover, fokus (terlihat jelas), aktif, nonaktif, memuat, kosong, galat, sukses. Tindakan destruktif perlu konfirmasi atau undo. Form: label terlihat, pesan galat spesifik di dekat field, tidak hanya warna merah.

## 9. Gambar, ikon, ilustrasi

[PEDOMAN]

- Pilih ikon, simbol, atau emoji sesuai platform, audiens, brand, aksesibilitas, dan konteks; pastikan makna dan rendering konsisten.
- Pakai satu keluarga ikon dengan stroke dan gaya konsisten, atau SVG buatan sendiri.
- Hindari foto stok generik. Kalau tidak ada aset nyata, pakai ilustrasi geometris sederhana, tipografi besar, atau placeholder jelas berlabel.
- Gambar punya `alt` bermakna (atau kosong bila dekoratif), dimensi eksplisit untuk mencegah layout shift, dan format modern.

## 10. Copy antarmuka

- Spesifik pada produk dan tindakan: "Simpan draf", bukan "Lanjutkan perjalananmu".
- Hindari bahasa pemasaran generik, kata-kata AI klise, dan seruan berlebihan. Lihat `06-writing-humanize.md`.
- Konsisten dalam istilah (satu konsep, satu kata).
- Pakai bahasa yang natural untuk audiens dan bahasa antarmuka yang dituju (formal, santai, atau netral) dan konsisten. Ikuti panduan gaya produk bila ada. Contoh di atas hanya ilustrasi, bukan teks yang harus dipakai.

## 11. Responsif, aksesibilitas, performa

[PEDOMAN]

- Uji seluruh breakpoint dan perangkat sasaran. Strategi mobile-first atau desktop-first mengikuti prioritas pengguna; ukuran target sentuh mengikuti standar platform dan kebutuhan aksesibilitas.
- HTML semantik, urutan fokus logis, `:focus-visible` jelas, navigasi keyboard penuh, label untuk semua kontrol, `lang` pada dokumen.
- Gambar dan font dioptimalkan. Hindari layout shift. Muat hanya yang perlu.
- Hindari konten yang hanya muncul lewat hover.

## 12. Membangun design system dari referensi (salah satu alur)

Berdasarkan panduan MindStudio tentang mencegah tampilan AI di Claude Design:

1. Kumpulkan screenshot referensi yang kamu sukai (dari situs, buku, poster, antarmuka lain).
2. Dari referensi, ekstrak keputusan: font, warna, spacing, bentuk, gaya motion.
3. Tulis sebagai design system atau "Taste skill": ringkasan keputusan sebagai brief yang presisi (apa yang selalu dipakai, apa yang tidak pernah dipakai), bukan daftar kata sifat.
4. Pakai itu sebagai acuan tetap untuk setiap layar baru, sehingga tidak perlu menjelaskan ulang tiap sesi dan hasil konsisten.

Catatan: konsep "Skill UI" di sumber itu berarti mendefinisikan pustaka komponen UI sebagai skill atau bagian dari file design system yang selalu dirujuk. Itu pola, bukan satu produk tertentu.

## 13. Template ringkasan keputusan desain

Isi sebelum membangun (boleh dalam komentar atau file `DESIGN.md` proyek):

```
Pengguna dan tugas utama:
Nada (3-5 kata spesifik):
Referensi yang dipakai:
Arah visual (satu kalimat):
Font display / teks (dan alasannya):
Warna: dasar / teks / dominan / aksen (nilai atau token):
Bentuk: radius, garis, bayangan:
Motion: easing, durasi, momen utama:
Hal yang TIDAK akan dipakai:
Variasi dibanding hasil sebelumnya:
```

## 14. Audit slop UI (jalankan sebelum menyerahkan)

Gunakan daftar sebagai sinyal untuk ditinjau. Perbaiki hanya jika temuan memang bertentangan dengan brief, usability, aksesibilitas, brand, atau kualitas yang diminta.

Penanda slop:
- Font Inter/Roboto/Arial/system-ui tanpa alasan?
- Gradient ungu/indigo atau biru-ungu sebagai warna utama tanpa alasan brief?
- Section kartu tiga kolom berulang dengan ikon bulat?
- Semua elemen sama bulatnya, sama bayangannya?
- Hero generik dengan judul besar, subjudul abu-abu, dua tombol?
- Dekorasi tanpa fungsi (glow, blob, glass) di mana-mana?
- Copy bernada pemasaran generik atau berisi kata AI klise?
- Data atau testimoni palsu yang tampak asli?
- Emoji sebagai ikon?
- Tidak ada satu pun keputusan yang tidak akan dibuat pada proyek lain?

Penanda kualitas (harus ya):
- Ada satu fokus jelas per layar?
- Ada minimal satu detail yang spesifik ke konteks produk ini?
- Hierarki terbaca saat mata disipitkan?
- Semua state komponen ada?
- Kontras dan fokus keyboard lolos?
- Diuji di lebar sempit?

## 15. Catatan khusus lingkungan artifact claude.ai

Menurut artikel Anthropic, secara default Claude membuat satu file HTML dengan CSS dan JS saat membangun frontend untuk artifact, dan itu membatasi kualitas. Skill web-artifacts-builder (anthropics/skills) mengarahkan Claude memakai banyak file dan teknologi modern (React, Tailwind CSS, shadcn/ui), lalu membundel jadi satu file HTML dengan Parcel agar tetap memenuhi syarat artifact. Aturan lingkungan saat ini (misalnya batasan penyimpanan browser atau host skrip yang diizinkan) bisa berbeda; ikuti instruksi lingkungan yang aktif. Pilihan teknologi frontend mengikuti proyek yang ada atau batasan lingkungan target, bukan preferensi bawaan.

## 16. Skill pendukung (alfabetis, tanpa peringkat; pilih satu sesuai kebutuhan)

Detail install dan catatan ada di `07-skill-directory.md`.

- frontend-design (Anthropic): panduan desain frontend yang distingtif.
- frontend-design-deslop (samber/cc-skills): pendekatan strategy-first.
- taste-skill (leonxlnx): aturan font, spacing, bayangan, struktur kartu, animasi, dan pemblokiran default yang terlihat murah.
- web-design-skill (ConardLi): blocklist anti klise, warna oklch, design system yang dideklarasikan, workflow draft v0.
- Claude Design (hosted) punya skill proses sendiri (scope brief, kumpulkan konteks, produksi varian, verifikasi artifact HTML lokal, hindari slop).

Skill yang sudah terpasang di environment dan cocok dengan tugas didahulukan daripada yang belum terpasang. Jangan memakai beberapa skill desain yang bersaing sekaligus.

## 17. UX research dan product interface validation

Saat masalah pengguna belum jelas, jangan langsung mendesain solusi. Tentukan pertanyaan riset, segmen pengguna, konteks penggunaan, metode, dan keputusan yang akan dipengaruhi.

- Metode dapat mencakup interview, contextual inquiry, survey, analytics review, heuristic review, usability test, dan accessibility evaluation. Pilih sesuai pertanyaan dan sumber daya.
- Bedakan observasi, kutipan, interpretasi, dan rekomendasi. Jangan mengarang peserta, hasil interview, metrik, atau testimoni.
- Untuk usability test, tentukan tugas, kondisi, kriteria keberhasilan, hambatan, dan cara mencatat temuan. Sampel kecil bersifat indikatif, bukan representasi statistik seluruh pengguna.
- Petakan journey, pain point, kebutuhan, dan titik kegagalan sebelum menentukan prioritas.
- Validasi prototipe dengan tugas nyata. Catat masalah berdasarkan severity, frekuensi, dan dampak.

## 18. Design system dan accessibility engineering

- Definisikan token warna, typography, spacing, radius, elevation, motion, breakpoint, dan state; gunakan semantic token agar tema dapat berubah tanpa mengganti nilai satu per satu.
- Komponen harus memiliki kontrak: tujuan, props, state, keyboard behavior, semantic markup, error/empty/loading state, dan contoh penggunaan.
- Gunakan WCAG sebagai acuan evaluasi yang sesuai versi dan level target; jangan mengklaim compliance penuh dari pemeriksaan otomatis saja.
- Uji keyboard-only, focus order, focus visibility, zoom/reflow, contrast, reduced motion, form errors, labels, semantics, screen reader pada alur penting.
- Jangan menyampaikan informasi hanya melalui warna, animasi, suara, atau posisi.
- Periksa bahasa, locale, format tanggal/angka/mata uang, panjang teks, pluralization, dan RTL bila relevan.

## 19. Visual validation dan responsive testing

Uji pada breakpoint yang berasal dari layout dan perangkat target, bukan hanya preset framework. Periksa overflow, sticky/fixed elements, virtual keyboard, safe area, touch target, font loading, image crop, empty state, long content, dan localization expansion. Bandingkan screenshot dengan referensi pada viewport dan state yang sama; jelaskan toleransi perbedaan bila rendering lintas platform memang bervariasi.


## 20. Netralitas art direction dan metode desain

- Tidak ada estetika bawaan: minimalis, maksimalis, brutalist, editorial, skeuomorphic, flat, glassmorphism, corporate, playful, atau gaya lain dipilih berdasarkan brief dan audiens.
- Tidak ada font, palet, radius, layout, motion language, icon set, atau design system yang wajib dipakai lintas proyek. Contoh dalam modul adalah referensi, bukan default.
- Jangan mengubah desain menjadi lebih minimal, lebih dekoratif, lebih modern, atau lebih konvensional kecuali itu sesuai brief atau memperbaiki masalah yang terukur.
- Proses design dapat dimulai dari user research, content model, wireframe, prototyping, existing components, visual reference, atau implementasi langsung sesuai konteks. Tidak semua proyek membutuhkan semua tahap.
- Mobile-first, desktop-first, component-first, token-first, dan pendekatan lain adalah pilihan metodologis. Pilih berdasarkan target platform, tim, dan kebutuhan.
- Audit anti-pattern tidak boleh menghapus pilihan yang sengaja diminta atau diperlukan oleh brand, pengguna, atau platform.


## 21. Creative direction engine: eksplorasi banyak gaya website

Gunakan bagian ini ketika user meminta desain baru, belum memberi arah visual, meminta pilihan gaya, tidak puas dengan desain saat ini, atau meminta AI menentukan art direction. Tujuannya bukan sekadar mengganti warna dan font, tetapi menghasilkan beberapa konsep yang benar-benar berbeda, menilai kecocokannya, lalu mengembangkan konsep terpilih menjadi sistem visual dan implementasi yang konsisten.

### 21.1 Cara menentukan arah

1. Baca tujuan produk, pengguna, konteks penggunaan, konten, brand, platform, kebutuhan bisnis, batas teknis, aksesibilitas, dan referensi yang tersedia.
2. Periksa proyek yang sudah ada: identitas brand, komponen, token, aset, halaman aktif, dan pola yang telah disetujui. Pertahankan hal yang masih relevan; jangan menganggap desain lama harus dipertahankan seluruhnya atau dibuang seluruhnya.
3. Bila arah belum ditentukan, lakukan eksplorasi beberapa konsep sebelum implementasi penuh. Untuk brief terbuka, hasilkan **4 sampai 6 arah visual yang berbeda secara substantif**. Bila user meminta eksplorasi luas, perluas menjadi **6 sampai 10 konsep** atau jumlah yang diminta. Untuk tugas kecil atau brief yang sangat spesifik, jumlah dapat lebih sedikit.
4. Bedakan konsep pada beberapa dimensi sekaligus, bukan hanya warna: komposisi, tipografi, kepadatan, grid, bentuk, imagery, treatment konten, navigasi, interaksi, motion, dan karakter brand.
5. Setiap konsep harus memiliki alasan yang terhubung dengan pengguna dan tujuan produk. Hindari daftar nama gaya tanpa penerjemahan menjadi keputusan desain.
6. Bandingkan konsep dengan kriteria yang relevan, misalnya kesesuaian brand, keterbacaan, usability, diferensiasi, aksesibilitas, responsivitas, kelayakan implementasi, performa, dan biaya pemeliharaan.
7. Jika user meminta AI memilih, pilih konsep paling kuat berdasarkan kriteria tersebut dan lanjutkan tanpa menunggu persetujuan. Jika user meminta pilihan, tampilkan opsi dan rekomendasi beserta trade-off utama.

### 21.2 Ruang eksplorasi gaya

Gunakan kategori berikut sebagai kosakata eksplorasi, bukan menu tertutup atau template wajib. AI boleh membuat arah orisinal, menggabungkan beberapa pendekatan, atau menyimpang dari kategori ini jika hasilnya lebih sesuai.

- **Editorial / publication:** hirarki tipografi kuat, grid editorial, citra dan teks sebagai narasi.
- **Swiss / international typographic:** grid terstruktur, tipografi presisi, komposisi informatif.
- **Minimal / restrained:** elemen terpilih, ruang kosong terukur, fokus pada konten dan fungsi.
- **Maximalist / expressive:** warna, tipografi, pola, dan komposisi berani dengan hierarki yang tetap terbaca.
- **Brutalist / raw web:** struktur terbuka, garis tegas, kontras dan tipografi dominan.
- **Neo-brutalist:** bentuk tegas dan kontras tinggi dengan sistem komponen yang tetap usable.
- **Luxury / premium:** material visual, ritme, detail, tipografi, dan ruang yang mendukung persepsi kualitas.
- **Playful / character-led:** ilustrasi, bentuk, warna, micro-interaction, dan ekspresi yang sesuai audiens.
- **Technical / data-dense:** informasi kompleks, tabel, diagram, kontrol, dan navigasi yang efisien.
- **Product-led / SaaS:** orientasi tugas, demonstrasi fitur, kejelasan nilai, dan alur konversi.
- **Retro / archival / nostalgic:** referensi periode atau media tertentu dengan penerapan yang konsisten, bukan sekadar filter.
- **Organic / natural:** bentuk, tekstur, warna, fotografi, dan gerak yang terinspirasi konteks alam atau material.
- **Futuristic / speculative:** sistem visual eksperimental yang tetap menjaga kejelasan, performa, dan kegunaan.
- **Cultural / place-specific:** elemen visual yang bersumber dari konteks budaya/lokal yang benar-benar relevan; hindari stereotip atau dekorasi tanpa riset.

Kategori tersebut dapat diterjemahkan menjadi banyak variasi: typographic-led, image-led, illustration-led, grid-led, asymmetric, modular, immersive, dense, sparse, tactile, motion-led, monochrome, chromatic, high-contrast, muted, dan kombinasi lainnya.

### 21.3 Format kartu konsep

Setiap opsi yang ditampilkan harus cukup konkret agar dapat dibandingkan. Gunakan ringkasan seperti berikut:

```text
Concept ID / Name:
Core idea:
Target audience and use case:
Visual character / mood:
Layout and composition:
Typography direction:
Color system:
Shape, border, radius, depth:
Image / illustration / icon treatment:
Navigation and interaction:
Motion behavior:
Responsive behavior:
Accessibility considerations:
Implementation implications:
Strengths:
Trade-offs / risks:
Representative screen or component:
```

Nama konsep harus membedakan gagasan, bukan sekadar nama warna. Hindari opsi yang sebenarnya sama dengan variasi palet tipis. Minimal beberapa dimensi visual dan perilaku harus berbeda.

### 21.4 Preview dan prototyping

- Bila tool desain, image generation, browser, atau kemampuan membuat prototipe tersedia, buat preview yang mewakili tiap arah: misalnya hero, dashboard viewport, halaman produk, komponen inti, atau style tile. Pilih bentuk preview sesuai jenis produk.
- Bila memungkinkan, buat beberapa varian dalam satu file/branch/prototype terpisah agar perbandingan langsung dan tidak merusak hasil utama.
- Untuk website, validasi minimal satu viewport desktop dan satu viewport mobile untuk konsep yang masuk shortlist. Gunakan konten representatif, bukan lorem ipsum sebagai pengganti struktur konten final.
- Jika hanya dapat memberikan spesifikasi teks, nyatakan bahwa opsi tersebut belum diwujudkan sebagai preview visual. Jangan mengklaim telah membuat mockup atau screenshot.
- Jangan mengimplementasikan seluruh opsi sebagai produk penuh. Buat preview representatif, pilih arah, lalu kembangkan pilihan tersebut.

### 21.5 Dari konsep menjadi sistem desain

Setelah arah dipilih atau ditentukan:

1. Terjemahkan konsep menjadi token: warna semantik, typography scale, spacing, grid, breakpoint, radius, border, elevation, motion, dan state.
2. Tetapkan aturan komposisi untuk halaman, section, card, form, navigasi, tabel, media, dan komponen khusus produk.
3. Buat contoh komponen utama beserta state default, hover, focus, active, disabled, loading, empty, error, dan success sesuai kebutuhan.
4. Tetapkan aturan penggunaan gambar, crop, rasio, ilustrasi, ikon, tekstur, dan dekorasi.
5. Terapkan konsisten, tetapi izinkan variasi yang punya fungsi hierarki atau konteks.
6. Simpan keputusan yang disetujui ke Style Bible atau dokumentasi proyek bila proyek berlanjut.

### 21.6 Evaluasi kualitas konsep dan implementasi

Nilai setiap opsi secara kontekstual. Periksa apakah desain:

- Menyelesaikan tugas pengguna dan mendukung tujuan produk.
- Memiliki identitas yang dapat dibedakan dari template generik.
- Memiliki hierarki, ritme, komposisi, dan tipografi yang sengaja dirancang.
- Memperlakukan konten nyata dengan baik, termasuk konten panjang, kosong, error, dan data padat.
- Dapat digunakan pada ukuran layar dan input method sasaran.
- Memenuhi kebutuhan aksesibilitas dan reduced motion.
- Layak diimplementasikan dan dipelihara di environment target.
- Tidak mengorbankan usability hanya demi keunikan visual.

Jangan memberi skor numerik yang seolah objektif bila kriterianya belum didefinisikan. Bila memakai scoring matrix, jelaskan bobot dan dasar penilaiannya. Pilihan yang paling dekoratif atau paling tidak biasa tidak otomatis menjadi pilihan terbaik.
