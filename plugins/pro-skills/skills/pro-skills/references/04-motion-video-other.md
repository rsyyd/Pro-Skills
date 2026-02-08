# 04 - Memilih pipeline video/motion, alternatif selain Remotion, editing, dan sinkron musik

Terakhir ditinjau: 22 November 2026. Detail yang cepat berubah (versi, harga, lisensi, API) dicek ke sumber resmi sebelum dipakai.

Dialog, teks layar, balasan, dan kode animasi mengikuti default di `16-skill-bawaan.md` bagian 4.

Sumber: README dan halaman repo HyperFrames (heygen-com), no-slop-motion (ferndesk), claude-motion-design (howseen-ai), motion-video-skill (bestagentkits), serta praktik umum. [PEDOMAN] menandai praktik umum. Alat dari bagian 2 dan seterusnya berbasis HTML, Playwright/Chrome, dan ffmpeg, bukan Remotion. Bagian 1 membantu memilih antara semua pilihan, termasuk Remotion, tanpa memihak.

## 1. Memilih pipeline (netral)

Urutan keputusan:

1. **Project sudah punya pipeline** (dependency, konfigurasi, komposisi yang ada): tetap di pipeline itu.
2. **User menyebut pipeline atau alat tertentu:** pakai itu.
3. **Belum ada pilihan:** banding kandidat pada kriteria di `00-context-routing.md` bagian 3: kecocokan dengan kebutuhan, persyaratan environment, lisensi, pemeliharaan, risiko keamanan, beban, dan biaya.

Kandidat yang tercatat di direktori ini (alfabetis, bukan peringkat):

| Kandidat | Medium dan kecocokan yang tercatat | Rincian |
|---|---|---|
| claude-motion-design | Video motion design murni kode (HTML + Playwright + ffmpeg), potong ke beat musik | bagian 4 |
| HyperFrames | HTML + GSAP dirender ke MP4, dibuat untuk agent | bagian 2 |
| motion-video-skill | Motion graphic 1080p 30 fps sinkron beat | bagian 4 |
| no-slop-motion | Film launch dan brand yang terlihat diarahkan; dibangun di atas HyperFrames, jadi HyperFrames harus terpasang | bagian 3 |
| Remotion | Video sebagai komponen React | `03-remotion.md` |

Skill remotion-to-hyperframes (memindahkan komposisi Remotion ke HTML) hanya dipakai bila user eksplisit meminta porting.

Aturan keras: **satu pipeline render per project.** Jangan campur Remotion dengan HTML + ffmpeg dalam satu project. Pipeline yang berbeda punya model waktu dan cara render berbeda.

Persyaratan umum kelompok HTML/ffmpeg: Node 22 atau lebih baru (HyperFrames), ffmpeg, Chrome atau headless shell; sebagian memakai Python (Playwright, imageio-ffmpeg, numpy, pillow). Cek persyaratan tiap repo sebelum install. Lisensi Remotion bergantung pada pemakaian; periksa sebelum memakainya untuk keperluan komersial.

## 2. HyperFrames (heygen-com/hyperframes)

Tagline repo: tulis HTML, render video, dibuat untuk agent. Menurut README:

- Install skill: `npx skills add heygen-com/hyperframes`. Mengajarkan agent (Claude Code, Cursor, Gemini CLI, Codex) cara menulis komposisi dan animasi GSAP yang benar.
- Di Claude Code, skill terdaftar sebagai slash command: `/hyperframes` (menulis komposisi), `/hyperframes-cli` (perintah CLI), `/gsap` (bantuan animasi).
- Skill yang disebut: hyperframes (komposisi HTML, caption, TTS, animasi reaktif audio, transisi), hyperframes-cli (init, lint, preview, render, transcribe, tts, doctor), hyperframes-registry (instal blok dan komponen via `hyperframes add`), website-to-hyperframes (tangkap URL dan jadikan video lewat pipeline 7 langkah), gsap (API, timeline, easing, ScrollTrigger, plugin, performa).
- Medium: HTML + CSS + timeline GSAP yang di-pause; dirender ke MP4 oleh CLI.
- Mulai manual:

```
npx hyperframes init my-video
cd my-video
npx hyperframes preview      # preview di browser
npx hyperframes render       # render ke MP4
```

- Prasyarat: Node.js 22 atau lebih baru dan FFmpeg. Verifikasi dengan `npx hyperframes doctor`.
- Linter: `npx hyperframes lint` memeriksa validitas struktur komposisi.
- Preview Studio berjalan lokal dengan scrubbing akurat per frame (README skill menyebut `http://localhost:3002`).
- Ada skill `claude-design-hyperframes` untuk dipakai di dalam Claude Design (hosted) yang menghasilkan draf valid dari skeleton; penyempurnaan dilakukan di Claude Code atau agent lain. Untuk Claude Code/Cursor/Codex pakai skill `hyperframes`, bukan yang itu.
- Opsi project: `--tailwind` untuk dukungan Tailwind browser-runtime; gunakan skill `/tailwind` agar agent mengikuti pola v4 berbasis CSS, bukan v3.

## 3. no-slop-motion (ferndesk/no-slop-motion)

Deskripsi repo: skill agent untuk membuat film launch dan brand yang terlihat diarahkan, bukan buatan AI. Dibangun di atas HyperFrames, jadi skill HyperFrames harus dipasang juga (`npx hyperframes skills`). Prasyarat: Node 22+, ffmpeg, Google Chrome atau headless shell HyperFrames (`npx hyperframes browser ensure`).

Install: `npx skills add ferndesk/no-slop-motion`, atau manual:

```
git clone https://github.com/ferndesk/no-slop-motion
cp -r no-slop-motion/skills/no-slop-motion ~/.claude/skills/
npx hyperframes skills
```

Isi SKILL.md dan README (dicek 22 Nov 2026): prosesnya berupa sepuluh gerbang (input, pain pelanggan, naskah, suara, dunia visual, objek pahlawan, animatic, build, suara dan musik, QA). Narasi direkam lebih dulu, gambar mengikuti waktu suara, musik terakhir. Tiap lapisan dikunci sebelum lapisan berikutnya dibangun. Repo juga membawa skrip (voiceover, penilaian take, linter pola terlarang, render, ekspor sosial), template, dan proyek starter HyperFrames.

Prasyarat tambahan dari README: Python 3.10+ dengan paket di `scripts/audio/requirements.txt` dan `scripts/render/requirements.txt`, kunci TTS (`CARTESIA_API_KEY`), dan alat musik seperti Suno atau lagu berlisensi. Layanan TTS dan musik bisa berbayar; periksa biaya dan lisensi sebelum dipakai. Karena repo memuat skrip yang dijalankan agent, baca skrip-skripnya sebelum install.

Prinsip "diarahkan" di bagian 5 di bawah adalah pedoman umum yang sejalan dengan tujuannya, bukan isi skill itu.

## 4. claude-motion-design dan motion-video-skill

**claude-motion-design (howseen-ai):** skill Claude Code untuk membuat video motion design murni kode: HTML + Playwright + ffmpeg, tanpa After Effects dan tanpa lisensi Remotion. Setiap frame dihitung dari waktu, dirender frame demi frame, digabung untuk motion blur, dan dipotong ke beat musik; efek suara mendarat pada puncak yang terukur. Alur yang disebut: input, peta beat, 4 still disetujui, render penuh, pindai "pop", audio, final. Ada mode remake (remake 1:1 terkunci frame dari video launch untuk merek lain). Install: salin folder `skill/motion-design` ke `~/.claude/skills/`, pasang dependensi Python (`pip install playwright imageio-ffmpeg numpy pillow` lalu `python -m playwright install chromium`), lalu minta video atau ketik `/motion-design`. Gabungkan audio dan video dengan ffmpeg, contoh dari README:

```
ffmpeg -i out/video.mp4 -i out/audio.wav -map 0:v -map 1:a -c:v libx264 -crf 16 -c:a aac -shortest out/final.mp4
```

**motion-video-skill (bestagentkits):** menghasilkan video motion graphic beat-synced 1920x1080 30 fps: potongan scene mendarat pada beat musik, reveal mendarat pada kata yang diucapkan, audio bersih broadcast. Berlisensi MIT, bekerja dengan Claude Code, Codex, Cursor, OpenCode, Gemini CLI, Pi. Install: `npx skills add bestagentkits/motion-video-skill`, atau plugin: `/plugin marketplace add bestagentkits/motion-video-skill` lalu `/plugin install motion-video@motion-video-skill`. Panggil sebagai `/motion-video:motion-video` atau cukup deskripsikan video yang diinginkan. Ikuti file `production-pipeline.md` yang berada di dalam paket skill pihak ketiga tersebut, bukan di dalam paket Pro Skills ini.

Catatan: kedua skill ini adalah alternatif satu sama lain dan alternatif Remotion. Pilih satu.

## 5. Prinsip kontrol produksi dan konsistensi [PEDOMAN]

Video yang terasa buatan AI biasanya: semua scene punya ritme sama, transisi acak, teks generik, warna default, gerak tanpa makna, musik tidak terhubung ke gambar. Lawannya:

1. **Konsep sebelum efek.** Satu kalimat tentang apa yang harus dirasakan penonton. Setiap scene melayani itu.
2. **Hierarki per beat.** Satu fokus utama tiap momen.
3. **Bahasa gerak tunggal.** Satu keluarga easing, satu jenis transisi utama, satu karakter gerak (tajam, mengalir, atau mekanis).
4. **Ritme bervariasi dengan alasan.** Cepat dan lambat dipakai untuk menandai perubahan makna, bukan acak.
5. **Tipografi sebagai desain.** Pilih font berkarakter, atur ukuran dan jarak dengan sengaja, bukan default.
6. **Sinkron dengan audio.** Potongan pada beat, reveal pada kata, efek suara pada aksi nyata.
7. **Restraint.** Hapus efek yang tidak melayani tujuan. Jumlah efek kecil yang dieksekusi presisi mengalahkan banyak efek yang setengah-setengah.
8. **Detail spesifik.** Elemen visual yang hanya masuk akal untuk cerita ini (bukan stok motion generik).
9. **Verifikasi per frame.** Cek still kunci sebelum render penuh.

## 6. Editing footage dan ffmpeg [PEDOMAN]

Gunakan ffmpeg untuk operasi deterministik. Jangan menebak opsi: cek `ffmpeg -h` atau dokumentasi bila ragu.

- Potong tanpa re-encode memotong di keyframe terdekat dan bisa tidak presisi; re-encode untuk potongan presisi.
- Selalu jaga satu pipeline warna dan satu frame rate; samakan sebelum menggabungkan klip.
- Normalisasi loudness audio sebelum final, dan periksa clipping.
- Simpan sumber asli; kerjakan di salinan.
- Kompresi akhir sesuai platform (rasio, bitrate, codec). Untuk pratinjau pakai CRF lebih tinggi agar cepat.
- Caption yang dibakar ke video sulit diubah; simpan juga berkas subtitle terpisah bila memungkinkan.
- Bahasa caption dan pemenggalannya mengikuti bahasa target; periksa dukungan karakter font dan arah tulis.

## 7. Audio dan musik

[PEDOMAN]

- Musik latar lebih pelan dari narasi (ducking saat narasi berbicara).
- Efek suara dipakai hemat dan tepat waktu; suara yang tidak berhubungan dengan aksi terasa murahan.
- Periksa lisensi musik dan efek suara. Catat sumber dan syarat atribusi.
- Untuk sinkron ke beat, tentukan BPM atau peta beat dulu, baru atur potongan; lebih mudah daripada menyesuaikan setelahnya.

## 8. Pre-production dan cinematography

Sebelum produksi, buat brief, audience, tujuan emosional/informasional, format, durasi, aspect ratio, platform, referensi, batasan, dan acceptance criteria. Breakdown menjadi sequence/scene/shot; tiap shot memiliki tujuan, framing, subject/action, camera movement, lens/look bila relevan, lighting, audio, durasi, dan kebutuhan aset.

- Storyboard dan shot list harus menjelaskan urutan visual, bukan sekadar daftar gambar.
- Rencanakan continuity karakter, wardrobe, props, screen direction, axis, lighting, waktu, dan posisi objek.
- Camera movement harus punya motivasi (reveal, follow, establish, emphasize); hindari gerakan dekoratif tanpa tujuan.
- Lens, framing, depth of field, exposure, dan lighting disesuaikan dengan format, sensor/render pipeline, dan mood. Jangan mengklaim parameter kamera fisik pada pipeline yang tidak mensimulasikannya.
- Jadwal produksi memperhitungkan asset creation, review, render, revision, dan delivery buffer.

## 9. Narrative dan visual direction

Gunakan struktur cerita yang sesuai medium: premise, setup, progression, conflict/tension, payoff, resolution/call-to-action bila dibutuhkan. Karakter perlu tujuan, motivasi, batas, perubahan, dan suara yang konsisten. Jaga timeline, sebab-akibat, world rules, continuity, pacing, scene transition, dan emotional progression. Hindari memaksakan struktur tiga babak bila bentuk karya membutuhkan struktur lain.

Art direction mencakup visual references, composition, hierarchy, palette, typography, material, lighting, texture, motion language, dan continuity rules. Catat keputusan di Style Bible (lihat `11-shared-systems.md`).

## 10. Post-production dan delivery

- Editing: pilih take, continuity, pacing, J/L cuts, rhythm, dan readability sesuai tujuan.
- Compositing: cek edge, matte, spill, tracking, perspective, color space, dan layer order.
- Color: samakan exposure/white balance antar-shot sebelum look creative; jaga skin tone dan highlight/shadow detail sesuai brief.
- Motion graphics/transitions harus mendukung informasi atau narasi.
- Audio: dialog intelligibility, ambience, Foley, SFX, music ducking, loudness target platform, true peak/clipping, dan channel layout diverifikasi.
- Subtitle: timing, line breaks, reading speed, safe area, punctuation, spelling, dan file terpisah bila dibutuhkan.
- Master: cek codec/container, resolution, fps, color space, audio codec, duration, file integrity, playback, dan platform specification.
- Simpan project/source, linked assets, fonts, lisensi, render settings, dan final master; jangan menghapus source sebelum delivery diterima.


## Netralitas produksi video dan motion

Tidak ada satu pendekatan produksi yang diwajibkan. Footage, motion graphics, procedural animation, generative tools, compositing, editing manual, atau kombinasi dapat dipilih sesuai brief, hak penggunaan, kemampuan tool, kontrol kreatif, biaya, dan kualitas target. Prinsip konsistensi dan inspeksi berlaku pada hasil, bukan sebagai preferensi terhadap metode tertentu.

## Routing gaya video berbasis cerita

Jika proyek berbasis Remotion dan berupa cerita, serial, animasi karakter, atau visual narrative, gunakan `03b-remotion-cerita.md` sebagai panduan utama untuk spektrum gaya (anime 2D, karakter 2D dengan environment 3D, manga/comic, 2D illustrated, stylized 3D, CGI, clay/claymation, stop-motion, semi-realistic, photoreal hybrid, 2.5D, mixed media, dan gaya lain). Modul ini tetap menjadi rujukan untuk pemilihan pipeline, pre-production, narrative, cinematography, editing, dan post-production. Jangan menganggap daftar gaya sebagai preset wajib; pilih atau rancang arah visual berdasarkan kebutuhan cerita dan kemampuan pipeline.
