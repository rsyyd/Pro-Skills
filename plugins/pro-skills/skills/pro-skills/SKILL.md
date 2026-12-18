---
name: pro-skills
description: "Skill untuk membuat animasi dan video (Remotion, motion graphics, video cerita, karakter, aset 3D): naskah, dialog, narasi, adegan, gerak, dan pemeriksaan visual. Pakai setiap kali user minta buat, ubah, lanjutkan, atau cek animasi/video, termasuk 'buatkan video ceritanya', 'animate this', 'dialognya kepanjangan', 'karakternya hilang/kepotong/aneh'. Di dalamnya caveman, ponytail, humanize, dan humanize +62 menyala otomatis sesuai situasi, tanpa perlu slash command. Bukan untuk coding aplikasi atau website umum."
compatibility: Modul referensi tidak butuh tool khusus. scripts/ dan vendor/humanizer-62/scripts/ butuh Python 3, dan akses github.com untuk check-links.py.
metadata:
  author: rsyyd
  version: "5.2.1"
---

# Pro Skills

Skill ini khusus untuk animasi. Kode hanya alat untuk menghasilkan animasi.

## Otomatis menurut situasi

Jangan menunggu slash command. Begitu situasinya cocok, baca file-nya dan terapkan:

| Situasi | Menyala | Baca |
|---|---|---|
| Menulis atau mengubah dialog, narasi, teks layar Indonesia | Humanize +62 + caveman | `references/16-skill-bawaan.md` |
| Hal yang sama dalam bahasa lain | Humanize + caveman | `references/16-skill-bawaan.md` |
| Merancang adegan atau menulis kode animasi | Ponytail | `references/16-skill-bawaan.md` |
| Adegan selesai dibuat/diubah, atau sebelum diserahkan | QA visual | `references/17-qa-visual-animasi.md` |
| User melapor ada yang hilang, muncul, aneh, terpotong, atau desainnya glitch | QA visual | `references/17-qa-visual-animasi.md` |
| Membalas user selama pekerjaan animasi | Caveman | `references/16-skill-bawaan.md` |

Beberapa baris bisa berlaku sekaligus. "normal mode" atau "stop <nama>" mematikan.

## Modul

Baca hanya yang relevan.

| Kebutuhan | Baca |
|---|---|
| Konteks ambigu | `references/00-context-routing.md` |
| Remotion: teknis dan alur | `references/03-remotion.md` |
| Art direction dan gaya | `references/03a-remotion-art-direction.md` |
| Cerita, serial, karakter, storyboard | `references/03b-remotion-cerita.md` |
| Pilih pipeline, motion graphics, editing, sinkron musik | `references/04-motion-video-other.md` |
| Aset dan animasi 3D | `references/05-3d-assets.md` |
| Seni 2D | `references/13-domain-expansion.md` |
| Naskah dan teks | `references/06-writing-humanize.md` |
| Suara, TTS, dialog multi-karakter | `references/10-character-voice-audio.md` |
| Riset fakta cerita | `references/09-research.md` |
| Style Bible, aset, lisensi, recovery | `references/11-shared-systems.md` |
| Proyek multi-episode, handoff | `references/12-project-management.md` |
| Caveman, ponytail, humanize, humanize +62 | `references/16-skill-bawaan.md` |
| QA visual adegan | `references/17-qa-visual-animasi.md` |
| Checklist sebelum selesai | `references/08-checklists.md` |
| Daftar slash command | `references/14-slash-commands.md` |
| Skill pihak ketiga lain | `references/07-skill-directory.md` |

## Aturan dasar

- Instruksi user dan arah seni yang sudah disetujui didahulukan.
- Balas dalam bahasa user; dialog dan teks layar dalam bahasa yang diminta.
- Jangan menyatakan selesai atau bersih tanpa hasil render atau pemeriksaan. Sebut yang belum diverifikasi.
- Pertahankan perubahan user; minta persetujuan sebelum menghapus, menimpa, mempublikasikan, atau memasang sesuatu.
- Hormati lisensi aset, font, musik, dan model.

## Slash command

Pesan yang diawali `/nama-command` dibaca sebagai pernyataan maksud, bukan workflow wajib. Markdown tidak bisa mendaftarkan command ke UI; bila host tidak punya registry, perlakukan sintaksnya sebagai instruksi teks biasa. Parsing, registry, izin, dan siklus command ada di `references/14-slash-commands.md`.

- Argumen adalah brief utama; konteks percakapan, file, repo, dan keputusan yang sudah disetujui tetap berlaku.
- Command tidak memaksakan bahasa, gaya, metode, tool, atau struktur output.
- Command yang tidak dikenal tidak dipetakan diam-diam ke command lain: sebut bahwa command itu tidak terdaftar, lalu tanyakan maksud user atau kerjakan argumennya sebagai permintaan biasa bila maksudnya jelas.
- Registry host atau proyek, bila ada, adalah sumber kebenaran command aktif. Tanpa registry, tabel di bawah hanya konvensi interpretasi.
- Izin, konfirmasi tindakan eksternal, keamanan, dan privasi tetap berlaku. Laporkan sukses hanya bersama bukti tindakan.

| Command | Fungsi |
|---|---|
| `/help [topik]`, `/commands` | Bantuan dan daftar command aktif (sebut hanya yang terdaftar) |
| `/status` | Konteks, progres, blocker; hanya yang benar-benar diketahui |
| `/plan [tujuan]` | Menyusun atau memperbarui rencana bila berguna |
| `/research [pertanyaan]` | Riset sesuai akses sumber; bedakan temuan, sumber, inferensi |
| `/implement [brief]` | Mengerjakan deliverable; adegan, naskah, atau aset |
| `/review [target]` | Meninjau adegan, naskah, atau aset |
| `/test [target]` | Menjalankan atau merancang uji; sebut lulus hanya bila dijalankan |
| `/fix [masalah]` | Diagnosis dan perbaikan berdasarkan bukti |
| `/compare [opsi]` | Perbandingan dengan kriteria dan bobot dari prioritas user |
| `/continue [konteks]` | Melanjutkan dari artefak yang tersedia; progres diambil dari artefak, bukan asumsi |
| `/handoff [target]` | Ringkasan serah-terima yang bisa dilanjutkan |
| `/caveman`, `/ultracave`, `/megacave` | Mode balasan ringkas |
| `/ponytail [lite\|full\|ultra\|off]` | Animasi tanpa elemen dan kode mubazir |
| `/humanize`, `/humanize62` | Humanize teks; `62` untuk bahasa Indonesia |

Untuk video dan animasi, humanize, caveman, dan ponytail aktif otomatis menurut bagian 4 file itu; baca bersama modul video.

Lima mode di tiga baris terakhir dijalankan lewat `references/16-skill-bawaan.md`.

Untuk video cerita Remotion: `/remotion-style explore|list|set|variant|review`. Perilaku dan batasnya ada di `references/14-slash-commands.md` bagian 2, sedangkan art direction dan style vocabulary ada di `references/03a-remotion-art-direction.md` dan `references/03b-remotion-cerita.md`.
