# Plugin Pro Skills

Folder ini adalah bentuk plugin Claude dari skill `pro-skills`. Entri marketplace di akar repo menunjuk ke
sini, dan isi skill ada di `skills/pro-skills/`.

Skill ini untuk membuat animasi dan video. Permintaan dibaca untuk sinyal konteks, lalu diarahkan ke satu
atau beberapa modul referensi: Remotion dan pipeline lain, motion graphics, video cerita dan serial,
storyboard dan arah seni, aset 3D, suara karakter dan TTS, naskah dan caption, sistem produksi bersama,
manajemen proyek, QA visual, dan checklist penutup. Kode ditulis sebagai bagian dari animasi, jadi ponytail
memangkas kode animasi, bukan pekerjaan perangkat lunak lain.

Empat skill bawaan di `vendor/` menyala dari konteks, bukan menunggu slash command: humanizer dan
humanizer-indonesia bersama caveman saat dialog, narasi, atau caption sedang ditulis; caveman saat membalas
selama pekerjaan animasi; ponytail saat adegan dirancang atau kode animasi ditulis. QA visual
(`references/17-qa-visual-animasi.md`) jalan setelah setiap adegan berubah dan sebelum diserahkan, dan
`scripts/cek-visual.py` menandai kandidat pop, gerak patah, frame hitam atau beku, serta masalah audio pada
hasil render.

Pasang dari marketplace (`/plugin install pro-skills@pro-skills`), unggah `pro-skills-plugin-<versi>.zip`
dari halaman rilis di claude.ai, atau salin `skills/pro-skills/` ke folder skills host. Validasi dengan
`python3 tests/check_marketplace.py` dan `python3 tests/check_plugin_zip.py` dari akar repo.
