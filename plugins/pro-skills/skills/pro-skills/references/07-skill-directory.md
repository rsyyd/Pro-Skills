# 07 - Direktori skill pihak ketiga

Terakhir ditinjau: 22 November 2026. Detail yang cepat berubah (versi, harga, lisensi, API) dicek ke sumber resmi sebelum dipakai.

Dikumpulkan dari halaman sumber masing-masing per 22 November 2026; tanggal itu berlaku untuk semua entri di bawah. Entri yang isinya belum dibaca dari sumbernya sudah dibuang dari daftar, jadi tidak ada entri yang hanya dikenal dari judul atau deskripsi direktori. Direktori ini katalog opsi, bukan peringkat universal, dan urutannya tidak menyiratkan kualitas. Jumlah bintang dan install berbeda antar situs dan cepat berubah; pakai sebagai sinyal tambahan. Isi SKILL.md dan script tiap skill tetap harus dibaca sebelum install.

Semua perintah install di bawah diambil dari halaman sumber. Semua butuh agent yang mendukung format SKILL.md (Claude Code, Codex, Cursor, Gemini CLI, dan lain-lain, tergantung skill).

## Aturan sebelum merekomendasikan atau memasang

1. **Skill terpasang didahulukan.** Kalau environment sudah punya skill yang cocok dengan tugas, pakai itu. Sarankan install baru hanya bila ada kekurangan nyata.
2. **Pasang hanya dengan persetujuan user.** Jalankan perintah install hanya setelah user menyetujui.
3. **Keamanan:** skill adalah kode pihak ketiga. Baca SKILL.md dan semua script sebelum install. Snyk (ToxicSkills, 5 Februari 2026, korpus ClawHub dan skills.sh) memindai 3.984 skill: 36,82% punya masalah keamanan tingkat apa pun, 13,4% punya masalah kritis, dan 76 payload berbahaya terkonfirmasi (angka dicocokkan ulang dengan halaman Snyk pada 22 November 2026).
4. **Cek tautan sebelum merekomendasikan.** Repo cepat dihapus atau pindah nama. Jalankan `python3 scripts/check-links.py` (butuh akses ke github.com) sebelum memberi rekomendasi atau merilis ulang direktori ini; buang entri yang tidak ada dan perbarui nama yang pindah. Tanpa akses jaringan, sebut bahwa tautan belum dicek.
5. **Evaluasi jumlah skill sesuai manfaat dan beban.** Skill tambahan dapat memperluas kemampuan, tetapi skill yang tumpang tindih dapat menambah beban konteks, konflik instruksi, dan risiko salah-trigger.
6. **Gabungkan bila saling melengkapi.** Beberapa skill atau pipeline dapat digunakan bersama jika tanggung jawabnya berbeda dan integrasinya jelas. Pilih satu skill per fungsi agar instruksi tidak saling bertentangan.
7. **Cek persyaratan:** versi Node, ffmpeg, Python, browser. Beberapa membutuhkan banyak dependency.
8. **Cek lisensi.** Skill MIT umum, tapi periksa tiap repo. Lisensi Remotion terpisah dari lisensi skill-nya.
9. **Salinan dan turunan** bisa berbeda dari sumber aslinya. Periksa isinya sebelum memakai.
10. **Jika bentrok:** instruksi user, lalu konvensi proyek, lalu skill domain, lalu skill umum.
11. **Setelah install:** restart agent bila diminta, lalu coba pada tugas kecil sebelum dipakai sungguhan.

## B. Remotion

Sumber: repo `remotion-dev/skills` (dari pengembang Remotion). Install seluruh set:

```
npx skills add remotion-dev/skills
```

atau dengan GitHub CLI: `gh skill install remotion-dev/skills`, atau dari dalam project Remotion: `npx remotion skills add`. Opsi untuk memilih satu skill: `npx -y skills add remotion-dev/skills --skill remotion-best-practices --agent claude-code`.

Daftar skill di repo itu dan fungsinya ada di `03-remotion.md` bagian 1: mediabunny, remotion-best-practices (router), remotion-captions, remotion-create, remotion-docs, remotion-interactivity, remotion-license, remotion-maps, remotion-markup, remotion-multimedia, remotion-render, remotion-saas, remotion-studio, remotion-upgrade.

Salinan dan skill komunitas Remotion (isi tidak dijamin sama dengan versi dari pengembang Remotion):

| Skill | Sumber | Catatan |
|---|---|---|
| remotion-best-practices (salinan) | davila7/claude-code-templates, digitalsamba/agent-video-toolkit, millionco/react-doctor, sickn33/agentic-awesome-skills, vercel-labs/json-render | Salinan atau varian. Periksa isinya |
| remotion-to-hyperframes | heygen-com/hyperframes | Memindahkan komposisi Remotion ke HTML HyperFrames. Hanya jika user eksplisit meminta porting |
| remotion-video | dgtldept/claude-marketing | Praktik terbaik video Remotion: animasi, transisi, grafik, render. Install: clone repo lalu salin `skills/remotion-video` ke `~/.claude/skills/` |
| remotion-video-creation | affaan-m/ecc | Menurut halamannya tidak mengajarkan Remotion dari nol, tapi memperbaiki detail implementasi. Install: `npx -y skills add affaan-m/ecc --skill remotion-video-creation --agent claude-code` |

## C. Humanize dan anti slop untuk tulisan

| Skill | Sumber | Fungsi dan catatan |
|---|---|---|
| humanize | shir-danishyar/humanize | Dua mode, kesadaran register, kalibrasi suara, linter deterministik |
| humanizer | blader/humanizer | Hapus tanda tulisan AI berdasarkan panduan Wikipedia. Ada kalibrasi suara dari contoh tulisan. Bisa dipasang via skills CLI, plugin Claude Code, atau manual. Install: `git clone https://github.com/blader/humanizer.git ~/.claude/skills/humanizer`; pakai `/humanizer` |
| humanizer (salinan) | davila7/claude-code-templates, LeoYeAI/agent-master-skills | Salinan atau turunan blader. Periksa isinya |
| humanizer (varian) | rbaddam/humanizer | Nada untuk design doc, README, komentar kode, Slack, email. Tidak mengubah istilah teknis. Lisensi Apache 2.0 |
| unslop | asavvin-pixel/unslop | Teks Inggris saja: tipografi, kosakata, struktur; kalibrasi suara |

Catatan: semua berorientasi bahasa Inggris, dan sebagian hanya mendukung Inggris. Untuk bahasa lain, gunakan `06-writing-humanize.md` sebagai panduan dan periksa hasil dengan kaidah bahasa itu.

## E. Aset 3D dan game

| Skill | Sumber | Fungsi dan catatan |
|---|---|---|
| Blender MCP | proyek Blender MCP | MCP server untuk mengontrol Blender dari Claude. Bukan skill; butuh Blender berjalan |
| cadsmith | JonFermin/cadsmith | Model parametrik build123d/CadQuery + preview Three.js; `/make-model`, `/edit-model`, `/export-model` |
| Game Developer Skill | Jeffallan/claude-skills (path skills/game-developer) | Unity, Unreal, Godot, ECS, shader, optimasi game |
| threejs-skills | CloudAI-X/threejs-skills | Referensi API Three.js, contoh, performa, integrasi; menargetkan three.js r186 (R3F 9.8, drei 10.7) menurut README |

## F. Video, motion, dan editing (berbasis HTML/ffmpeg, bukan Remotion)

| Skill | Sumber | Fungsi dan catatan |
|---|---|---|
| claude-motion-design | howseen-ai/claude-motion-design | Motion design murni kode, potong ke beat |
| HyperFrames | heygen-com/hyperframes | HTML + GSAP dirender ke MP4. Install: `npx skills add heygen-com/hyperframes`. Detail di `04-motion-video-other.md` |
| motion-video-skill | bestagentkits/motion-video-skill | Video 1080p 30 fps beat-synced. Install: `npx skills add bestagentkits/motion-video-skill` |
| no-slop-motion | ferndesk/no-slop-motion | Film launch dan brand yang terlihat diarahkan. Dibangun di atas HyperFrames |

## G. Utilitas ekosistem

- **beck:** alat pihak ketiga untuk mengindeks dan menautkan skill ke beberapa agent. Tidak wajib.
- **Membuat skill sendiri:** di aplikasi Claude atau Claude Code, Customize, Skills, Create Skill, Create with Claude. Skill taste pribadi sebaiknya berisi brief presisi (selalu pakai apa, tidak pernah pakai apa), bukan kata sifat samar.
- **skills CLI:** `npx skills add <owner/repo> --skill <nama> --agent claude-code` memasang ke `.claude/skills/` project. Opsi `-g` global, `-y` non-interaktif.

## H. Menyusun kombinasi (netral)

Tidak ada kombinasi baku. Mulai dari fungsi yang dibutuhkan tugas, lalu pilih **satu** kandidat per fungsi memakai kriteria di `00-context-routing.md` bagian 3. Skill yang sudah terpasang didahulukan. Kolom kandidat alfabetis dan bukan peringkat.

| Fungsi | Kandidat yang tercatat | Catatan pemilihan |
|---|---|---|
| Aset 3D web | cadsmith (parametrik), threejs-skills | Ikuti library 3D yang sudah dipakai proyek |
| Panduan desain frontend | frontend-design, frontend-design-deslop, taste-skill, web-design-skill | Cocokkan dengan stack dan brief; pakai satu saja |
| Pipeline video berbasis HTML/ffmpeg | claude-motion-design, HyperFrames, motion-video-skill, no-slop-motion (butuh HyperFrames) | Satu pipeline per project |
| Pipeline video React | set skill remotion-dev/skills (pilih per fungsi: create, markup, studio, render, captions, maps, docs) | Hanya bila Remotion dipakai |
| Tulisan dan humanize | humanize, humanizer (blader), humanizer (rbaddam), unslop (Inggris saja) | Default: skill bawaan (blader, dan humanizer-indonesia untuk bahasa Indonesia); lainnya alternatif |

## I. Tool capability verification dan routing

Direktori skill pihak ketiga bukan katalog tool yang dijamin tersedia. Sebelum memakai atau merekomendasikan tool:

1. Pastikan nama/identitas proyek dan sumber resminya benar.
2. Baca dokumentasi/README yang relevan dan cocokkan versi dengan environment.
3. Catat kemampuan yang **terverifikasi di runtime**, **didokumentasikan vendor**, **inferensi**, atau **belum terverifikasi**.
4. Periksa persyaratan, izin, penanganan data, telemetri, lisensi, harga/kredit, batas laju, pemeliharaan, dan kompatibilitas.
5. Uji alur minimum yang relevan sebelum menyatakan integrasi berfungsi.
6. Siapkan alternatif bila tool tidak tersedia atau gagal.

Tool registry lintas proyek dikelola di `11-shared-systems.md`. Beri tanggal dan sumber bila harga atau versi yang cepat berubah dicatat di instruksi statis.

## J. Kandidat shared systems dan produksi

Nama berikut adalah kandidat yang harus diverifikasi, bukan rekomendasi otomatis:

- **Research/source extraction:** Firecrawl atau tool crawling/search lain yang memenuhi kebutuhan sumber, robots/terms, rate limits, dan provenance.
- **3D assets:** Blender, Geometry Nodes, Three.js/R3F, CAD parametrik, Meshy, Tripo, Poly Haven, ambientCG; lihat `05-3d-assets.md`.
- **Voice/audio:** ElevenLabs atau provider TTS/audio lain, local TTS, DAW/audio tools, forced-alignment tool; lihat `10-character-voice-audio.md`.
- **Project memory/asset tracking:** Markdown/JSON/YAML, Git, database, issue tracker, atau DAM yang benar-benar tersedia.
- **Automation/CI:** shell scripts, task runner, CI provider, scheduler, workflow engine; pilih berdasarkan environment.

Simpulkan keberadaan API publik, endpoint, parameter, atau hak komersial dari dokumentasi resmi dan terms aktual, bukan dari nama produk.

## Netralitas direktori

Skill yang tercantum adalah opsi yang perlu dievaluasi, bukan standar kualitas universal. Periksa kecocokan tugas, instruksi aktual, akses, lisensi, keamanan, kompatibilitas, biaya, dan potensi konflik. Skill dapat digunakan sendiri atau dikombinasikan bila perannya saling melengkapi. Preferensi gaya atau workflow dari skill pihak ketiga tidak otomatis berlaku untuk seluruh proyek; terapkan hanya pada ruang lingkup yang sesuai dengan kebutuhan dan instruksi.
