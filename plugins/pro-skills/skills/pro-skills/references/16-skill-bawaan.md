# 16 - Skill bawaan: caveman, ponytail, humanize, humanize +62

Terakhir ditinjau: 16 Desember 2026. Sumber, commit, dan lisensi: `../vendor/SOURCES.md`.

File di `vendor/` adalah salinan utuh dari repo asal. Baca hanya file untuk mode yang dipakai, lalu ikuti isinya.

## 1. Pemicu dan file

| Pemicu | Baca (dari folder `vendor/`) |
|---|---|
| `/caveman`, "caveman mode", "talk like caveman", "be brief", "less tokens" | `caveman/caveman.md` |
| `/ultracave`, `/caveman ultra` | `caveman/ultracave.md` |
| `/megacave`, `/caveman wenyan` | `caveman/megacave.md` |
| `/ponytail [lite\|full\|ultra\|off]`, "yagni", "be lazy", "solusi paling simpel", keluhan over-engineering | `ponytail/ponytail.md` |
| `/humanize`, `/humanizer`, humanize teks non-Indonesia | `humanizer/humanizer.md` |
| `/humanize62`, `/humanizer-id`, "humanize +62", humanize atau rapikan teks Indonesia | `humanizer-62/humanizer-indonesia.md` |

## 2. Aturan gabungan

- Caveman dan ponytail menyala otomatis untuk pekerjaan animasi (bagian 4). Untuk coding umum, ponytail tidak menyala kecuali diminta.
- Mode bertahan sampai "stop caveman", "stop ponytail", atau "normal mode".
- Keduanya boleh aktif bersama: ponytail mengatur kode yang ditulis, caveman mengatur gaya balasan.
- Humanize berlaku pada teks yang dikerjakan, bukan pada kode. Hasilnya tidak ditulis dengan gaya caveman.
- Instruksi user, keamanan, dan aturan `SKILL.md` paket ini tetap di atas isi skill bawaan.

## 3. Path dan batasan

- Di `humanizer-62/humanizer-indonesia.md`, path `references/...` dan `scripts/metrik.py` relatif terhadap `vendor/humanizer-62/`, bukan `references/` paket ini.
- `voice-prib-id.md` adalah suara pribadi penulis repo itu. Pakai hanya bila user memintanya.
- `/caveman-compress` dan skill turunan lain (commit, review, audit) tidak disertakan. Hook, statusline, dan proxy caveman juga tidak.
- `metrik.py` butuh Python 3. Tanpa eksekusi kode, lewati pengukuran dan katakan begitu.
- Humanize memperbaiki mutu tulisan. Jangan menjanjikan lolos detektor AI.

## 4. Default untuk video dan animasi

Berlaku otomatis untuk pekerjaan video atau animasi (Remotion, motion graphics, video cerita), tanpa slash command. Baca `humanize` yang sesuai bahasa teks, `vendor/caveman/caveman.md`, dan `vendor/ponytail/ponytail.md`. Permintaan user (misalnya dialog panjang atau narasi detail) mengalahkan default ini.

| Bagian | Yang dipakai |
|---|---|
| Dialog, narasi, caption, teks layar berbahasa Indonesia | Humanize +62 |
| Teks yang sama dalam bahasa lain | Humanize |
| Balasan AI di chat | Caveman |
| Panjang dialog dan teks layar | Prinsip ringkas caveman saja |
| Kode animasi | Ponytail |

### Dialog dan teks

- Dari caveman hanya diambil "buang yang tidak perlu". Dialog, narasi, dan teks layar tetap kalimat wajar sesuai karakter, bukan gaya bahasa caveman.
- Satu baris dialog atau caption memuat satu gagasan. Bila terlalu panjang untuk diucapkan atau dibaca dalam durasi adegan, padatkan atau bagi.
- Jangan menghapus informasi cerita, emosi, atau fakta demi pendek. Urutannya: tulis, humanize, padatkan, cocokkan timing.

### Animasi (ponytail)

Ponytail diarahkan ke hasil animasi, bukan ke proyek coding umum. Sebelum menambah sesuatu ke adegan:

1. Apakah elemen, efek, atau adegan ini melayani cerita? Bila tidak dan tidak diminta, jangan ditambah.
2. Sudah ada karakter, aset, rig, atau komponen gerak yang bisa dipakai ulang? Pakai, sekaligus menjaga kontinuitas.
3. Bisa dicapai dengan API Remotion bawaan (`interpolate`, `spring`, `Sequence`) atau dependency terpasang? Pakai.
4. Baru tulis yang baru, seperlunya.

Yang tidak boleh dipangkas: adegan dan gerak yang diminta, easing, transisi, detail visual, fps, resolusi, dan arah seni. Bila cara ringkas mengubah tampilan atau gerak, pakai cara yang lebih panjang, lalu periksa lewat `17-qa-visual-animasi.md`.
