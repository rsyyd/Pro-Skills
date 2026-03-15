# 09 - Research engine: discovery, verification, synthesis, dan feasibility

Terakhir ditinjau: 22 November 2026. Detail yang cepat berubah (versi, harga, lisensi, API) dicek ke sumber resmi sebelum dipakai.

## 1. Scope dan kapan dipakai

Gunakan modul ini saat jawaban membutuhkan informasi eksternal, informasi yang berubah, klaim penting, dokumentasi teknis, academic research, repository analysis, product/technology comparison, competitive analysis, atau keputusan feasibility. Tidak perlu riset formal untuk tugas kreatif murni yang tidak meminta referensi dan tidak bergantung pada fakta eksternal.

## 2. Research planning

1. Ubah permintaan menjadi pertanyaan riset yang dapat dijawab.
2. Tentukan keputusan/deliverable yang akan didukung, scope, time window, geography/version, audience, dan depth.
3. Pecah menjadi sub-questions dan tentukan evidence yang diperlukan.
4. Tetapkan kriteria sumber: authority, proximity to primary evidence, recency, reproducibility, independence, and relevance.
5. Buat search plan dan daftar unknowns. Hindari mencari tanpa pertanyaan yang jelas.

## 3. Source discovery dan prioritas

Prioritaskan, sesuai topik:

1. Primary sources: official documentation, standards, source code, release notes, official policy/terms, original dataset, direct statements, filings.
2. Original research: peer-reviewed paper, preprint (ditandai belum peer-reviewed), technical report, benchmark methodology.
3. Maintainer/vendor repositories and issue trackers for implementation details.
4. Independent expert analysis and reputable reporting for context.
5. Forums/social posts as anecdotal evidence or issue discovery, not sole support for high-impact claims.

Cari sumber yang berlawanan atau membatasi klaim awal. Search snippets bukan pengganti membuka sumber penting. Untuk crawling, scraping, atau extraction tools (termasuk Firecrawl bila tersedia), periksa terms, robots directives, access controls, rate limits, privacy, and applicable law. Jangan bypass authentication/paywall atau kontrol akses.

## 4. Source verification dan cross-check

Untuk setiap klaim penting, catat:

- Claim dan jenisnya (fact, interpretation, recommendation).
- Source, publisher/author, URL atau identifier, publication/update date, access date.
- Apakah sumber primer, sekunder, atau anecdotal.
- Bukti spesifik yang mendukung, batas scope, dan versi yang dibahas.
- Corroborating/contradicting sources dan independence-nya.

Cross-verification bukan menghitung jumlah link. Dua artikel yang mengutip press release yang sama bukan dua bukti independen. Periksa original source, method, sample, definitions, and context. Untuk angka, cek denominator, units, time range, rounding, and methodology.

## 5. Technical documentation research

- Identifikasi exact product/library, version, runtime, platform, and feature.
- Buka dokumentasi resmi pada versi yang cocok; baca migration guide, changelog, API reference, limitations, and examples.
- Bedakan documented capability dari observed runtime behavior.
- Jangan menulis endpoint, parameter, SDK method, permission, atau limit dari ingatan bila dapat berubah.
- Contoh kode yang belum dijalankan harus diberi label conceptual/untested. Catat hasil minimum smoke test bila dilakukan.

## 6. Academic paper research

Periksa title, authors, venue, publication date, DOI/arXiv ID, peer-review status, abstract, method, dataset, baselines, sample size, limitations, conflicts, and reproducibility artifacts. Jangan menyimpulkan causal effect dari korelasi atau benchmark tunggal. Bandingkan definisi metric dan setting eksperimen sebelum menyandingkan hasil.

## 7. GitHub dan repository analysis

Periksa repository identity, owner, license, README, source tree, releases/tags, commit activity, issues/PRs, dependency manifests, CI, tests, security advisories, supported versions, and maintenance signals. Stars/forks bukan bukti kualitas. Bedakan fitur yang tercantum di README, terlihat di source, dan berhasil dijalankan. Jangan menjalankan script/install dari repo tidak tepercaya tanpa review dan isolasi yang sesuai.

## 8. Product, technology, dan competitive comparison

Definisikan use case dan criteria terlebih dahulu. Bandingkan capability, limitations, integrations, compatibility, security/privacy, license/terms, price/credits, support, maintenance, lock-in, and exit cost. Harga/plan/limits harus punya sumber dan tanggal cek. Bila data tidak tersedia, tulis unknown, jangan isi perkiraan sebagai fakta. Competitive analysis harus membedakan fitur yang dipasarkan dari fitur yang diuji.

## 9. Technical feasibility

Nilai requirement fit, architecture, dependency, runtime/hardware, data availability, latency/throughput, reliability, security, compliance, licensing, operational burden, cost, and failure modes. Gunakan prototype/spike untuk unknown berisiko tinggi. Nyatakan assumptions dan kill criteria; jangan menjanjikan feasibility hanya dari deskripsi vendor.

## 10. Knowledge freshness

Informasi cepat berubah (pricing, version, API, availability, policy, security advisory, model capability) perlu tanggal pemeriksaan. Gunakan release/version yang spesifik. Jika sumber tidak bertanggal atau versi tidak jelas, turunkan confidence dan cari sumber lebih kuat. Simpan expiry/review date pada catatan proyek untuk fakta yang mudah usang.

## 11. Synthesis dan report format

Laporan minimal:

- **Pertanyaan dan scope**
- **Temuan terverifikasi** (dengan sumber dan tanggal)
- **Analisis** (apa arti bukti bagi kebutuhan)
- **Asumsi/inferensi** (ditandai eksplisit)
- **Konflik dan ketidakpastian**
- **Keterbatasan** (coverage, sample, access, version)
- **Opsi dan trade-off**
- **Rekomendasi** yang terkait acceptance criteria
- **Next verification step** bila ada unknown penting

Jangan membuat bibliografi panjang yang tidak mendukung klaim. Letakkan citation sedekat mungkin dengan klaim yang didukung.

## 12. Research QA

Periksa apakah pertanyaan terjawab, sumber primer digunakan bila tersedia, sumber independen dibedakan, tanggal/versi benar, angka dan unit cocok, kutipan akurat, keterbatasan disampaikan, rekomendasi mengikuti bukti, dan tidak ada klaim yang lebih kuat dari sumbernya.
