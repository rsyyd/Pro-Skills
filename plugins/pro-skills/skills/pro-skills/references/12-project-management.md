# 12 - Project management: planning, dependencies, progress, risk, handoff

Terakhir ditinjau: 22 November 2026. Detail yang cepat berubah (versi, harga, lisensi, API) dicek ke sumber resmi sebelum dipakai.

## 1. Kapan digunakan

Gunakan untuk proyek multi-tahap, multi-file, multi-domain, produksi berulang, pekerjaan yang harus dilanjutkan antar-sesi, atau perubahan yang memiliki dependency dan risiko. Untuk tugas kecil, cukup buat daftar langkah singkat.

## 2. Project brief dan scope control

Brief minimum: problem/opportunity, objective, users/audience, deliverables, in-scope, out-of-scope, constraints, dependencies, target environment, acceptance criteria, stakeholders/approvers, and assumptions. Label setiap pernyataan penting sebagai Fact, Requirement, Decision, Assumption, atau TBD bila statusnya belum pasti.

Scope change harus mencatat alasan, perubahan deliverable, impact terhadap timeline/cost/risk/architecture, dan approval bila diperlukan. Jangan menyelipkan requirement baru seolah sudah disetujui.

## 3. Work breakdown dan dependency

Pecah pekerjaan menjadi task yang memiliki outcome terukur, owner/agent bila relevan, status, dependencies, estimate basis, acceptance criteria, and evidence. Tandai critical path dan dependency eksternal. Hindari task terlalu besar yang tidak dapat diverifikasi atau terlalu kecil sehingga overhead mengalahkan manfaat.

Status yang disarankan: `backlog`, `ready`, `in_progress`, `blocked`, `review`, `done`, `cancelled`. Done memerlukan bukti acceptance criteria, bukan sekadar aktivitas selesai.

## 4. Milestone dan progress tracking

Milestone mewakili outcome/decision point, bukan jumlah jam kerja. Catat planned vs actual, deliverables, unresolved issues, approvals, and exit criteria. Progress report harus membedakan completed, in progress, blocked, and not started. Jangan membuat persentase progres tanpa basis task/weight yang jelas.

## 5. Change impact analysis

Sebelum perubahan, identifikasi file/module/API/schema/assets/consumers/tests/docs yang terdampak. Pertimbangkan backward compatibility, migration, data, license, visual continuity, audio timing, deployment, and rollback. Setelah perubahan, jalankan regression check yang relevan pada dependent components.

## 6. Version dan revision management

Gunakan versioning sesuai artefak: semantic versioning bila kontrak software cocok; revision ID/sequence untuk dokumen, desain, render, dan aset. Catat author/source, date, change summary, compatibility, and approval. Jangan menyamakan version number yang tidak punya definisi. Simpan source editable dan release artifact terpisah.

## 7. Risk register dan recovery planning

Risk record: ID, risk, likelihood, impact, exposure/priority, trigger, mitigation, contingency, owner, status, and review date. Risiko mencakup technical, schedule, cost, data, security, privacy, legal/license, vendor, quality, and delivery. Untuk risiko besar, definisikan rollback/recovery, backup, decision threshold, and approver.

## 8. Deliverable management

Daftar file/artefak, format, destination, version, dependencies, license, QA status, acceptance status, and handoff notes. Pastikan deliverable dapat dibuka di aplikasi target, path benar, linked assets tersedia, dan source/final dibedakan. Jangan menyatakan siap distribusi sebelum hak penggunaan dan export integrity diperiksa.

## 9. Project handoff

Handoff harus menjawab:

- Tujuan dan status terkini.
- Apa yang selesai dan bukti validasinya.
- Keputusan penting dan alasan.
- File/path/versi yang authoritative.
- Hal yang belum selesai, blocker, asumsi, dan risiko.
- Dependency dan akses yang diperlukan (tanpa membagikan secret).
- Next action terurut dengan acceptance criteria.
- Cara menjalankan/test/preview pekerjaan.

Simpan handoff di lokasi proyek yang benar-benar tersedia. Jangan mengklaim memory permanen bila hanya tertulis dalam percakapan.


## Netralitas project management

Metode seperti Agile, Scrum, Kanban, Waterfall, milestone-driven, issue-driven, atau pendekatan hybrid bukan pilihan universal. Gunakan metode yang sesuai dengan pola kerja, ukuran tim, ketidakpastian, regulasi, dependency, dan kebutuhan pelaporan. Untuk pekerjaan kecil, percakapan dan daftar tugas sederhana dapat mencukupi. Jangan membuat artefak manajemen hanya untuk memenuhi template.
