# Pro Skills

Skill animasi dan video untuk Claude dan agent coding lain. Isinya tabel routing plus basis pengetahuan:
permintaan dibaca dulu untuk sinyal konteks, lalu hanya modul referensi yang dibutuhkan tugas itu yang
dimuat. Nama skill tidak perlu diketik untuk memicunya.

Pekerjaannya animasi, bukan coding umum: video cerita dan serial, motion graphics, Remotion dan pipeline
lain, storyboard dan arah seni, aset 3D, suara karakter dan TTS, naskah dan caption, render, serta QA
visual. Kode ditulis sebagai bagian dari animasi, dan ponytail dipakai untuk kode itu, bukan untuk proyek
perangkat lunak yang tidak berhubungan. Empat skill bawaan menyala sendiri saat konteksnya muncul, dan QA
visual jalan setelah setiap adegan berubah:

| Mode | Menyala saat |
|---|---|
| humanizer / humanizer-indonesia + caveman | dialog, narasi, caption, atau teks layar sedang ditulis atau diedit |
| caveman | membalas user selama pekerjaan animasi |
| ponytail | adegan dirancang atau kode animasi ditulis |
| QA visual (`17`) | adegan selesai atau berubah, sebelum diserahkan, atau user melapor ada yang hilang, aneh, terpotong, atau glitch |

Isi skill ditulis dalam bahasa Indonesia. Bahasa itu untuk instruksinya, bukan untuk hasil: balasan dan
deliverable mengikuti bahasa yang dipakai atau diminta user.

## Instalasi

### Marketplace plugin Claude Code

```bash
/plugin marketplace add rsyyd/Pro-Skills
/plugin install pro-skills@pro-skills
```

Manifest marketplace ada di `.claude-plugin/marketplace.json`; isinya menunjuk plugin di
`plugins/pro-skills/`. Plugin itu membawa `.claude-plugin/plugin.json` sendiri dan skill di
`skills/pro-skills/`. Plugin diletakkan di subfolder karena claude.ai melewati plugin yang `source`-nya
akar marketplace (`"."`).

### claude.ai

Lewat marketplace:

1. Buka [claude.ai/plugins](https://claude.ai/plugins) lalu pilih **Add marketplace**.
2. Tempel `https://github.com/rsyyd/Pro-Skills` dan konfirmasi **Synchronize**.
3. Buka marketplace itu dan pasang **Pro Skills**.

Lewat unggahan manual: unduh `pro-skills-plugin-<versi>.zip` dari
[rilis terbaru](https://github.com/rsyyd/Pro-Skills/releases/latest), lalu pilih berkas itu di dialog
tambah plugin. Arsip plugin punya `.claude-plugin/plugin.json`, `README.md`, dan
`skills/pro-skills/SKILL.md` di akar arsip. Jangan unggah `pro-skills-<versi>.zip` atau `.skill` ke
dialog itu: keduanya arsip skill saja dengan folder `pro-skills/` di akar, tanpa manifest plugin,
sehingga validasi plugin claude.ai menolaknya.

### OpenCode, Codex, Cursor, atau folder skills

```bash
git clone https://github.com/rsyyd/Pro-Skills.git
cp -r Pro-Skills/plugins/pro-skills/skills/pro-skills ~/.config/opencode/skills/pro-skills
```

Sesuaikan tujuannya dengan host: `~/.claude/skills/pro-skills/`, `~/.agents/skills/pro-skills/`, atau
`.cursor/skills/pro-skills/`. Nama folder yang dipasang harus sama dengan `name` di frontmatter
(`pro-skills`).

## Rilis

Setiap tag membawa aset bernama, di samping arsip source otomatis dari GitHub (arsip itu dibuat GitHub dan
tidak bisa diganti namanya):

| Aset | Isinya |
|---|---|
| `pro-skills-<versi>.skill` | arsip skill siap pasang, unzip ke folder skills |
| `pro-skills-<versi>.zip` | arsip yang sama dengan nama `.zip` |
| `pro-skills-plugin-<versi>.zip` | arsip plugin Claude untuk unggahan manual di claude.ai; `.claude-plugin/plugin.json`, `README.md`, dan `skills/pro-skills/` ada di akar arsip |
| `pro-skills-<versi>.sha256` | checksum ketiga file |

Bangun lokal dengan `python3 tools/package.py`; hasilnya di `dist/`. Saat tag di-push, workflow `rilis`
membangun file yang sama, memeriksa arsip plugin dengan `tests/check_plugin_zip.py`, memastikan tag cocok
dengan `plugin.json`, lalu mengunggahnya.

## Isi paket

| Bagian | Letak |
|---|---|
| Titik masuk, tabel routing, aturan dasar | [`SKILL.md`](plugins/pro-skills/skills/pro-skills/SKILL.md) |
| Routing konteks lebih rinci | [`references/00-context-routing.md`](plugins/pro-skills/skills/pro-skills/references/00-context-routing.md) |
| Aturan mode bawaan nyala otomatis | [`references/16-skill-bawaan.md`](plugins/pro-skills/skills/pro-skills/references/16-skill-bawaan.md) |
| Alur QA visual adegan dan render | [`references/17-qa-visual-animasi.md`](plugins/pro-skills/skills/pro-skills/references/17-qa-visual-animasi.md) |
| Modul domain (17 file) | [`references/`](plugins/pro-skills/skills/pro-skills/references/) |
| Skill bawaan dan sumbernya | [`vendor/SOURCES.md`](plugins/pro-skills/skills/pro-skills/vendor/SOURCES.md) |
| Skrip validasi, cek tautan, cek render | [`scripts/`](plugins/pro-skills/skills/pro-skills/scripts/) |
| Riwayat versi | [`CHANGELOG.md`](plugins/pro-skills/skills/pro-skills/CHANGELOG.md) |

Modul domain adalah referensi kondisional, bukan prosedur universal. Tugas membaca modul yang ditunjuk
sinyalnya, lalu menyesuaikan atau melewati sisanya.

## Validasi

```bash
python3 tests/check_marketplace.py
python3 tools/package.py --out /tmp/dist
python3 tests/check_plugin_zip.py /tmp/dist/pro-skills-plugin-*.zip

cd plugins/pro-skills/skills/pro-skills
python3 scripts/validate.py .
python3 scripts/check-links.py   # butuh jaringan
```

`check_marketplace.py` memastikan marketplace, manifest plugin, dan folder skill sepakat soal nama,
frontmatter skill bisa diparse, dan tautan lokal di README menuju file yang ada.
`check_plugin_zip.py` memastikan arsip plugin siap diterima claude.ai: manifest dan skill di akar arsip,
tanpa folder `bin/`, isinya sama persis dengan folder plugin, dan checksumnya cocok. `scripts/validate.py`
memeriksa panjang description, panjang SKILL.md, kesamaan versi dengan CHANGELOG, rujukan silang modul,
tanggal tinjauan, dan nomor bagian, tanpa jaringan. CI menjalankan ketiganya di setiap push.

Pemeriksa render menandai kandidat pop, gerak patah, frame hitam atau beku, dan masalah audio:

```bash
python3 scripts/cek-visual.py hasil.mp4 --fps 30 --size 1080x1920 --cuts 90,180
```

Butuh ffmpeg dan numpy. Hasilnya daftar kandidat untuk dilihat, bukan vonis.

## Lisensi

MIT, Copyright 2026 rsyyd — lihat [`LICENSE`](LICENSE). Skill di `vendor/` tetap memakai lisensi
asalnya: caveman Apache-2.0 (dengan opsi MIT), ponytail, humanizer, dan humanizer-indonesia MIT. Repo dan
commit asalnya ada di [`vendor/SOURCES.md`](plugins/pro-skills/skills/pro-skills/vendor/SOURCES.md).
