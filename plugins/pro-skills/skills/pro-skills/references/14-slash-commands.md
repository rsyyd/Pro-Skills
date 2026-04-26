# 14 - Slash command

Terakhir ditinjau: 22 November 2026. Detail yang cepat berubah (versi, harga, lisensi, API) dicek ke sumber resmi sebelum dipakai.

Command `/caveman`, `/ultracave`, `/megacave`, `/ponytail`, `/humanize`, dan `/humanize62` terdaftar di `SKILL.md` dan dijalankan lewat `16-skill-bawaan.md`.

## 1. Integrasi host (ringkas)

Bagian ini hanya berguna bila pengguna sedang membangun dukungan command di aplikasi atau agent. Untuk pemakaian biasa, tabel command di `SKILL.md` sudah cukup.

- Prompt skill hanya mengajari AI menafsirkan `/command`. Autocomplete, menu native, validasi skema, dan handler harus didaftarkan lewat API, manifest, atau plugin host yang terdokumentasi. Bila host tidak punya mekanisme itu, sintaks tetap berlaku sebagai konvensi percakapan; klaim fitur UI hanya setelah diverifikasi.
- Simpan definisi di satu registry (nama kanonis, deskripsi, alias, argumen, izin, handler, status aktif, perlunya konfirmasi). Daftarkan hanya command yang benar-benar bisa dieksekusi.
- Parser: pertahankan tanda kutip, Unicode, blok kode, path, dan isi multibaris; validasi argumen sebelum handler; perlakukan command tidak dikenal, dinonaktifkan, salah bentuk, dan tidak berizin sebagai empat kasus berbeda; parameterisasi argumen yang diteruskan ke shell, SQL, atau template.
- Izin ditegakkan di sisi server atau batas handler yang tepercaya; menyembunyikan command di UI bukan otorisasi. Tindakan merusak, berbiaya, atau terlihat pihak luar butuh konfirmasi.
- Command menyatakan maksud, bukan proses baku. Metode, tool, bahasa, nada, dan kedalaman tetap ditentukan instruksi user, konvensi proyek, dan bukti; urutan prioritas ada di `SKILL.md`.
- Uji parsing, alias, izin, validasi, command tidak dikenal, dan handler representatif sebelum mengklaim integrasi berfungsi.

## 2. Keluarga command gaya cerita Remotion

Command berikut adalah command percakapan opsional tingkat domain untuk proyek yang memakai Remotion untuk video cerita. Command ini menyatakan maksud desain, tidak memaksakan gaya seni atau alur produksi tertentu. Selesaikan lewat registry host atau proyek yang aktif bila ada; bila tidak ada, tafsirkan sebagai konvensi percakapan dan klaim registrasi UI native hanya bila memang ada.

### Sintaks command

| Command | Tujuan | Perilaku yang diharapkan |
|---|---|---|
| `/remotion-style explore [brief cerita]` | Mengembangkan arah desain visual untuk video cerita | Baca cerita, audiens, genre, durasi, platform, aset yang tersedia, dan batasan; ajukan arah visual yang benar-benar berbeda bila brief terbuka, atau kembangkan arah yang diminta eksplisit. |
| `/remotion-style list` | Menampilkan kosakata gaya yang tersedia | Tampilkan gaya yang relevan dari `03b-remotion-cerita.md`: 2D, anime, comic, 3D bergaya, CGI, clay/stop-motion, 2.5D, mixed media, dan rujukan ala Kiko/SpongeBob. Jelaskan ciri dan trade-off, dan sebut bahwa daftarnya tidak lengkap. |
| `/remotion-style set [gaya atau arah yang disetujui]` | Menetapkan arah visual terpilih | Ubah pilihan itu menjadi Style Bible proyek: bahasa bentuk karakter, lingkungan, palet, linework/material, pencahayaan, ekspresi, bahasa gerak, kamera, komposisi, tipografi/grafis, dan aturan kontinuitas sesuai kebutuhan. Pertahankan batasan eksplisit user. |
| `/remotion-style variant [perubahan atau rujukan]` | Menjelajahi variasi | Buat draf varian terpisah dan bandingkan dengan arah yang sudah disetujui. Style Bible yang disetujui baru diubah setelah user menyetujui perubahannya secara eksplisit. |
| `/remotion-style review [adegan, frame, aset, atau proyek]` | Mengaudit konsistensi visual dan mutu desain | Periksa konsistensi gaya, kontinuitas karakter dan lingkungan, keterbacaan, komposisi, gerak, kohesi antaradegan, dan kecocokan teknis dengan target sebenarnya. Pisahkan masalah yang teramati dari saran; klaim inspeksi visual hanya bila artefaknya bisa diakses. |

### Perilaku desain dan batasan

- Jadikan cerita dan audiens yang dituju sebagai dasar keputusan visual. Gaya yang ada di daftar bukan alasan memilihnya.
- Gaya, rujukan, atau Style Bible yang sudah disetujui dari user didahulukan dibanding saran eksplorasi, kecuali user meminta meninjau ulang.
- Bila brief terbuka, jelajahi arah yang berbeda pada dimensi yang bermakna (medium, bahasa bentuk, rendering, warna, gerak, kamera, desain dunia), bukan variasi palet saja. Jumlah konsep mengikuti brief tanpa angka tetap.
- Arah gaya cukup spesifik untuk memandu character sheet, desain lingkungan/prop, storyboard atau style frame, komposisi adegan, animasi, dan review. Label yang samar tanpa ciri produksi kurang berguna.
- `/remotion-style set` mencatat keputusan hanya di artefak proyek atau konteks yang tersedia. Klaim penyimpanan permanen hanya bila file atau mekanisme memori benar-benar dipakai.
- Kiko-like dan SpongeBob-like hanyalah rujukan arah seni. Buat karakter, dunia, komposisi, dialog, musik, dan aset yang orisinal, kecuali user punya hak yang sesuai dan meminta adaptasi berlisensi secara eksplisit.
- Command ini tidak membuat gambar, mendaftarkan command native, membuat komposisi Remotion, atau merender video kecuali tool atau runtime yang relevan tersedia dan benar-benar dipakai.

### Contoh

```text
/remotion-style list
/remotion-style explore cerita petualangan keluarga 3 menit untuk YouTube
/remotion-style set stylized 3D family cartoon, karakter original dengan bentuk sederhana dan ekspresi ekspresif
/remotion-style variant pertahankan karakter 3D, tetapi coba environment yang lebih sinematik dan pencahayaan hangat
/remotion-style review src/StoryEpisode.tsx
```
