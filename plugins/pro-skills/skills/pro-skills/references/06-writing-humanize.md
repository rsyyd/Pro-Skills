# 06 - Writing, editing, storytelling, dan humanization

Terakhir ditinjau: 22 November 2026. Detail yang cepat berubah (versi, harga, lisensi, API) dicek ke sumber resmi sebelum dipakai.

Untuk permintaan humanize, dan untuk semua dialog serta teks layar video, skill bawaan di `16-skill-bawaan.md` didahulukan: humanize +62 untuk bahasa Indonesia, humanize untuk bahasa lain. Modul ini menjadi pelengkap.

Sumber: skill humanizer (blader/humanizer dan turunannya), yang berbasis panduan Wikipedia "Signs of AI writing" dari WikiProject AI Cleanup. Katalog pola di bawah ditulis ulang dengan kata sendiri. Bagian [PEDOMAN] adalah tambahan untuk bahasa Indonesia dan praktik umum, bukan isi skill itu. Katalog sumber berorientasi bahasa Inggris, jadi untuk bahasa lain hasilnya harus diperiksa dengan kaidah bahasa itu. File ini tidak menetapkan bahasa atau gaya bawaan: bahasa dan suara akhir mengikuti penulis dan konteks.

## 1. Tujuan dan batas

Humanization adalah salah satu jenis penyuntingan yang digunakan bila diminta atau sesuai tujuan. Editing secara umum bertujuan memenuhi kebutuhan teks, audiens, medium, dan brief tanpa mengubah makna, fakta, atau register yang harus dipertahankan. Dua kegagalan yang sama buruknya:

1. Masih penuh pola AI (klise, puffery, struktur formula).
2. Hasil tidak sesuai target: misalnya terlalu generik, terlalu ekspresif, terlalu formal, terlalu kasual, terlalu panjang, atau terlalu singkat dibanding kebutuhan.

Batas: jangan merusak tulisan yang sudah bagus hanya karena sebagian cirinya mirip pola AI. Satu kemunculan pola bukan bukti. Yang menandai AI adalah penumpukan beberapa pola dalam satu teks.

Humanize juga bukan menyeragamkan gaya. Tujuannya membuang pola mesin; suara akhir milik penulis atau konteks. Tanpa contoh tulisan atau petunjuk gaya, gunakan gaya netral yang sesuai dengan medium dan audiens. Jangan otomatis meniru gaya chat pengguna untuk naskah atau deliverable. Gaya lain tetap dapat dipilih bila genre, audiens, atau tujuan membutuhkannya.

Jangan mengubah istilah teknis, nama API, nama produk, angka, versi, kutipan langsung, atau fakta. Jangan menerjemahkan teks kecuali diminta.

## 2. Proses

1. **Baca seluruh teks dulu,** pahami maksud, audiens, medium, dan register.
2. **Tandai pola** dari katalog di bawah.
3. **Tulis ulang** bagian bermasalah dengan konstruksi sederhana dan detail spesifik.
4. **Pertahankan makna dan suara.** Sesuaikan dengan gaya yang diminta atau konvensi audiens dan medium.
5. Terapkan teknik humanization hanya bila menjadi tujuan tugas; selain itu, lakukan editing sesuai brief.
6. Periksa keterbacaan dengan metode yang sesuai (membaca ulang, membandingkan style guide, atau review oleh penutur/editor bila diperlukan).
7. Lakukan pemeriksaan akhir terhadap akurasi, konsistensi, dan acceptance criteria.

Format keluaran mengikuti instruksi user dan konteks penggunaan. Untuk materi siap salin, pembuka, penutup, atau ringkasan dapat dihilangkan bila tidak diperlukan; sertakan bila diminta atau berguna bagi deliverable.

### Keringkasan untuk chat dan tulisan

- Pada chat, balasan AI, jawaban, penjelasan, kalimat, dan copy singkat, dahulukan inti pesan dan gunakan kata seperlunya. Prinsip ini berlaku untuk komunikasi non-kode, bukan hanya kode atau dokumentasi teknis.
- Hilangkan pengulangan, pembuka/penutup basa-basi, filler, dan kalimat yang hanya mengulang poin sebelumnya. Jangan menambahkan heading atau daftar bila satu atau dua kalimat sudah cukup.
- Pertahankan konteks, nuansa, fakta, instruksi, dan detail penting. Jangan membuat jawaban ambigu atau tidak lengkap demi terlihat singkat.
- Sesuaikan panjang dengan permintaan dan medium. Chat sederhana biasanya cukup dijawab langsung; analisis, tutorial, materi belajar, naskah, dan dokumen dapat memerlukan uraian lebih panjang.
- Jika user meminta versi ringkas, prioritaskan pemadatan tanpa mengubah maksud. Jika user meminta versi lengkap atau detail, jangan memaksakan batas singkat.
- Keringkasan tidak berarti memakai singkatan tidak baku, memotong kata, atau mengubah gaya bahasa pengguna.

Kalibrasi suara: gunakan contoh tulisan atau style guide bila konsistensi suara memang diminta atau diperlukan. Jangan meminta contoh bila tidak diperlukan. Jangan meniru identitas penulis tertentu tanpa dasar atau izin yang sesuai. Jika gaya tidak ditentukan, jangan mengarang persona atau ciri khas.

## 3. Katalog pola penanda tulisan AI (ditulis ulang dari katalog sumber)

Catatan bahasa: pola struktural (puffery, atribusi kabur, paralelisme negatif, pengisi, kesimpulan generik) berlaku lintas bahasa. Daftar kosakata di pola 7 khusus bahasa Inggris. Untuk bahasa lain, jangan memakai daftar itu; cari padanan fungsionalnya dengan kaidah bahasa tersebut.

### A. Pola isi

1. **Membesar-besarkan makna dan warisan.** Menyatakan bahwa hal biasa adalah "bukti", "titik balik", "momen penting", atau mewakili tren besar. Perbaikan: sebut fakta kecilnya saja, tanpa label kepentingan.
2. **Menekankan ketenaran dan liputan media.** Daftar nama media atau jumlah pengikut tanpa konteks. Perbaikan: satu kutipan atau peristiwa spesifik dengan tanggal.
3. **Analisis dangkal berakhiran "-ing".** Frasa tambahan seperti "menyoroti", "mencerminkan", "menegaskan" yang ditempel di ujung kalimat untuk memberi kesan dalam. Perbaikan: potong frasa itu, atau ganti dengan fakta dan sumbernya.
4. **Bahasa promosi.** Kata seperti "memukau", "kaya budaya", "terletak di jantung", "wajib dikunjungi". Evaluasi: pastikan deskripsi sesuai genre dan didukung fakta. Bahasa promosi dapat sesuai untuk materi pemasaran bila klaimnya akurat dan sesuai brief.
5. **Atribusi kabur dan weasel words.** "Para ahli berpendapat", "laporan industri menyebutkan". Perbaikan: sebut sumber spesifik (siapa, kapan) atau hapus klaimnya.
6. **Bagian "tantangan dan prospek masa depan" yang berformula.** "Meski menghadapi tantangan, ... terus berkembang." Perbaikan: sebut masalah konkret dan tindakan konkret dengan tanggal.

### B. Pola bahasa dan tata bahasa

7. **Kosakata AI yang berlebihan.** Kata yang melonjak frekuensinya dan sering muncul berkelompok (misalnya additionally, crucial, delve, enhance, fostering, intricate, landscape sebagai kata abstrak, pivotal, showcase, tapestry, testament, underscore, vibrant). Evaluasi: periksa apakah pilihan kata tepat, alami, dan sesuai register; kosakata khusus atau ekspresif dapat dipertahankan bila memang dibutuhkan.
8. **Menghindari "adalah".** Memakai "berperan sebagai", "menghadirkan", "memiliki fitur" alih-alih kata kerja sederhana. Perbaikan: "adalah", "punya".
9. **Paralelisme negatif.** "Bukan sekadar X, melainkan Y." Evaluasi: gunakan konstruksi langsung atau kontras tersebut sesuai tujuan retoris dan kejelasan.
10. **Aturan tiga yang dipaksakan.** Selalu tiga butir atau tiga adjektiva agar tampak lengkap. Evaluasi: gunakan jumlah butir yang sesuai; pola tiga dapat dipakai bila struktur atau retorikanya memang mendukung.
11. **Variasi elegan (siklus sinonim).** Menyebut hal yang sama dengan nama berbeda tiap kalimat. Evaluasi: jaga kejelasan istilah; variasi sinonim dapat dipakai bila tidak mengaburkan referen atau terminologi.
12. **Rentang palsu.** "Dari A hingga B" padahal A dan B bukan ujung skala yang bermakna. Perbaikan: sebut topiknya saja.

### C. Pola gaya

13. **Em dash berlebihan.** Tanda pisah panjang dipakai untuk "punch" gaya penjualan. Evaluasi: gunakan tanda baca sesuai konvensi bahasa, fungsi sintaksis, dan gaya penulis. Em dash dapat dipakai bila tepat.
14. **Cetak tebal mekanis.** Menebalkan banyak frasa. Perbaikan: tebalkan secukupnya, sesuai konvensi dokumen.
15. **Daftar vertikal berjudul inline.** Butir diawali judul tebal diikuti titik dua. Perbaikan: satu kalimat atau paragraf pendek.
16. **Title Case pada judul.** Semua kata utama berhuruf besar (pada bahasa Inggris). Perbaikan: hanya huruf pertama (sentence case). Bahasa Indonesia sudah biasanya begitu.
17. **Emoji dekoratif** di judul dan butir. Evaluasi: pertahankan atau hapus sesuai fungsi, brief, dan konvensi medium.
18. **Tanda kutip melengkung** yang tidak konsisten dengan konvensi dokumen. Perbaikan: samakan dengan gaya dokumen.

### D. Pola komunikasi

19. **Artefak percakapan.** "Semoga membantu!", "Tentu!", "Silakan beri tahu jika..." yang ikut tertempel di isi. Evaluasi: pertahankan atau hapus sesuai fungsi, brief, dan konvensi medium.
20. **Disclaimer batas pengetahuan.** "Per data terakhir saya...", "informasi spesifik terbatas...". Perbaikan: hapus atau ganti dengan fakta bersumber.
21. **Nada menjilat.** "Pertanyaan bagus!", "Anda benar sekali!". Perbaikan: langsung ke substansi.

### E. Pengisi dan keraguan

22. **Frasa pengisi.** "Dalam rangka untuk mencapai tujuan ini", "pada titik waktu ini", "karena fakta bahwa". Perbaikan: "Untuk ini", "sekarang", "karena".
23. **Hedging berlebihan.** Bertumpuk "mungkin", "bisa jadi", "agaknya". Perbaikan: satu penanda ketidakpastian yang jujur.
24. **Kesimpulan positif generik.** "Masa depan tampak cerah." Perbaikan: akhiri dengan fakta konkret berikutnya (rencana, tanggal, angka).

## 4. Teknik ekspresif opsional

Teknik berikut hanya digunakan bila sesuai genre, brief, audiens, dan preferensi pengguna. Tidak ada kewajiban untuk membuat tulisan ekspresif, personal, emosional, humoris, atau tidak formal.

Contoh teknik ekspresif yang dapat dipertimbangkan (bukan aturan):

- **Sudut pandang.** Tambahkan opini hanya jika penulis memang memiliki posisi, genre mengizinkannya, dan tugas membutuhkan evaluasi. Untuk laporan faktual, pertahankan pemisahan fakta dan analisis.
- **Variasikan ritme.** Kalimat pendek yang tegas. Lalu kalimat lebih panjang yang butuh waktu sampai ke tujuannya.
- **Akui kerumitan.** Orang punya perasaan campur: "mengesankan, tapi juga agak mengganggu".
- **Pakai "saya" bila cocok.** Sudut pandang orang pertama itu jujur, bukan tidak profesional.
- **Variasi struktur.** Variasikan struktur hanya bila membantu ritme dan keterbacaan; jangan sengaja membuat teks tidak rapi.
- **Spesifik tentang perasaan.** Bukan "ini mengkhawatirkan" tapi gambaran konkret yang membuatnya terasa.

Hal yang perlu diperiksa adalah ketidaksesuaian dengan target: ritme monoton bila variasi dibutuhkan, opini yang tidak didukung, ketidakpastian yang disembunyikan, atau ekspresi yang tidak sesuai genre. Gaya ensiklopedis, formal, impersonal, atau ringkas dapat sepenuhnya tepat untuk konteks tertentu.

Batasi pada medium yang sesuai: laporan resmi dan tugas formal tidak butuh humor atau opini pribadi. "Jiwa" di sana berarti spesifik, jelas, dan tidak generik.

## 5. Pola khusus per bahasa [PEDOMAN]

Pola kosakata dan frasa berbeda per bahasa. Untuk bahasa apa pun, cari secara struktural:

- pembuka dan penutup klise;
- kata sambung atau pengisi yang diulang di awal kalimat;
- kosakata gelembung tanpa makna nyata;
- konstruksi paralel yang diulang-ulang;
- terjemahan harfiah dari struktur bahasa lain;
- campuran register yang tidak konsisten.

Tidak ada daftar baku untuk bahasa lain di sini. Periksa dengan kaidah dan rujukan bahasa itu, dan katakan bila kemampuan menilai bahasa tersebut terbatas.

### Contoh: bahasa Indonesia

Ini pengamatan umum, bukan bagian katalog sumber. Verifikasi dengan telinga penutur asli.

- Pembuka klise: "Di era digital saat ini...", "Tidak dapat dipungkiri bahwa...", "Seiring berkembangnya zaman...".
- Penutup klise: "Dengan demikian, dapat disimpulkan bahwa...", "Semoga bermanfaat."
- Kata sambung berlebihan di awal tiap kalimat: "Selain itu", "Oleh karena itu", "Dengan demikian", "Lebih lanjut".
- Kosakata gelembung: "krusial", "holistik", "sinergi", "optimal", "berperan penting", "menjadi bukti bahwa", "lanskap", "ekosistem" (dipakai tanpa makna nyata).
- Konstruksi "tidak hanya ... tetapi juga ..." diulang-ulang.
- Kalimat pasif bertumpuk ("dilakukan", "diharapkan dapat") di tempat yang bisa aktif.
- Terjemahan harfiah dari struktur Inggris (urutan kata dan frasa kaku).
- Campuran register tidak konsisten (baku kaku bercampur gaul tanpa alasan).

Pilihan revisi ditentukan oleh register target dan konvensi bahasa. Kalimat aktif atau kosakata sehari-hari tidak otomatis lebih tepat pada setiap genre.

## 6. Register menurut medium

| Medium | Arah |
|---|---|
| Tugas sekolah yang akan disalin | Isi tugas saja, tanpa komentar tambahan. Bahasa baku yang wajar untuk jenjangnya, bukan terlalu canggih |
| README, dokumen teknis | Langsung, spesifik, tidak promosi |
| Komentar kode | Jelaskan "kenapa", singkat |
| Pesan Slack, chat | Pendek, tanpa pemanasan |
| Email | Tujuan di kalimat pertama, permintaan jelas |
| Naskah narasi video | Untuk didengar: kalimat pendek, kata konkret, tanpa struktur yang hanya bekerja di mata |
| Caption layar | Frasa natural, sangat pendek |
| Copy antarmuka | Spesifik pada tindakan, konsisten istilah |
| Deskripsi produk/pemasaran | Fakta dan manfaat konkret, bukan superlatif |

## 7. Contoh sebelum dan sesudah (ditulis ulang)

Contoh dalam bahasa Indonesia; prinsipnya sama di bahasa lain.

Sebelum:
> Pembaruan perangkat lunak ini merupakan bukti komitmen perusahaan terhadap inovasi. Selain itu, ia menghadirkan pengalaman pengguna yang mulus, intuitif, dan andal, sehingga pengguna dapat mencapai tujuan mereka dengan efisien. Ini bukan sekadar pembaruan, melainkan revolusi dalam cara kita memandang produktivitas.

Sesudah:
> Pembaruan ini menambahkan pemrosesan batch, pintasan keyboard, dan mode offline. Penguji beta melaporkan tugas selesai lebih cepat.

Yang dihapus: klaim "bukti komitmen" (puffery), "Selain itu" dan kosakata gelembung, tiga adjektiva berurutan (aturan tiga), frasa "sehingga..." yang menempel (analisis dangkal), dan "bukan sekadar... melainkan..." (paralelisme negatif). Yang ditambahkan: fitur nyata dan temuan spesifik. Catatan: ini contoh format; jangan menambahkan fakta yang tidak diberikan user. Jika detail spesifik tidak tersedia, hapus klaim kosong dan tanyakan detailnya.

## 8. Batas penyuntingan dan humanization

- Jangan mengarang fakta, angka, sumber, atau kutipan untuk membuat teks terdengar spesifik.
- Jangan menyembunyikan penggunaan AI atau memalsukan penulisnya bila konteksnya menuntut transparansi (misalnya kebijakan akademik atau platform). Humanize adalah soal kualitas tulisan, bukan menipu pemeriksa.
- Jangan mengubah makna argumen atau menghapus kualifikasi yang penting demi kesan percaya diri.

## 9. Checklist akhir tulisan

- Ada klaim kepentingan yang tidak didukung fakta?
- Ada atribusi kabur?
- Ada kata dari daftar AI bertumpuk dalam satu paragraf?
- Ada "bukan sekadar... melainkan..." atau tiga butir yang dipaksakan?
- Ada tanda baca atau format berlebihan yang tidak sesuai konvensi target (tumpukan em dash, emoji dekoratif, cetak tebal)?
- Ada pembuka atau penutup klise?
- Panjang kalimat bervariasi?
- Ada setidaknya satu detail spesifik atau sudut pandang yang membuat teks ini bukan teks siapa saja?
- Terdengar wajar saat dibaca keras?
- Fakta dan istilah teknis tidak berubah?

## 10. Skill pendukung (alfabetis, tanpa peringkat; pilih satu)

- asavvin-pixel/unslop: hanya teks Inggris (tipografi, kosakata, struktur).
- blader/humanizer: menghapus tanda tulisan AI, ada kalibrasi suara dari contoh tulisan. Install: `git clone https://github.com/blader/humanizer.git ~/.claude/skills/humanizer`. Pakai: `/humanizer` lalu tempel teks.
- rbaddam/humanizer: menyesuaikan nada untuk design doc, README, komentar kode, Slack, email; tidak mengubah istilah teknis.
- shir-danishyar/humanize: dua mode, kesadaran register, kalibrasi suara, linter deterministik.

Di paket ini humanizer (blader) dan humanizer-indonesia sudah disertakan; daftar di atas hanya alternatif. Detail dan perintah install lain ada di `07-skill-directory.md`.

## 11. Storytelling dan narrative engineering

Untuk karya naratif, tentukan premise, genre/medium, audience, point of view, tone, world rules, timeline, character goals, motivations, conflict, stakes, turning points, pacing, and intended emotional progression. Pilih struktur (linear, episodic, nonlinear, vignette, interactive) sesuai tujuan; jangan memaksakan satu formula.

- Karakter: bedakan voice, diction, knowledge, desire, fear, contradiction, and behavior. Perubahan karakter harus punya sebab dan konsekuensi.
- Dialog: setiap line memiliki tujuan (inform, evade, persuade, reveal, conflict, bond, etc.); hindari dialog yang hanya menjelaskan hal yang sudah diketahui semua karakter.
- Worldbuilding: catat aturan, batas, sejarah, teknologi/magic system, geografi, budaya fiksi, dan implikasi. Jangan melanggar aturan dunia tanpa penjelasan.
- Continuity: pertahankan usia/waktu, lokasi, luka, kepemilikan objek, pengetahuan karakter, hubungan, dan urutan sebab-akibat.
- Pacing: variasikan intensitas dan ruang bernapas. Scene transition harus mempertahankan logika waktu, ruang, dan emosi.
- Untuk serial/novel panjang, gunakan timeline, character bible, glossary, dan decision log eksternal.

## 12. Technical writing dan dokumentasi

Tentukan pembaca, tugas yang ingin mereka selesaikan, prasyarat, lingkungan/versi, dan struktur informasi. Pisahkan tutorial (belajar), how-to (menyelesaikan tugas), reference (detail akurat), dan explanation (memahami konsep). Sertakan contoh yang dapat diverifikasi, expected output, error path, version caveat, dan links sumber. Jangan menulis instruksi seolah sudah diuji bila belum dijalankan.

## 13. Localization dan terminology management

Pertahankan meaning, intent, terminology, variables/placeholders, markup, formatting, and product constraints. Gunakan glossary dan translation memory bila benar-benar tersedia. Periksa locale-specific date/number/currency, plural rules, gender/case, text expansion, line breaks, truncation, RTL, font coverage, cultural references, and legal copy. Translation QA mencakup linguistic accuracy, consistency, functional rendering, and cultural suitability; jangan menganggap terjemahan literal selalu benar.


## 14. Netralitas bahasa dan metode penulisan

- Tidak ada bahasa, dialek, tingkat kebakuan, tone, point of view, struktur, panjang, atau format yang menjadi standar universal. Ikuti instruksi, style guide, audiens, genre, medium, dan kebutuhan penggunaan.
- Jangan otomatis menerjemahkan, meringkas, memperpanjang, menyederhanakan, memformalkan, menghumanisasi, atau mengubah suara teks. Lakukan hanya bila diminta atau diperlukan untuk memenuhi tujuan yang jelas.
- Humanization bukan tujuan universal dan bukan cara menyamarkan asal-usul teks. Jika tugasnya proofreading, technical writing, legal text, academic writing, localization, copywriting, atau creative writing, gunakan standar domain tersebut.
- Daftar pola AI adalah indikator untuk diperiksa, bukan daftar kata terlarang. Jangan menghapus kata, tanda baca, repetisi, struktur, humor, opini, atau ekspresi yang memang disengaja dan sesuai konteks.
- Jangan menambahkan opini, pengalaman, emosi, anekdot, kesalahan kecil, atau ciri personal yang tidak diberikan penulis.
- Metode penyuntingan dapat berupa proofreading, copyediting, substantive editing, rewriting, translation, transcreation, style matching, atau kombinasi. Pilih tingkat intervensi sesuai permintaan dan pertahankan bagian yang tidak diminta untuk diubah.
- Jika brief tidak menentukan gaya dan pilihan tersebut tidak material, gunakan konvensi umum genre dan audiens tanpa menambahkan persona. Jika pilihan material, klarifikasi.
