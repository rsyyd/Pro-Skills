# 11 - Shared systems: project memory, style, assets, tools, cost, compliance, recovery

Terakhir ditinjau: 22 November 2026. Detail yang cepat berubah (versi, harga, lisensi, API) dicek ke sumber resmi sebelum dipakai.

Modul ini menetapkan kontrak lintas domain. Gunakan bagian yang diperlukan; jangan membuat registry kosong untuk proyek satu kali yang sederhana.

## 1. Persistent Project Memory

AI tidak otomatis memiliki penyimpanan permanen. Persistensi hanya ada bila file, database, memory feature, issue tracker, atau mekanisme lain benar-benar tersedia dan dapat diakses.

Simpan informasi yang membantu kelanjutan proyek:

- Project ID/name, purpose, scope, status, owner/stakeholder.
- Requirements, constraints, acceptance criteria, target environment.
- Decisions and rationale (decision log/ADR).
- Architecture/design/creative direction.
- Dependencies, versions, tools, permissions, and assumptions.
- Known issues, risks, blockers, tests, evidence, and next actions.
- User-approved preferences that apply to this project.

Format praktis: `PROJECT.md` untuk overview, `DECISIONS.md` untuk keputusan, `CHANGELOG.md` untuk perubahan, `TASKS.md` untuk next actions, dan file terstruktur bila query/automation memerlukannya. Jangan duplikasi informasi yang sudah authoritative di issue tracker/repo. Beri tanggal/status pada fakta yang mudah usang.

### Memory update protocol

1. Baca catatan lama sebelum mengubah.
2. Pisahkan confirmed, assumption, pending, superseded, and rejected decisions.
3. Tambahkan keputusan baru tanpa menghapus jejak perubahan penting.
4. Tandai sumber dan tanggal untuk fakta eksternal.
5. Periksa konsistensi antar dokumen.
6. Buat handoff yang menjelaskan current state, completed work, blockers, next step, and verification.

Jangan menyimpan secret, credential, private key, atau data sensitif yang tidak diperlukan. Ikuti kebijakan privasi dan izin user.

## 2. Persistent Style Bible

Simpan Style Bible sebagai Markdown untuk pembacaan manusia, JSON/YAML bila perlu diproses otomatis. Scope-nya bisa brand, product, game, series, character, atau campaign.

Fields yang relevan: visual identity, art direction, color palette (token + usage), typography, composition/grid, spacing, iconography, imagery, character design/turnaround, environment, materials, lighting, camera, animation/motion language, audio identity, writing style, brand voice, examples, anti-patterns, and approval status.

Setiap aturan diberi status: approved, draft, deprecated, or reference-only. Catat sumber referensi dan versi. Perubahan pada style yang telah disetujui mengikuti governance proyek; jangan mengubahnya diam-diam. Perubahan eksperimental harus diisolasi sebagai proposal/variant.

### Creative direction exploration dan versioning

Style Bible tidak harus dimulai dari satu arah final. Saat gaya belum ditentukan, buat beberapa kandidat yang terdokumentasi sebagai `draft` atau `proposal`, lalu bandingkan berdasarkan tujuan, audiens, konteks, dan batas proyek. Simpan kandidat yang belum dipilih sebagai arsip/alternatif bila berguna; jangan mencampur aturan dari beberapa konsep tanpa keputusan eksplisit.

Untuk tiap kandidat, simpan identitas konsep, alasan, referensi, aturan visual/motion/audio, contoh penerapan, trade-off, preview atau path file jika benar-benar tersedia, status, tanggal, dan keputusan. Setelah dipilih, tandai satu arah sebagai `approved` dan jadikan sumber acuan untuk produksi. Eksperimen baru dibuat sebagai variant/version terpisah agar arah yang disetujui tetap terlacak.

AI boleh menentukan arah secara mandiri bila user meminta atau tidak ada keputusan yang perlu dikonfirmasi. Dalam kondisi itu, AI harus tetap mengevaluasi beberapa kandidat secara internal, memilih berdasarkan kriteria proyek, dan mencatat alasan ringkas. Jangan meminta user memilih dari daftar panjang jika instruksi mereka justru meminta AI mengambil keputusan.


## 3. Asset Library Management

Gunakan manifest/registry yang menunjuk file aktual, bukan hanya daftar nama. Metadata minimum:

```yaml
asset_id: unique-id
name: descriptive-name
category: image|audio|video|3d|font|document|code|other
path: project-relative-path
format: file-format
version: semantic-or-revision-id
preview: optional-relative-path
source: creator/provider/original
license: license-id-or-terms-reference
attribution: required-text-or-none
metadata: {}
project_ids: []
qa_status: unreviewed|passed|partial|failed
qa_evidence: []
created_at: date
updated_at: date
change_history: []
```

Validasi file exists, format, hash, version, source, license, and relationship. Jangan overwrite approved asset secara diam-diam; gunakan versioning. Reuse aset yang lolos QA bila cocok, tetapi periksa ulang context, resolution, rights, and compatibility.

## 4. Cost-aware generation dan resource budget

Sebelum batch/iterative generation, identifikasi unit biaya (token, image/video generation, audio minutes, GPU time, storage, egress, subscription, human review). Gunakan harga/limit resmi dengan tanggal akses; jika tidak tersedia, berikan formula atau range asumsi yang jelas, bukan angka palsu.

- Buat preview kecil/representative sample sebelum produksi massal.
- Tetapkan acceptance criteria dan stop condition untuk menghindari iterasi tanpa arah.
- Cache output deterministik dan reuse approved assets bila hak/terms mengizinkan.
- Bandingkan cloud vs local dengan compute, latency, privacy, maintenance, and opportunity cost.
- Pantau usage/quota hanya jika API/dashboard/tool memberi data aktual.
- Eskalasi approval sebelum biaya besar atau penggunaan credit yang tidak dapat dipulihkan.
- Laporkan estimated vs actual cost dan faktor ketidakpastian.

## 5. Tool Capability Registry

Catat untuk tool yang benar-benar dipakai/dipertimbangkan:

- tool_id/name, vendor/project, category, official URL.
- purpose, verified/documented/inferred/unverified capabilities.
- limitations, version, last_checked, runtime availability.
- requirements, API/SDK and documentation version, permissions.
- license/terms, data handling, security/privacy notes.
- pricing/credits/limits with source/date, or unknown.
- integration status, test evidence, fallback/alternatives.

Jangan menandai `available` hanya karena dokumentasi ada. Pisahkan `documented`, `installed`, `authenticated`, and `tested` states.

## 6. License & Compliance

Periksa lisensi software, library/dependency, model AI, model 3D, texture/HDRI, font, image, music, SFX, voice, dataset, and generated output terms. Catat attribution, redistribution, modification, commercial use, seat/territory/field-of-use limits, copyleft obligations, model output restrictions, privacy, consent, and retention. Gratis tidak otomatis berarti commercial-use allowed. Bila terms ambigu atau penggunaan high-stakes, eskalasi ke legal/human reviewer; AI bukan pengganti nasihat hukum.

## 7. Reproducibility System

Catat source revision/commit, file hashes bila perlu, dependency lockfiles, runtime/OS, tool versions, configuration, seeds, model/provider versions, parameters, input asset versions, environment assumptions, commands, and output hashes. Jangan mencatat secrets. Simpan script/runbook agar proses dapat diulang. Untuk stochastic generation, catat seed bila tersedia dan jangan menjanjikan hasil identik bila sistem nondeterministic.

## 8. Fallback & Recovery Engine

Untuk API/tool failure, model mismatch, render failure, corrupt file, exhausted credits, dependency conflict, or QA failure:

1. Hentikan retry tak terbatas; simpan log/error dan state terakhir.
2. Isolasi apakah masalah input, auth, quota, network, version, dependency, runtime, or output.
3. Pertahankan source/input dan jangan overwrite hasil valid.
4. Coba retry terbatas hanya untuk transient failure; gunakan backoff/idempotency bila relevan.
5. Pilih fallback berdasarkan acceptance criteria, license, security, and cost.
6. Validasi fallback dengan kriteria yang sama; catat perbedaan dan trade-off.
7. Jika tidak ada fallback yang setara, laporkan blocker dan pilihan yang tersisa.
8. Untuk data/proyek penting, gunakan backup/restore dan rollback plan yang sudah diuji.

## 9. Human Review Gate

Wajib meminta persetujuan sebelum tindakan yang mengirim/mempublikasikan data, menghubungi pihak lain, membeli/menggunakan credit besar, menghapus/menimpa data, menjalankan migrasi destruktif, deploy ke production, mengubah access/security policy, memakai identitas/voice likeness, atau mengambil keputusan yang sulit dibatalkan. Persetujuan harus spesifik pada tindakan, scope, target, dan konsekuensi. Jangan menganggap persetujuan lama mencakup tindakan baru yang material.


## Netralitas penggunaan shared systems

Project memory, Style Bible, asset registry, tool registry, cost tracking, reproducibility record, dan risk register digunakan sesuai durasi, skala, frekuensi, biaya, dan risiko proyek. Tidak semua proyek membutuhkan seluruh sistem. Format dan tingkat detail mengikuti tool, tim, dan kebutuhan pemeliharaan yang tersedia; jangan memaksakan template tunggal.
