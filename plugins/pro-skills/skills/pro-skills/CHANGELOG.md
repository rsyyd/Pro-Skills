# Changelog - Pro Skills

## 5.2.1 - 2026-12-18

### Diperbaiki
- Rilis kini membawa `pro-skills-plugin-<versi>.zip`: arsip folder plugin dengan `.claude-plugin/plugin.json` dan `skills/pro-skills/SKILL.md` di akar, untuk unggahan manual di claude.ai. `pro-skills-<versi>.zip` dan `.skill` tetap arsip skill saja dan ditolak dialog plugin.

## 5.2.0 - 2026-12-16

### Ditambah
- Modul 17 bagian 15: alur dan tabel untuk memperbaiki desain yang glitch.

## 5.1.1 - 2026-12-16

### Diperbaiki
- `cek-visual.py`: benda kecil yang bergerak tidak lagi dianggap beku; deteksi beku memakai piksel yang berubah dan menyebut rentang frame.

## 5.1.0 - 2026-12-10

### Ditambah
- Modul 17: spesifikasi render, sambungan adegan, dan audio masuk alur wajib.
- `cek-visual.py`: deteksi gerak patah dan laporan spesifikasi fps serta resolusi.

## 5.0.0 - 2026-12-02

### Berubah
- QA visual jadi pemeriksaan wajib setelah setiap adegan berubah dan masuk tabel "Otomatis menurut situasi" di `SKILL.md`.
- Nama modul 17 diseragamkan menjadi QA animasi lengkap.

## 4.0.0 - 2026-11-08

### Berubah
- `SKILL.md` dipadatkan dari 187 menjadi 92 baris: tabel otomatis, tabel modul, aturan dasar, dan slash command dalam satu halaman.

### Dihapus
- Modul 15 presentasi. Paket hanya animasi dan video.

## 3.1.0 - 2026-10-11

### Berubah
- `cek-visual.py` mengecek gerak patah, frame hitam atau beku, audio, dan spesifikasi render, bukan hanya frame beku.

## 3.0.0 - 2026-09-13

### Ditambah
- `references/17-qa-visual-animasi.md`: QA visual setelah adegan dibuat atau diubah.
- `scripts/cek-visual.py`: kandidat frame hitam atau beku dari hasil render.

### Berubah
- Klaim selesai wajib disertai hasil render atau pemeriksaan yang disebutkan.

## 2.1.0 - 2026-08-02

### Ditambah
- `vendor/`: caveman, ponytail, humanizer, dan humanizer-indonesia beserta lisensi, `SOURCES.md`, dan `SHA256SUMS`.
- `references/16-skill-bawaan.md`: pemicu, aturan gabungan, dan batas pemakaian ponytail di kode animasi.

### Berubah
- `scripts/validate.py` ikut memeriksa keutuhan `vendor/`.

## 2.0.0 - 2026-07-19

### Dihapus
- `references/01-coding.md` dan `references/02-web-ui-design.md`.

### Berubah
- `SKILL.md` ditulis ulang khusus animasi: routing hanya untuk video, motion, 3D, tulisan, riset, suara, dan QA.
- `00-context-routing.md` dipangkas ke sinyal animasi.

## 1.2.0 - 2026-04-26

### Ditambah
- `03a-remotion-art-direction.md` dan `03b-remotion-cerita.md`.
- `11-shared-systems.md`, `12-project-management.md`, dan `15-presentasi-pitch.md`.
- `07-skill-directory.md`, `13-domain-expansion.md`, dan `14-slash-commands.md`.
- `scripts/validate.py`, `scripts/check-links.py`, dan `scripts/build.sh`.

## 1.1.0 - 2026-03-15

### Ditambah
- `05-3d-assets.md`, `09-research.md`, dan `10-character-voice-audio.md`.

## 1.0.0 - 2026-02-08

### Ditambah
- Rilis pertama: `SKILL.md` dengan routing konteks, `00-context-routing.md`, dan modul inti lintas domain: `01-coding.md`, `02-web-ui-design.md`, `03-remotion.md`, `04-motion-video-other.md`, `06-writing-humanize.md`, `08-checklists.md`.
