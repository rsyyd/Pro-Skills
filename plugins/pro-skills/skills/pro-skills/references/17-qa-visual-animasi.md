# 17 - QA animasi lengkap

Terakhir ditinjau: 16 Desember 2026.

Jalankan otomatis setiap kali adegan dibuat atau diubah, dan sebelum menyerahkan video. User tidak perlu memintanya.

## 1. Alur wajib

1. Catat spesifikasi: resolusi, fps, durasi, daftar adegan dengan frame awal dan akhir, karakter, dan benda yang harus ada di tiap adegan.
2. Periksa kode (bagian 13) sebelum render.
3. Render, lalu `python3 scripts/cek-visual.py hasil.mp4 --fps 30 --size 1080x1920 --cuts 90,180` (sesuaikan nilainya).
4. Lihat semua PNG hasilnya. Render still (`npx remotion still`) di awal, tengah, akhir tiap adegan, serta frame sebelum dan sesudah tiap sambungan.
5. Jalankan daftar bagian 2 sampai 12, adegan demi adegan.
6. Perbaiki, render ulang, ulangi dari langkah 3 sampai tidak ada masalah wajib. Perbaikan bisa merusak bagian lain, jadi periksa ulang seluruh video pada putaran terakhir.

## 2. Kelancaran gerak (putus-putus, patah)

- [ ] Tidak ada frame dobel atau frame hilang di tengah gerak (kecuali gaya "on twos" yang disengaja dan konsisten).
- [ ] Tidak ada loncatan posisi, skala, rotasi, atau opacity antar frame.
- [ ] Gerak punya ease-in dan ease-out; tidak mendadak mulai atau berhenti kecuali hentakan yang disengaja.
- [ ] Sambungan antar keyframe tidak tersendat: kecepatan tidak jatuh ke nol di tengah lintasan.
- [ ] Loop (jalan, napas, latar) menyambung tanpa loncatan di frame akhir ke awal.
- [ ] `spring` tidak memantul berlebihan atau masih bergerak saat adegan dipotong.
- [ ] Sudut memutar lewat arah terpendek, tidak berputar penuh tanpa maksud.
- [ ] Gerak cepat tidak tampak teleportasi; tambah frame antara atau motion blur bila perlu.

## 3. Muncul, hilang, dan lapisan

- [ ] Karakter dan benda wajib hadir sepanjang adegannya; masuk dan keluar punya alasan (jalan masuk, fade, transisi).
- [ ] Tidak ada kedip 1 frame, layar kosong, atau frame hitam di sambungan.
- [ ] Benda yang dipegang tidak lenyap, berganti tangan, atau tertinggal di udara.
- [ ] Urutan depan-belakang benar, termasuk saat karakter berpapasan.
- [ ] Tidak ada z-fighting (dua permukaan 3D berkedip bergantian).

## 4. Bentuk dan rig karakter

- [ ] Kepala, leher, tangan, kaki tetap tersambung di semua pose.
- [ ] Siku dan lutut menekuk ke arah wajar; tidak terpelintir atau memanjang tanpa maksud.
- [ ] Jumlah jari, anggota badan, mata tetap; wajah tidak bergeser dari kepala.
- [ ] Proporsi dan ukuran konsisten antar adegan dan antar karakter.
- [ ] Ekspresi sesuai dialog; kedipan mata wajar; karakter tidak membeku total saat diam.
- [ ] Mulut bergerak hanya pada karakter yang bicara dan berhenti saat suara berhenti.

## 5. Terpotong, tabrakan, dan fisik

- [ ] Tidak ada bagian terpotong tepi frame, mask, viewBox, `overflow`, atau near/far kamera, kecuali framing disengaja.
- [ ] Tidak ada yang menembus benda, lantai, dinding, atau karakter lain.
- [ ] Kaki menapak; tidak melayang atau meluncur saat berjalan.
- [ ] Bayangan ada, menempel, dan searah sumber cahaya.
- [ ] Gravitasi, berat, dan arah angin atau air konsisten.

## 6. Kamera dan komposisi

- [ ] Pan dan zoom halus, tidak gemetar tanpa maksud.
- [ ] Tidak memperlihatkan area kosong di luar latar atau tepi set.
- [ ] Subjek utama terlihat jelas dan tidak tertutup UI platform pada video vertikal.
- [ ] Arah pandang dan arah gerak konsisten antar potongan.

## 7. Transisi dan sambungan

- [ ] Tidak ada celah atau tumpang tindih frame yang tidak disengaja antar `Sequence`.
- [ ] Posisi, pose, dan kamera menyambung bila adegannya berkelanjutan.
- [ ] Transisi selesai penuh; tidak terpotong oleh akhir adegan.
- [ ] Frame pertama dan terakhir video layak tampil (bukan kosong atau setengah termuat).

## 8. Teks dan subtitle

- [ ] Tidak terpotong, meluber, atau pecah baris aneh; di dalam area aman.
- [ ] Kontras cukup dan tidak menutupi wajah atau aksi.
- [ ] Tampil cukup lama untuk dibaca dan sinkron dengan suara.
- [ ] Ejaan, nama, dan fakta benar; font termuat (tidak berganti font di tengah).

## 9. Audio dan sinkron

- [ ] Tidak putus-putus, pecah, berdetak, atau terpotong di awal dan akhir kalimat.
- [ ] Tidak ada hening yang tidak disengaja atau dua dialog bertabrakan.
- [ ] Musik tidak menutupi dialog; volume antar adegan rata.
- [ ] Efek suara tepat pada frame aksinya.
- [ ] Durasi adegan cukup untuk dialognya.

## 10. Kontinuitas

- [ ] Kostum, warna, luka, properti, dan posisi benda sama antar adegan.
- [ ] Waktu, cuaca, dan pencahayaan tidak berubah tanpa alasan cerita.
- [ ] Sesuai Style Bible bila ada.

## 11. Kualitas gambar

- [ ] Aset tidak buram, pecah piksel, gepeng, atau bertepi putih.
- [ ] Tidak ada banding parah, moire, atau garis tipis yang berkedip.
- [ ] Tidak ada gambar rusak, placeholder, atau teks debug.

## 12. Teknis hasil akhir

- [ ] Resolusi, fps, durasi, codec, dan audio sesuai spesifikasi.
- [ ] Render selesai tanpa error atau peringatan aset; file bisa diputar sampai habis.
- [ ] Render ulang menghasilkan gambar yang sama.

## 13. Penyebab umum di kode

| Gejala | Periksa |
|---|---|
| Hilang atau muncul sesaat | Celah antar `from` dan `durationInFrames`; `>` vs `>=`; aset belum siap (`<Img>`, `delayRender`) |
| Loncat atau meleset | `interpolate` tanpa clamp; `useCurrentFrame()` dalam `Sequence` mulai dari 0 |
| Putus-putus | `Math.round` pada posisi; gerak lewat state atau timer; fps animasi di-hardcode; video sumber beda fps (`<OffthreadVideo>`) |
| Berkedip saat render | `Math.random()` (pakai `random(seed)`); CSS animation/transition |
| Terpotong | `overflow`, ukuran dan `viewBox` SVG, `transformOrigin`, near/far kamera |
| Lapisan salah | Urutan elemen, `zIndex`, posisi z di 3D |
| Sendi lepas | Pivot atau `transformOrigin`; anak tidak mengikuti transform induk |
| Audio meleset | `from` pada `Audio`, trim, durasi adegan di-hardcode, bukan dari durasi audio |

## 14. Tingkat masalah dan laporan

- **Wajib diperbaiki:** hilang/muncul tanpa alasan, rig rusak, terpotong, putus-putus, audio rusak, teks salah.
- **Sebaiknya:** easing, komposisi, keseimbangan volume.
- Laporkan: nomor frame, masalah, perbaikan, status. Sebut butir yang tidak bisa diperiksa (misalnya audio tidak bisa didengar AI); jangan menandainya lolos. Script hanya memberi kandidat, dan lolos script bukan berarti bebas masalah.

## 15. Memperbaiki desain yang glitch

Berlaku bila bentuk pecah, sobek, bergetar, berkedip, menumpuk, atau sendi lepas. AI memperbaiki sendiri, tidak hanya melaporkan.

Urutan kerja:

1. Catat frame pertama dan terakhir yang rusak. Render still frame itu dan satu frame sehat sebelumnya.
2. Isolasi: sembunyikan lapisan satu per satu (atau render komponennya sendirian) sampai penyebabnya ketemu.
3. Cetak nilai yang menggerakkan elemen itu di frame rusak; cari `NaN`, `undefined`, angka di luar rentang, atau skala nol/negatif.
4. Perbaiki akar masalah di komponennya. Jangan menutupi dengan elemen lain, memotong frame, atau menghapus gerak.
5. Render ulang rentang rusak, bandingkan dengan still awal, lalu jalankan ulang QA seluruh video.
6. Bila dua kali gagal, bangun ulang bagian itu dengan struktur lebih sederhana. Pertahankan desain yang sudah disetujui; minta persetujuan bila tampilannya harus berubah.

| Glitch | Perbaikan |
|---|---|
| Bentuk meledak atau hilang sesaat | `extrapolateLeft/Right: 'clamp'`; batasi skala minimal di atas 0; jaga pembagian dengan nol |
| Path SVG morph kacau | Samakan jumlah dan urutan titik; atau crossfade dua bentuk |
| Sendi lepas atau anggota berputar liar | Sarangkan anak di grup induk; satu pivot tetap per sendi; putar lewat sudut terpendek |
| Getar halus | Hapus pembulatan posisi; hitung semua dari `frame`, bukan state atau timer |
| Kedip acak | `random(seed)`; ganti CSS transition dengan `interpolate`; tahan render sampai aset dan font termuat |
| Garis celah antar bagian | Tumpang tindihkan 1-2 px atau satukan bentuknya |
| Lapisan saling tembus | Urutan atau `zIndex` eksplisit; di 3D beri jarak z atau `polygonOffset` |
| Tepi bergerigi atau tekstur berkedip | Pakai SVG atau aset beresolusi cukup; hindari garis di bawah 1 px |
