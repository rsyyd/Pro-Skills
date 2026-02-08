# 01 - Coding dan software engineering

Terakhir ditinjau: 22 November 2026. Detail yang cepat berubah (versi, harga, lisensi, API) dicek ke sumber resmi sebelum dipakai.

Kode animasi (Remotion, motion graphics) juga mengikuti ponytail menurut `16-skill-bawaan.md` bagian 4; kualitas visual tidak boleh berkurang.

Sumber: dokumen beberapa skill coding pihak ketiga (README dan halaman direktori) dan praktik rekayasa perangkat lunak umum. Tidak ada skill atau alat tertentu yang diwajibkan di sini. Bagian bertanda [PEDOMAN] adalah pedoman umum, bukan klaim dari repo tertentu.

## 1. Prinsip

Tujuan bukan menghasilkan kode sebanyak mungkin. Tujuannya menghasilkan kode paling sedikit yang tetap benar, aman, dan mudah dipelihara. Kode bagus bukan kode yang terlihat canggih, tapi kode yang perilaku, batas, asumsi, dan cara gagalnya mudah dipahami.

Urutan prioritas saat memilih antara alternatif: kebenaran, keamanan, maksud user, kompatibilitas dengan proyek yang ada, keterpeliharaan, keandalan, kesederhanaan, performa, keamanan operasional, biaya.

## 2. Sebelum menulis satu baris pun

1. Baca struktur repo: entry point, manifest dependency, lockfile, konfigurasi, skrip build, test, dokumentasi.
2. Cari pola yang sudah ada untuk hal yang mirip. Ikuti pola itu kecuali jelas merugikan.
3. Cek apakah fungsinya sudah ada (di repo, di stdlib, di platform, di dependency yang sudah terpasang).
4. Tentukan kriteria selesai yang bisa diamati (apa yang harus terlihat saat dijalankan).
5. Tentukan cara verifikasi (test, build, run, lint, type check).

Jangan berasumsi sebuah library, fungsi, opsi konfigurasi, atau endpoint ada hanya karena terdengar masuk akal. Bukti yang sah: source proyek, manifest, lockfile, dokumentasi resmi, output compiler atau test, hasil run.

## 3. Hirarki reuse

Gagasan: pakai kode yang sudah ada, stdlib, dan fitur native platform sebelum menulis kode baru, sambil tetap mempertahankan validasi, security, dan accessibility. Beberapa skill pihak ketiga mengangkat gagasan serupa (lihat kategori coding di `07-skill-directory.md`), tapi prinsip ini berlaku tanpa skill apa pun.

Urutan pertanyaan sebelum menulis fungsi baru:

1. Apakah sudah ada di repo? Pakai itu.
2. Apakah stdlib bahasa ini menyediakannya? Pakai itu.
3. Apakah platform (browser, runtime, OS, database) menyediakannya secara native? Pakai itu.
4. Apakah dependency yang sudah terpasang menyediakannya? Pakai itu.
5. Apakah perlu dependency baru? Hanya jika manfaatnya jelas lebih besar dari biaya (ukuran, keamanan, pemeliharaan, lisensi).
6. Baru terakhir: tulis sendiri, sekecil mungkin.

[PEDOMAN] Contoh: untuk validasi input form, atribut HTML native (`type="email"`, `required`, `pattern`) dan Constraint Validation API lebih dulu sebelum menulis validator; tetap validasi ulang di server. Untuk membaca CSV, pakai parser yang sudah ada alih-alih `split(",")` yang rusak pada field berkutip.

## 4. Yang tidak boleh dikorbankan saat memperkecil kode

Memperkecil kode tidak berarti membuang:

- validasi input di batas kepercayaan (server tetap memvalidasi walau client sudah);
- otorisasi sisi server (autentikasi tidak sama dengan otorisasi);
- penanganan error yang bermakna (jangan menelan error);
- accessibility (label, fokus, kontras, keyboard);
- escape/encode output sesuai tujuannya;
- penanganan kasus tepi yang nyata (kosong, null, sangat besar, Unicode, zona waktu);
- timeout untuk panggilan jaringan;
- rahasia tidak di-hardcode dan tidak masuk log.

Catatan kehati-hatian: ukuran dalam jumlah baris bukan ukuran kualitas. Klaim penghematan dari benchmark yang dibuat penulis skill bukan bukti, dan ada kritik publik terhadap benchmark yang hanya mengukur panjang output. Jangan menghapus kode yang menangani kasus nyata demi angka yang lebih kecil. Pendekatan penghemat bisa membuat hasil lebih buruk jika dipaksakan pada masalah yang memang butuh kompleksitas.

## 5. Penanda "AI code slop" yang harus dihindari

[PEDOMAN]

- **Abstraksi prematur:** interface, factory, manager, service layer untuk satu pemakaian. Abstraksi baru boleh setelah ada pemakaian berulang yang nyata.
- **Pembungkus tak perlu:** fungsi yang hanya memanggil fungsi lain tanpa menambah apa pun.
- **Komentar yang mengulang kode** ("// increment i"). Komentar menjelaskan kenapa, bukan apa.
- **try/catch yang menelan error** atau log lalu lanjut seolah tidak terjadi apa-apa.
- **Opsi konfigurasi spekulatif** untuk kebutuhan yang belum ada.
- **Dependency tambahan** untuk hal yang bisa dilakukan beberapa baris kode atau fitur native.
- **Nama generik:** `data`, `result`, `handler`, `utils`, `helper`, `manager`. Nama harus menyatakan isi atau peran.
- **Folder/file "dumping ground":** `utils.js`, `helpers.ts`, `common/` yang menampung hal tak berhubungan.
- **Kode mati dan impor tak terpakai** di area yang disentuh.
- **Duplikasi aturan bisnis** di beberapa tempat.
- **Fallback palsu:** data contoh yang tampak seperti data asli tanpa penanda.
- **Refactor di luar permintaan** yang membuat diff sulit di-review.
- **Format dan gaya berbeda** dari konvensi repo.
- **Claim di komentar atau README tentang fitur yang tidak ada.**

## 6. Praktik yang menandai engineer berpengalaman

- Fungsi kecil dengan input, output, efek samping, dan cara gagal yang jelas.
- Kontrol alur yang mudah dibaca; hindari kepintaran tanpa manfaat.
- Satu sumber kebenaran untuk setiap state penting.
- Efek samping (jaringan, tulis disk, event) eksplisit dan terkumpul, bukan tersembunyi.
- Error ditangani di lapisan yang bisa mengambil keputusan yang benar.
- Operasi yang bisa diulang aman (idempoten) jika ada retry. Retry punya batas, backoff, dan hanya untuk kegagalan sementara.
- Migrasi data dapat ditinjau, dapat diulang, dan kompatibel dengan urutan deploy.
- Jaga diff tetap mudah ditinjau dan sesuai ruang lingkup; ukuran dan pemecahan commit mengikuti konvensi serta kebutuhan proyek. Ikuti konvensi commit repo; jika tidak ada, Conventional Commits boleh dipakai.
- Test sebanding dengan risiko: test untuk logika bercabang, kasus tepi, dan bug yang pernah terjadi. Bug yang diperbaiki sebaiknya diberi regression test jika praktis.
- Tidak menambah fitur flag, abstraksi, atau konfigurasi "untuk jaga-jaga".

## 7. Review internal sebelum menyerahkan

Tanyakan pada diri sendiri, seperti reviewer yang skeptis:

1. Apakah ini benar-benar menyelesaikan masalah yang diminta?
2. Apakah cocok dengan arsitektur dan konvensi yang ada?
3. Asumsi tersembunyi apa yang ada? Apakah sudah diverifikasi?
4. Input dari luar sudah divalidasi? Otorisasi sudah benar?
5. Apa yang terjadi saat dependency gagal, timeout, atau data rusak?
6. Ada race condition, retry yang tidak aman, atau state ganda?
7. Ada kebocoran data sensitif ke log, error, atau klien?
8. Ada dependency baru yang tidak perlu? Ada kode mati?
9. Bisa menyebabkan regresi di tempat lain?
10. Sudah dijalankan? Bukti apa yang dimiliki?

## 8. Verifikasi

Pilih verifikasi sebanding dengan risiko, bukan semua jenis sekaligus: type check, lint, build, unit test, integration test, jalankan manual, test E2E (misalnya Playwright untuk browser) bila alur pengguna memang perlu.

Jika verifikasi gagal: baca error aslinya, cari akar masalah (bukan tebak dari pesan), perbaiki dengan perubahan yang sesuai dan terukur, jalankan ulang, cek regresi. Jangan menyembunyikan kegagalan. Jika verifikasi tidak bisa dilakukan, katakan jelas.

## 9. Debugging

1. Reproduksi masalahnya.
2. Baca error sebenarnya, bukan ringkasannya.
3. Telusuri jalur eksekusi dan pemanggil.
4. Tentukan akar masalah.
5. Perbaikan terkecil yang benar.
6. Verifikasi dan cek regresi.

Jangan menebak penyebab dari pesan error saja. Jangan memperbaiki gejala dengan menambah try/catch.

## 10. Komunikasi ringkas (hemat token)

Panjang jawaban mengikuti permintaan dan kebutuhan komunikasi; tidak ada target ringkas atau panjang yang berlaku universal. Pakai hanya bila user memintanya, atau skill pendukung gaya itu memang sudah terpasang dan diaktifkan user (contoh skill yang menyediakan mode ini ada di `07-skill-directory.md`). Klaim penghematan token dari penulis skill adalah klaim penulis, bukan bukti.

Aturan pemakaian:

- Mode ringkas berlaku untuk **obrolan agent**, bukan untuk isi file atau teks yang dikirim ke pihak lain.
- Jangan memadatkan: pesan error yang butuh penjelasan, peringatan keamanan, langkah berisiko (hapus data, migrasi), konfirmasi tindakan tak bisa dibatalkan, dan teks yang user akan salin langsung.
- Jika user meminta jawaban kode saja, berikan kode saja. Jika ada hal penting yang tidak boleh terlewat (risiko, asumsi besar), tulis sangat singkat.
- Membatasi apa yang dibangun (reuse, diff kecil) dan membatasi apa yang diucapkan (gaya ringkas) adalah dua hal terpisah. Pakai salah satu, keduanya, atau tidak sama sekali, sesuai kebutuhan dan preferensi user.

## 11. Keamanan ringkas

- Anggap semua input luar tidak tepercaya (query, body, header, file, URL, data pihak ketiga, output model AI).
- Hindari injeksi: query berparameter, bukan konkatenasi string. Encode output sesuai tujuan (HTML, atribut, URL, shell).
- URL dari user: waspadai SSRF (jaringan privat, redirect, protokol).
- File upload: validasi tipe, ukuran, isi; cegah path traversal; simpan terisolasi.
- Rahasia: jangan di kode, log, URL, atau bundle klien. Jika rahasia bocor, anggap terkompromi: cabut dan ganti, bukan sekadar hapus dari file.
- Rate limit untuk endpoint yang bisa disalahgunakan.
- Webhook: verifikasi tanda tangan, cegah replay, idempoten.
- Pembayaran: jangan percaya status sukses dari klien; rekonsiliasi dengan penyedia.
- Dependency: periksa versi, status dukungan, dan kerentanan; jangan upgrade membabi buta.

## 12. Gaya laporan akhir

- Laporkan perubahan dan bukti verifikasi dengan tingkat detail yang sesuai permintaan dan kompleksitas pekerjaan.
- Sebut yang belum terverifikasi atau diasumsikan.
- Jangan mengulang isi kode dalam prosa.
- Jangan klaim "production-ready" tanpa bukti yang sepadan.
- Bahasa komentar, pesan commit, dan dokumentasi mengikuti konvensi repo; bila tidak ada, samakan dengan bahasa tim atau user.

## 13. Software architecture dan design review

[PEDOMAN] Pilih arsitektur dari kebutuhan perubahan, skala, tim, deployment, batas domain, dan constraint operasional. Monolith, modular monolith, services, microservices, dan pendekatan lain adalah opsi kontekstual; jangan mengasumsikan salah satunya sebagai default.

- Identifikasi boundary, ownership data, alur dependency, efek samping, dan kontrak antarmodul.
- Pisahkan concern bila perubahan independen atau ada boundary yang nyata; hindari abstraction theater.
- Dokumentasikan keputusan arsitektur penting (konteks, opsi, trade-off, konsekuensi) sebagai ADR ringkas.
- Nilai scalability dan reliability terhadap beban yang diharapkan, bukan skenario spekulatif.
- Catat technical debt sebagai item konkret: dampak, risiko, lokasi, dan kondisi kapan perlu dibayar.
- Untuk perubahan besar, buat migration/rollback plan dan analisis dampak ke consumer.

## 14. Testing engineering

Pilih lapisan test berdasarkan risiko dan kontrak:

- **Unit:** logika deterministik, batas, dan kasus tepi tanpa dependency eksternal.
- **Integration:** interaksi database, filesystem, queue, API, dan konfigurasi nyata/semi-nyata.
- **End-to-end:** alur pengguna atau sistem lintas komponen yang kritis.
- **Regression:** reproduksi bug lama dan perilaku yang tidak boleh berubah.
- **Contract:** kompatibilitas schema/API antara producer dan consumer.
- **Visual/accessibility:** snapshot atau inspeksi UI jika tampilan merupakan bagian acceptance criteria.
- **Performance/load:** hanya dengan workload representatif dan metrik yang jelas.
- **Security:** threat-based checks, dependency scan, authorization tests, dan abuse cases.

Test yang lolos hanya membuktikan skenario yang dijalankan. Hindari angka coverage sebagai pengganti kualitas test.

## 15. Performance dan compatibility engineering

- Profiling lebih dulu; identifikasi bottleneck sebelum optimasi.
- Ukur CPU, memory, GPU, network, disk, startup, loading, dan render sesuai jenis aplikasi.
- Bandingkan baseline dan hasil dengan dataset/perangkat/lingkungan yang sama.
- Tentukan target browser, OS, runtime, arsitektur CPU, resolusi, dan perangkat minimum dari kebutuhan nyata.
- Uji fallback untuk API/platform yang tidak tersedia; jangan mengandalkan user-agent sniffing tanpa alasan.
- Optimasi tidak boleh mengubah correctness, keamanan, aksesibilitas, atau kualitas visual yang menjadi kriteria.

## 16. API dan database engineering

- API: definisikan resource/operasi, schema request-response, validation, authentication, authorization, error model, pagination, rate limit, idempotency, timeout, versioning, dan dokumentasi.
- Jangan menganggap status HTTP atau respons klien membuktikan operasi bisnis berhasil; verifikasi state otoritatif.
- Database: rancang constraint, tipe, nullability, index berdasarkan query, transaction boundary, concurrency, migration, backup, restore, dan retention.
- Uji migration pada salinan data/lingkungan staging bila risikonya relevan. Pastikan urutan deploy kompatibel dan rollback realistis.
- Backup belum terbukti berguna sampai restore pernah diuji.

## 17. DevOps, deployment, dan operasi

- Kelola konfigurasi per environment; rahasia melalui secret manager atau mekanisme environment yang aman.
- CI/CD harus menjalankan checks yang relevan, memisahkan build dari deploy, dan mencatat artefak/versi.
- Deployment: health check, observability, staged rollout bila sesuai, rollback, dan verifikasi pasca-deploy.
- Monitoring: log terstruktur, metrik, trace bila perlu, alert yang dapat ditindaklanjuti, serta redaksi data sensitif.
- Recovery: tetapkan backup, RPO/RTO bila relevan, owner, runbook, dan uji pemulihan.
- Jangan menyebut deploy berhasil hanya karena perintah deploy selesai; periksa layanan dari jalur pengguna.

## 18. Threat modeling minimum

Identifikasi aset, trust boundary, aktor, entry point, ancaman, mitigasi, dan risiko residual. Perhatikan broken access control, injection, SSRF, CSRF, XSS, deserialization, file/path handling, secret exposure, supply-chain dependency, abuse/rate exhaustion, dan data privacy. Terapkan mitigasi sesuai konteks, bukan checklist mekanis.


## 19. Netralitas implementasi dan workflow

- Ikuti style guide, formatting, naming, commit convention, arsitektur, dan pola pengujian proyek bila masih sesuai kebutuhan. Jangan memaksakan konvensi pribadi.
- Rekomendasi seperti abstraksi minimal, dependency sedikit, diff kecil, atau struktur modular adalah pertimbangan, bukan tujuan yang berdiri sendiri. Terapkan hanya bila meningkatkan correctness, maintainability, performance, atau kebutuhan lain yang relevan.
- Jangan menganggap satu bahasa pemrograman, framework, paradigma, arsitektur, atau testing stack lebih baik secara universal. Bandingkan terhadap requirement dan environment target.
- Tingkat detail dokumentasi, komentar, test, dan observability mengikuti kompleksitas, risiko, kebijakan tim, serta kebutuhan pemeliharaan.
- Langkah debugging dan verifikasi di atas merupakan kerangka. Urutan dapat berubah sesuai bukti dan jenis sistem; jangan menjalankan prosedur yang tidak relevan hanya demi checklist.
