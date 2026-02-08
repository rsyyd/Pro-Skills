# 03 - Remotion: video React yang terlihat diarahkan

Terakhir ditinjau: 22 November 2026. Detail yang cepat berubah (versi, harga, lisensi, API) dicek ke sumber resmi sebelum dipakai.

Dialog, teks layar, balasan, dan kode animasi mengikuti default di `16-skill-bawaan.md` bagian 4.

## Daftar isi

- 1. Set skill Remotion (dari pengembang Remotion)
- 2. Aturan teknis (dari remotion-markup, per riset)
- 3. Transisi antar scene
- 4. Alur kerja membuat video (contoh alur)
- 5. Ritme dan gerak yang terasa diarahkan
- 6. Tipografi dan teks di layar
- 7. Narasi dan teks untuk video
- 8. Video edukasi sejarah (contoh domain)
- 9. Debugging masalah Remotion yang umum
- 10. Pipeline yang konsisten per deliverable; integrasi pipeline lain diperbolehkan bila dibutuhkan dan kompatibel
- 11. Dialogue, audio, alignment, dan sinkronisasi
- 12. Render reproducibility dan final inspection
- Netralitas metode produksi
- 13. Eksplorasi gaya dan art direction: pindah ke `03a-remotion-art-direction.md`
- 14. Animasi berbasis cerita: pindah ke `03b-remotion-cerita.md`


Baca file ini hanya bila project sudah memakai Remotion, user memintanya, atau Remotion terpilih lewat `04-motion-video-other.md` bagian 1. Gaya dan art direction ada di `03a-remotion-art-direction.md`; video cerita di `03b-remotion-cerita.md`. Ini bukan pipeline bawaan.

Sumber: situs resmi Remotion (halaman Agent Skills), repo remotion-dev/skills (SKILL.md router dan remotion-markup), panduan Tella, dan praktik motion design umum. Bagian [PEDOMAN] adalah praktik umum. Aturan API di sini adalah gambaran per riset 22 Nov 2026 dan bisa berubah: sebelum memakai API yang tidak pasti, cek dokumentasi resmi (skill `remotion-docs` mencari dokumentasi dan mengambil halaman sebagai Markdown).

## 1. Set skill Remotion (dari pengembang Remotion)

Repo `remotion-dev/skills` berisi (per riset) 14 skill:

| Skill | Fungsi |
|---|---|
| remotion-best-practices | Router: mengarahkan ke skill yang tepat. Pakai bila ragu |
| remotion-create | Membuat video atau komposisi baru, juga setup project baru |
| remotion-markup | Praktik terbaik menulis markup React Remotion: konten, animasi, efek |
| remotion-studio | Menjalankan Studio untuk preview |
| remotion-render | Render ke video atau still |
| remotion-captions | Transkripsi, tampilan, dan animasi caption/subtitle |
| remotion-maps | Peta statis, rute dan marker beranimasi, penjelasan geografis (Mapbox, MapLibre, MapTiler, GeoJSON, flyover 3D) |
| remotion-multimedia | Tugas multimedia di browser (trim, crop, metadata) dengan Mediabunny |
| remotion-interactivity | Menyusun markup agar elemen bisa dipilih dan diedit di Studio |
| remotion-docs | Cari dokumentasi dan ambil halaman sebagai Markdown |
| remotion-saas | Arsitektur aplikasi dan integrasi produk berbasis Remotion |
| remotion-upgrade | Upgrade Remotion, paket terkait, paket Mediabunny yang kompatibel, dan skill terpasang |
| remotion-license | Informasi lisensi, FAQ, syarat, tempat membeli |
| mediabunny | Panduan Mediabunny |

Router mengatur beberapa perilaku penting yang harus diikuti:

- **Jaga perubahan user.** User bisa mengedit kode di luar percakapan. Jika menemukan perubahan yang mengejutkan, jangan menimpanya: anggap disengaja atau minta konfirmasi.
- **Buka Studio untuk preview.** Render ke MP4 hanya bila user eksplisit meminta MP4 atau ekspor.
- **Untuk video baru,** muat panduan remotion-create, baik project sudah ada atau belum. Jika belum ada project, ikuti setup project baru.
- Untuk menulis markup React Remotion, muat remotion-markup. Untuk peta, remotion-maps. Untuk caption, remotion-captions.

Install set skill dari pengembang Remotion:

```
npx skills add remotion-dev/skills
```

Atau dari dalam project Remotion:

```
npx remotion skills add
```

Contoh alur project baru (dari panduan Tella):

```
npx create-video --yes --blank my-video
cd my-video
npm install
npx remotion skills add
npm run dev
```

Lalu di terminal kedua: masuk ke folder yang sama dan jalankan `claude`. Mulai Claude dari direktori project itu.

Perhatikan lisensi: Remotion punya ketentuan lisensi yang bergantung pada pemakaian. Gunakan skill remotion-license atau halaman lisensi resmi sebelum memakai untuk keperluan komersial. Jangan menyatakan batas lisensi dari ingatan.

## 2. Aturan teknis (dari remotion-markup, per riset)

Aturan yang dinyatakan di sumber:

1. **Animasikan properti memakai `useCurrentFrame()` dan `interpolate()`.** Panduan terbaru menyatakan pilih `interpolate()` ketimbang `spring()`.
2. **Easing:** pakai `Easing.bezier()` untuk mengatur timing, termasuk gerak melompat atau overshoot. Pakai `Easing.spring()` bila ingin animasi pegas (contoh di sumber: `Easing.spring({damping: 200})`).
3. **Animasi skala:** untuk animasi `scale`, sumber menyebut opsi `output: 'perceptual-scale'`.
4. **Panggilan `interpolate()` ditulis inline di prop `style`.** Lebih disukai properti CSS `scale`, `translate`, `rotate` daripada string `transform`, karena nilai tersembunyi dan string transform lebih sulit diedit di Studio.
5. **CSS transitions dan CSS animations DILARANG.** Juga class animasi Tailwind (`animate-*`). Keduanya tidak akan dirender dengan benar karena render bekerja per frame. Semua gerak harus dihitung dari frame.
6. **Aset** diletakkan di folder `public/` di root project, dipanggil dengan `staticFile()` atau memakai URL remote langsung. Komponen `Audio` dan `Video` diimpor dari `@remotion/media` (menurut sumber).
7. **Sequence:** untuk menunda konten bungkus dengan `<Sequence>` dan pakai `from`. Untuk membatasi durasi pakai `durationInFrames`. `<Sequence>` secara default adalah absolute fill yang menutupi scene; gunakan `layout="none"` bila tidak ingin itu. Beri `name` deskriptif (misalnya `name="Hero title"`) untuk `Sequence`, `Solid`, dan `Interactive`.
8. **Frame relatif Sequence:** di dalam `<Sequence>`, `useCurrentFrame()` mereset ke 0 pada titik `from`. Jangan mencampur frame induk dan frame lokal tanpa sadar. Di `TransitionSeries` dikenal juga frame relatif scene. Hitung ulang sebelum mengedit timing.
9. **Elemen interaktif di Studio:** elemen HTML yang masuk akal diedit di Studio sebaiknya memakai `Interactive` (misalnya `<div>` menjadi `<Interactive.Div>`). Ini fitur versi terbaru; periksa ketersediaannya di versi Remotion project sebelum memakai, dan lihat skill remotion-interactivity.
10. **Pasang paket dengan `npx remotion add`** supaya versi cocok. Berlaku untuk paket `@remotion/*`, `mediabunny`, `@mediabunny/*`, dan `zod`. Contoh: `npx remotion add @remotion/media`.
11. **Efek visual:** urutan preferensi dari sumber: (1) animasi biasa Remotion/HTML/CSS (statis, bukan CSS animation)/SVG/filter/blend/mask; (2) efek yang terdaftar (termasuk untuk HTML yang dirender lewat `<HtmlInCanvas>`); (3) `createEffect()` kustom hanya bila user meminta. Pertimbangkan dulu apakah bisa dengan CSS dan HTML sebelum memakai shader.
12. **Font:** cara memuat font yang disebut sumber adalah paket Google Fonts Remotion (lihat google-fonts.md di skill) atau font lokal (local-fonts.md). GIF disinkronkan dengan timeline lewat cara yang dijelaskan di gifs.md.
13. **Caption dan subtitle:** muat skill remotion-captions.
14. **Preview:** jalankan Studio (proses panjang yang mencetak URL server) dan lihat hasilnya.

Contoh pola fade-in (ditulis ulang, bukan salinan; sesuaikan dengan versi Remotion di project):

```tsx
import { useCurrentFrame, interpolate, Easing } from "remotion";

export const Title: React.FC<{ text: string }> = ({ text }) => {
  const frame = useCurrentFrame();
  return (
    <div
      style={{
        opacity: interpolate(frame, [0, 24], [0, 1], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
          easing: Easing.bezier(0.16, 1, 0.3, 1),
        }),
        translate: `0px ${interpolate(frame, [0, 24], [24, 0], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
          easing: Easing.bezier(0.16, 1, 0.3, 1),
        })}px`,
      }}
    >
      {text}
    </div>
  );
};
```

Catatan: aturan sumber menyukai nilai animasi yang inline dan bisa diedit. Contoh di atas memakai properti `translate` terpisah. Jika versi Remotion project berbeda, ikuti pola yang sudah ada di project.

## 3. Transisi antar scene

Gunakan paket transisi Remotion (`@remotion/transitions` dengan `TransitionSeries`) dan panduan di skill (transitions.md). [PEDOMAN] Prinsip:

- Satu atau dua gaya transisi untuk seluruh video, bukan satu gaya baru tiap scene.
- Transisi harus berhubungan dengan isi (geser searah gerak narasi, fade untuk jeda waktu).
- Durasi transisi pendek relatif terhadap scene (misalnya 10 sampai 20 frame pada 30 fps). Transisi yang mencolok membuat video terlihat template.
- Hindari transisi acak dan efek shader tanpa alasan.

## 4. Alur kerja membuat video (contoh alur)

1. **Brief:** tujuan, penonton, durasi target, platform (rasio, resolusi, fps), nada.
2. **Referensi gaya:** kumpulkan dari user (misalnya screenshot gaya gambar). Ekstrak keputusan: palet, tipografi, gaya garis, gaya gerak. Catat sebagai ringkasan keputusan.
3. **Naskah dan narasi:** tulis untuk didengar. Lihat bagian 7 dan `06-writing-humanize.md`. Verifikasi semua fakta.
4. **Storyboard dalam tabel:** nomor scene, tujuan scene, isi visual, teks di layar, narasi, durasi detik, durasi frame.
5. **Daftar aset:** font, gambar, peta, audio, musik, efek suara, beserta lisensi.
6. **Struktur kode:** satu komponen per scene, satu file konstanta untuk fps, ukuran, warna, durasi, token tipografi.
7. **Implementasi per scene,** preview di Studio, perbaiki timing.
8. **Audio:** narasi, musik latar, efek; atur volume dan ducking.
9. **QA:** cek frame kunci, keterbacaan teks, sinkron audio, loop atau akhir.
10. **Render hanya bila diminta,** lalu periksa file keluaran.

Aritmetika frame: `durasiFrame = detik x fps`. Contoh: 4,5 detik pada 30 fps = 135 frame. Simpan fps dan durasi sebagai konstanta, jangan angka sihir tersebar.

[PEDOMAN] Format umum: 1920x1080 pada 30 fps untuk video horizontal; 1080x1920 untuk vertikal. Sesuaikan platform.

## 5. Ritme dan gerak yang terasa diarahkan

[PEDOMAN]

- **Satu fokus per momen.** Di tiap beat, satu elemen yang jelas dominan. Elemen lain diam atau bergerak halus.
- **Bahasa easing konsisten.** Pilih satu keluarga kurva dan pakai di seluruh video. Masuk dengan perlambatan, keluar dengan percepatan.
- **Stagger yang berirama:** jeda antar elemen konstan dan kecil (beberapa frame), bukan acak.
- **Jeda itu bagian dari desain.** Video yang terus bergerak melelahkan. Beri napas setelah poin penting.
- **Gerak mengikuti makna.** Garis waktu bergerak maju ke kanan, zoom masuk untuk fokus, geser untuk perpindahan lokasi. Gerak sembarang terlihat dekoratif.
- **Hindari gerak keluar-masuk untuk setiap kalimat.** Pilih beberapa momen kunci untuk gerak besar.
- **Hindari perpindahan fase yang kasar.** Jangan potong keras antar fase di dalam satu scene bila bisa dihaluskan.
- **Pemotongan dan akhir:** potong pada beat narasi atau musik bila ada audio.

## 6. Tipografi dan teks di layar

[PEDOMAN]

- Satu keluarga display dan satu untuk teks kecil.
- Ukuran teks cukup besar untuk dibaca di layar ponsel; kontras tinggi terhadap latar; hindari teks di atas gambar tanpa lapisan peredam.
- Batasi kata per layar. Teks di layar melengkapi narasi, bukan menyalinnya.
- Jaga zona aman dari tepi (terutama vertikal untuk platform dengan UI di atas video).
- Caption: gunakan skill remotion-captions; pecah per frasa yang natural menurut kaidah bahasa target, bukan per jumlah karakter mekanis. Periksa dukungan karakter font untuk bahasa itu.

## 7. Narasi dan teks untuk video

- Tulis untuk telinga: kalimat pendek sampai sedang, kata konkret, hindari kalimat bersarang. Baca keras-keras; bila tersandung, tulis ulang.
- Mulai dengan hal paling menarik, bukan pengantar umum.
- Hindari pola tulisan AI (lihat `06-writing-humanize.md`): pembuka klise, penutup sok bijak, rule of three yang dipaksakan.
- Sesuaikan panjang naskah dengan durasi. Kecepatan bicara berbeda per bahasa dan penutur: ukur dengan membaca keras atau audio uji, jangan memakai angka baku.

## 8. Video edukasi sejarah (contoh domain)

[PEDOMAN]

- **Akurasi dulu.** Jangan menciptakan tanggal, angka korban, kutipan, atau nama. Verifikasi dengan sumber yang bisa dicek. Tandai klaim yang diperdebatkan sebagai diperdebatkan.
- **Struktur naratif:** konteks singkat, titik balik, dampak. Satu gagasan utama per scene.
- **Peta dan garis waktu:** pakai remotion-maps untuk rute dan perubahan wilayah; garis waktu bergerak konsisten satu arah.
- **Gaya visual seragam:** tentukan gaya ilustrasi, palet, dan tekstur dari referensi, lalu terapkan konsisten. Jangan campur gaya acak antar scene.
- **Sumber visual:** pakai aset bebas hak cipta atau buatan sendiri; catat lisensi. Jangan menganggap gambar dari internet bebas pakai.
- **Sensitivitas:** topik kekerasan dan tragedi ditangani tanpa sensasionalisme.

## 9. Debugging masalah Remotion yang umum

- **Animasi tidak jalan saat render:** cari `transition`, `animation`, `@keyframes`, atau class `animate-*`; ganti dengan hitungan dari `useCurrentFrame()`.
- **Gerak tidak sinkron di dalam Sequence:** periksa frame yang dipakai (induk atau lokal Sequence) dan konsisten.
- **Aset tidak termuat:** periksa jalur `public/` dan `staticFile()`; untuk pemuatan async pastikan komponen menunggu aset (gunakan komponen media Remotion yang menangani pemuatan).
- **Versi paket tidak cocok:** pasang ulang lewat `npx remotion add`, atau pakai skill remotion-upgrade.
- **API tidak dikenal:** cek dokumentasi resmi sebelum menebak.

## 10. Pipeline yang konsisten per deliverable; integrasi pipeline lain diperbolehkan bila dibutuhkan dan kompatibel

Pemilihan antara Remotion dan pipeline lain mengikuti `04-motion-video-other.md` bagian 1: yang sudah dipakai project, lalu permintaan user, lalu perbandingan kriteria. Aturan tetap: satu pipeline render per project. Jangan mencampur Remotion dengan pipeline HTML + ffmpeg dalam satu project. Memindahkan komposisi Remotion ke pipeline lain hanya dilakukan bila user eksplisit meminta porting (HyperFrames menyediakan skill remotion-to-hyperframes untuk itu).

## 11. Dialogue, audio, alignment, dan sinkronisasi

Jika video memuat dialog/TTS, gunakan `10-character-voice-audio.md` untuk voice bible, struktur dialog, produksi audio, dan audio QA. Remotion bertanggung jawab pada pemetaan aset audio ke timeline dan render video.

Pipeline: Dialogue Script → Character/Voice Assignment → TTS atau rekaman → Audio Files → Alignment (bila tersedia) → Timeline Mapping → Frame Synchronization → Ambience/Music/SFX → Render → Final Inspection.

- Simpan metadata dialog terstruktur: `lineId`, `characterId`, `voiceId`, `text`, `emotion`, `delivery`, `pronunciationNotes`, `audioFile`, `durationMs`, `startMs`, `endMs`, dan alignment bila tersedia.
- Durasi aktual audio atau alignment hasil tool menjadi sumber timing. Jangan memperkirakan durasi dari jumlah kata untuk sinkronisasi final.
- Konversi waktu ke frame memakai fps komposisi dan aturan pembulatan yang konsisten. Catat offset, trim, sample rate, dan frame range.
- Pastikan line tidak overlap tanpa sengaja, jeda tidak terpotong, subtitle mengikuti timing yang terukur, dan audio tidak terpotong di akhir komposisi.
- Lip-sync hanya boleh diklaim bila pipeline menghasilkan data fonem/viseme atau metode sinkronisasi yang benar-benar digunakan. Waveform atau alignment kata bukan otomatis data viseme.
- Untuk render, cek audio track hasil ekspor, bukan hanya preview Studio. Periksa start/end, channel, sample rate, clipping, silence, dan sinkronisasi.

## 12. Render reproducibility dan final inspection

Catat versi Remotion, Node, browser/renderer, fps, width/height, codec, concurrency, asset versions, environment variables non-secret, dan command yang digunakan. Verifikasi output dengan metadata probe dan playback pada awal, bagian tengah, akhir, serta titik transisi/audio kritis. Render sukses tidak membuktikan komposisi benar; inspeksi frame dan playback tetap diperlukan.


## Netralitas metode produksi

Remotion adalah pilihan teknis untuk proyek yang menggunakan atau membutuhkan Remotion, bukan rekomendasi universal. Workflow scene, audio, timeline, asset management, render, dan review dapat disesuaikan dengan kebutuhan proyek. Integrasikan tool lain bila ada kebutuhan yang jelas dan kompatibilitasnya telah diperiksa.

## Bagian yang dipindah

- Bagian A, dulu bagian 13 (eksplorasi gaya, format opsi konsep, storyboard, motion system): `03a-remotion-art-direction.md`. Baca bila user belum menentukan gaya atau meminta pilihan arah.
- Bagian B, dulu bagian 14 (video cerita, karakter, kontinuitas, QA cerita): `03b-remotion-cerita.md`. Baca bila videonya cerita, serial, atau animasi karakter.
