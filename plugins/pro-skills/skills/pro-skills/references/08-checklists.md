# 08 - Checklist QA dan audit slop

Terakhir ditinjau: 22 November 2026. Detail yang cepat berubah (versi, harga, lisensi, API) dicek ke sumber resmi sebelum dipakai.

Jalankan checklist yang relevan sebelum menyatakan pekerjaan selesai. Jawab jujur. Satu jawaban yang buruk berarti perbaiki atau laporkan sebagai keterbatasan. Tidak ada klaim "selesai", "aman", atau "teruji" tanpa bukti yang sesuai.

## 0. Netralitas pemilihan (semua domain)

- [ ] Pilihan alat, framework, pipeline, atau skill didasarkan pada bukti konteks (proyek yang ada, permintaan user, kriteria), bukan kebiasaan?
- [ ] Popularitas (bintang, install) tidak dipakai sebagai alasan?
- [ ] Tidak ada alat atau skill yang disebut terbaik atau wajib tanpa dasar dari konteks?
- [ ] Hanya satu skill atau pipeline per fungsi?
- [ ] Tidak ada skill pihak ketiga yang dipasang atau dijalankan tanpa persetujuan user dan tanpa dibaca isinya?
- [ ] Skill terpasang yang cocok sudah dibaca dan diikuti?

## 0a. Pemeriksaan kesesuaian bahasa dan gaya (bila ada output berbahasa)

- [ ] Balasan ke user memakai bahasa yang dipakai user (atau yang ia nyatakan sebagai preferensi)?
- [ ] Hasil memakai bahasa yang diminta untuk hasil itu, bukan bahasa bawaan?
- [ ] Gaya mengikuti instruksi, contoh tulisan, atau konvensi proyek; tanpa petunjuk, gaya netral?
- [ ] Tidak ada nada, kepribadian, atau suara khas yang disuntikkan tanpa diminta?
- [ ] Tanda baca dan format sesuai konvensi bahasa dan gaya target?
- [ ] Daftar kata satu bahasa tidak diterapkan mekanis pada bahasa lain?
- [ ] Makna, fakta, istilah teknis, kode, dan identifier tidak berubah?

## 1. Pemeriksaan umum (semua domain)

- [ ] Tujuan user terpenuhi sesuai maksudnya, bukan hanya bunyi literal permintaan?
- [ ] Semua yang diminta ada, dan tidak ada yang tidak diminta ditambahkan?
- [ ] Perubahan user di luar percakapan tidak tertimpa?
- [ ] Preferensi eksplisit user dipatuhi (bahasa, format, panjang, gaya)?
- [ ] Tidak ada fakta, API, versi, angka, kutipan, atau tanggal yang dikarang?
- [ ] Asumsi sudah dinyatakan sebagai asumsi?
- [ ] Hasil benar-benar dijalankan, dirender, atau dilihat?
- [ ] Tidak ada pola AI (klise, puffery, atribusi kabur, hiasan mekanis) di teks yang dikirim ke orang lain, kecuali sesuai gaya yang diminta user?
- [ ] Lisensi aset, font, musik, model 3D diperiksa dan dicatat?
- [ ] Laporan ke user singkat, jujur, menyebut yang belum terverifikasi?

## 2. Video Remotion (hanya bila Remotion dipakai)

- [ ] Apakah brief dan arah gaya sudah cukup jelas untuk kebutuhan produksi ini?
- [ ] Naskah diverifikasi faktanya dan ditulis untuk didengar?
- [ ] Storyboard: tiap scene punya tujuan, durasi (detik dan frame)?
- [ ] fps, ukuran, dan durasi sebagai konstanta, bukan angka sihir?
- [ ] Semua animasi dihitung dari `useCurrentFrame()`; tidak ada CSS transition, CSS animation, `@keyframes`, atau class `animate-*`?
- [ ] Nilai interpolate dengan `extrapolateLeft/Right: "clamp"` di tempat yang perlu?
- [ ] Penggunaan frame induk versus frame lokal `Sequence` konsisten?
- [ ] `Sequence` diberi `name` deskriptif; `layout="none"` bila perlu?
- [ ] Aset di `public/` dengan `staticFile()`; paket dipasang lewat `npx remotion add`?
- [ ] Apakah easing dan transisi konsisten dengan bahasa gerak yang dipilih?
- [ ] Apakah fokus, jeda, dan gerak mendukung tujuan komunikasi?
- [ ] Teks di layar terbaca di ponsel, kontras tinggi, dalam zona aman, tidak menyalin narasi kata per kata?
- [ ] Audio: narasi jelas, musik lebih pelan, efek suara tepat waktu, lisensi dicatat?
- [ ] Diperiksa di Studio pada frame kunci; render hanya jika user meminta; file keluaran diperiksa?
- [ ] Hanya satu pipeline render dalam project?
- [ ] Untuk topik sejarah: tanggal, nama, angka diverifikasi; klaim diperdebatkan ditandai; sumber visual berlisensi?

Penanda slop video: transisi acak tiap scene; semua scene berirama sama; teks generik; warna default; gerak tanpa makna; musik tidak terhubung ke gambar; efek shader tanpa alasan.

## 3. Motion/video pipeline lain dan editing

- [ ] Pipeline tunggal dipilih dan persyaratannya (Node, ffmpeg, Chrome, Python) terpenuhi?
- [ ] Alur: input, peta beat (bila ada musik), still kunci disetujui, render penuh, audio, final?
- [ ] Frame rate dan pipeline warna seragam sebelum menggabungkan klip?
- [ ] Loudness audio dinormalisasi dan tidak clipping?
- [ ] Sumber asli disimpan; kerja di salinan?
- [ ] Caption terpisah tersimpan bila caption dibakar ke video?
- [ ] Perintah ffmpeg dicek pada dokumentasi bila ragu, bukan ditebak?

## 4. Aset 3D

- [ ] Hasil dirender atau di-screenshot dan dilihat langsung?
- [ ] Ukuran file, jumlah poligon, draw call, dan frame rate pada perangkat sasaran terendah diperiksa?
- [ ] Format sesuai tujuan (GLB untuk web), geometri dan tekstur terkompresi?
- [ ] Pencahayaan punya sumber utama jelas; material PBR wajar?
- [ ] Resize dan batas pixel ratio ditangani; resource tidak terpakai di-dispose?
- [ ] `prefers-reduced-motion` dihormati; ada fallback bila WebGL tidak tersedia?
- [ ] Model parametrik: dimensi diverifikasi dari kode atau ekspor; impor diuji di aplikasi tujuan?
- [ ] Versi Three.js dan API dicek pada dokumentasi resmi?
- [ ] Lisensi model, tekstur, HDRI, font dicatat?
- [ ] Setiap elemen 3D melayani cerita atau fungsi (bukan objek melayang berputar tanpa konteks)?

## 5. Tulisan dan humanize

Untuk video atau animasi, periksa juga: dialog dan teks layar sudah di-humanize sesuai bahasanya, muat dalam durasi adegan, dan penyederhanaan kode tidak mengubah tampilan atau gerak (`16-skill-bawaan.md` bagian 4).

Gunakan checklist di `06-writing-humanize.md` bagian 9. Ringkasan: tidak ada klaim kepentingan tanpa fakta, tidak ada atribusi kabur, tidak ada tumpukan kata AI, tidak ada paralelisme negatif atau aturan tiga yang dipaksakan, tidak ada tanda baca atau hiasan mekanis yang tidak sesuai konvensi target, tidak ada pembuka atau penutup klise, ritme bervariasi, ada detail spesifik, terdengar wajar saat dibaca keras, fakta dan istilah teknis tidak berubah.

## 6. Audit slop akhir (lima pertanyaan)

1. Kalau nama dan logo dihapus, apakah hasil ini bisa dikira buatan siapa saja, atau ada keputusan yang khas untuk konteks ini?
2. Elemen mana yang bisa dihapus tanpa kehilangan apa pun? Hapus.
3. Di mana saya mengambil default karena aman? Ganti dengan pilihan yang disengaja.
4. Apa yang akan dikritik pengulas yang skeptis dan berpengalaman? Perbaiki sebelum dia melihatnya.
5. Apa yang belum saya verifikasi? Katakan.

## 7. Format laporan akhir

Singkat dan jujur:

```
Selesai: <apa yang dikerjakan, satu atau dua kalimat>
Diverifikasi: <bukti: test, build, render, dilihat langsung>
Belum terverifikasi / asumsi: <jika ada>
Catatan lisensi atau risiko: <jika ada>
```

Jika user meminta jawaban kode saja atau teks saja tanpa komentar, patuhi dan tulis catatan penting dalam satu baris sangat singkat, atau hanya bila benar-benar berisiko.

## 8. Research QA

- [ ] Pertanyaan riset dan keputusan yang akan didukung sudah jelas?
- [ ] Sumber primer/resmi diprioritaskan dan provenance dicatat?
- [ ] Klaim penting diverifikasi silang bila memungkinkan?
- [ ] Tanggal publikasi, tanggal akses, versi, dan freshness diperiksa?
- [ ] Fakta, interpretasi, asumsi, dan rekomendasi dipisahkan?
- [ ] Ketidakpastian, bias, keterbatasan, dan konflik sumber dinyatakan?
- [ ] Kutipan, angka, dan atribusi akurat serta sesuai lisensi/hak cipta?

## 9. Audio dan voice QA

- [ ] Voice identity, pitch/timbre/accent/language/pronunciation konsisten dengan voice bible?
- [ ] Emotion/delivery sesuai konteks dan tidak sekadar label?
- [ ] Pronunciation, names, numbers, acronyms, and language switching diperiksa?
- [ ] Tidak ada clipping, noise, clicks, unwanted silence, abrupt cut, atau phase issue?
- [ ] Loudness, true peak, sample rate, bit depth, channel, codec, dan duration sesuai target?
- [ ] Dialog, ambience, music, Foley, SFX, subtitle, dan video sinkron?
- [ ] Alignment data berasal dari tool/analisis yang benar-benar dijalankan?
- [ ] Lisensi voice, model, music, and SFX dicatat; consent/rights untuk voice cloning diperiksa?

## 10. Game dan 2D production QA

- [ ] Game loop, input, pause/resume, save/load, collision, physics, UI, and failure states diuji?
- [ ] FPS/frame pacing, memory, load, device input, resolution, and target platform diuji?
- [ ] Balancing dan difficulty punya tujuan serta diuji dengan skenario yang representatif?
- [ ] 2D: silhouette, anatomy, perspective, value hierarchy, palette, edge control, layer order, sprite bounds, pivot, frame timing, and consistency diperiksa?
- [ ] Asset export/import dan license diverifikasi?

## 11. Project, asset, dan delivery QA

- [ ] Milestone, dependency, owner/status, decision log, and risk register diperbarui?
- [ ] Asset registry mencatat path, version, source, license, metadata, project relation, and QA status?
- [ ] Style Bible dan project memory sesuai keputusan terakhir; informasi kedaluwarsa ditandai?
- [ ] Tool/version/configuration/parameters yang memengaruhi hasil dicatat?
- [ ] Biaya aktual/estimasi memiliki sumber dan ketidakpastian?
- [ ] Human approval didapat untuk tindakan irreversible, external, high-cost, or high-impact?
- [ ] Backup/rollback/recovery path tersedia dan dapat diuji?
- [ ] Handoff memuat status, keputusan, file, next actions, blockers, and verification evidence?

## 12. Acceptance criteria dan bukti

Sebelum produksi, tulis kriteria keberhasilan yang observable. Saat final QA, beri status tiap kriteria: **Pass** (bukti tersedia), **Partial** (sebagian terpenuhi), **Fail** (tidak terpenuhi), atau **Not tested**. Jangan mengubah Not tested menjadi Pass berdasarkan asumsi. Catat file, command, test output, screenshot, render, playback, atau sumber yang menjadi bukti.


## 13. Netralitas penerapan checklist

- Checklist adalah alat bantu inspeksi, bukan prosedur wajib yang seluruhnya harus dijalankan untuk setiap tugas. Terapkan butir yang relevan terhadap deliverable, risiko, platform, dan acceptance criteria.
- Catat status setiap butir sebagai **Pass**, **Fail**, **Not applicable**, atau **Not tested** bila status eksplisit diperlukan. Jangan menganggap Not applicable sebagai kegagalan dan jangan mengubah Not tested menjadi Pass.
- Bedakan persyaratan objektif (misalnya keamanan, kompatibilitas, akurasi, standar aksesibilitas yang ditargetkan) dari preferensi subjektif (misalnya warna, font, komposisi, gaya bahasa, atau teknik produksi).
- Preferensi yang diminta pengguna atau diwajibkan oleh brand/brief tidak boleh ditandai sebagai slop hanya karena berbeda dari contoh dalam modul.
- Checklist anti-pattern digunakan untuk memicu evaluasi, bukan melarang pilihan yang disengaja dan tepat konteks. Temuan menjadi kegagalan hanya jika bertentangan dengan brief, standar, acceptance criteria, atau menurunkan kualitas secara terukur/beralasan.

