# 05 - Produksi 3D profesional: aset, scene, CAD, web, dan animasi

Terakhir ditinjau: 22 November 2026. Detail yang cepat berubah (versi, harga, lisensi, API) dicek ke sumber resmi sebelum dipakai.

Modul ini mencakup produksi 3D dari concept sampai inspeksi ekspor. Tool yang disebut merupakan kandidat, bukan kewajiban atau bukti ketersediaan. Pilihan mengikuti proyek, target runtime, lisensi, kualitas, dan batas resource. Untuk klaim fitur/versi, periksa dokumentasi resmi dan environment aktual.

## 1. Routing berdasarkan tujuan

| Kebutuhan | Jalur yang dapat dipertimbangkan |
|---|---|
| Modeling artistik, karakter, environment, rig, animasi, render | Blender atau DCC yang sudah digunakan |
| Scene web interaktif | Three.js atau React Three Fiber bila stack React memang sesuai |
| CAD dan komponen berdimensi/toleransi | CAD parametrik seperti build123d atau CadQuery |
| Model awal dari generator | Meshy, Tripo, atau layanan setara setelah cek terms, output, dan kualitas |
| Material, HDRI, texture | Poly Haven, ambientCG, atau library berlisensi sesuai kebutuhan |
| Video dengan elemen 3D | Render terpisah atau integrasi pada pipeline video terpilih; koordinasikan dengan 03/04 |

Generator, modeling manual, procedural modeling, dan hybrid workflow adalah opsi yang dapat saling melengkapi. Pilih berdasarkan kebutuhan kontrol, kualitas, waktu, lisensi, dan target penggunaan; hasil dari metode apa pun tetap memerlukan QA yang relevan.

## 2. Kategori aset yang didukung

### Alam dan environment
Terrain, rumput, tanah, pasir, batu, tebing, gunung, bukit, pohon, akar, cabang, daun, bunga, tanaman, air, awan, langit, dan ekosistem. Variasikan silhouette, ukuran, orientasi, density, growth pattern, erosion, dan distribusi. Gunakan instancing/procedural generation bila tepat, dengan seed yang tercatat.

### Hewan dan makhluk hidup
Mamalia, burung, ikan, serangga, makhluk fantasi, anatomi, skin/fur/feather/scales, ekor, sayap, kaki, rig, deformation, locomotion, dan secondary motion. Periksa jumlah/posisi anggota tubuh, joint range, center of mass, dan cara gerak spesies/konsep.

### Karakter
Manusia dan karakter stylized/realistic: proporsi, anatomi, wajah, mata, rambut, pakaian, aksesori, ekspresi, skeleton, rig, facial controls, deformation, dan acting. Kunci character sheet dan reference views sebelum variasi pose/shot.

### Props dan objek
Furnitur, alat, barang rumah tangga, dekorasi, perlengkapan sekolah, mesin, benda sederhana/kompleks, modular kits, dan objek interaktif. Pastikan skala, fungsi, titik kontak, pivot, dan bagian bergerak masuk akal.

### Kendaraan
Mobil, motor, bus, truk, sepeda, pesawat, kapal, dan komponen mekanis. Periksa wheel/axle alignment, suspension, steering, doors, hinges, propeller, cockpit, clearance, dan assembly logic sesuai tingkat detail.

### Arsitektur dan konstruksi
Rumah, sekolah, gedung, interior, eksterior, jalan, kota, jembatan, struktur, furniture layout, modular facade, dan urban environment. Jaga skala manusia, struktur, akses, collision, dan konsistensi konstruksi.

## 3. Pipeline produksi adaptif

Reference → Concept/Turnaround → Blockout → Modeling/Sculpt → Retopology (bila dibutuhkan) → UV → Texturing → Materials/Shading → Rigging (bila bergerak) → Animation (bila dibutuhkan) → Optimization → Export → Preview → Inspection → Revision.

- Blockout untuk validasi silhouette, proporsi, skala, composition, dan ruang sebelum detail.
- Retopology diperlukan terutama untuk deformation, real-time, atau topology control; tidak wajib untuk setiap static high-poly asset.
- UV dan texture resolution ditentukan oleh texel density, jarak kamera, platform, dan anggaran memori.
- Rigging/animation hanya dilakukan bila aset memerlukannya. Static props tidak membutuhkan skeleton.
- Simpan source editable dan export final secara terpisah.

## 4. Modeling, topology, UV, material

- Gunakan reference yang sesuai view/scale; catat sumber dan lisensinya.
- Silhouette dan proporsi harus benar sebelum detail mikro.
- Topology mendukung shading, deformation, subdivision, dan target runtime. Periksa non-manifold, self-intersection, duplicate vertices/faces, degenerate geometry, normals, winding, dan smoothing.
- UV: minimalkan stretch, overlap yang tidak disengaja, seam di area terlihat, dan wasted space. Overlap/mirror UV hanya bila memang disengaja dan material mendukung.
- PBR: base color, roughness, metallic, normal, AO/height sesuai pipeline. Jangan membuat semua permukaan glossy atau mengandalkan AO untuk mengganti lighting.
- Material dan texture harus konsisten dengan skala fisik dan referensi. Periksa color space dan channel packing sesuai target renderer.

## 5. Karakter, rigging, dan animation

- Tetapkan proportion sheet, neutral pose, front/side/back, facial reference, costume, dan accessory continuity.
- Rig memiliki hierarchy, naming, rest pose, joint orientation, control usability, deformation zones, dan constraints yang masuk akal.
- Uji extreme poses: shoulder/hip bends, elbows/knees, wrists/ankles, neck, jaw, eyelids, wings/tail sesuai karakter.
- Animation memperhatikan timing, spacing, anticipation, follow-through, overlap, weight, balance, contact, arcs, and secondary motion. Prinsip animasi adalah alat evaluasi, bukan checklist yang harus dipaksakan semua.
- Periksa foot sliding, floating, penetration, snapping, joint collapse, clipping, and unmotivated motion.

## 6. Environment, procedural systems, dan Geometry Nodes

Procedural system harus expose parameter yang bermakna, deterministic seed, batas nilai, dan preview yang dapat dievaluasi. Hindari noise acak tanpa kontrol artistik. Variasi organik perlu distribusi yang masuk akal, hierarchy skala, clustering, exclusion zones, slope/altitude rules, dan collision/grounding. Geometry Nodes cocok untuk sistem berulang atau parametrik; jangan memakainya bila beberapa objek manual lebih mudah dipelihara.

## 7. Blender dan scripting

Blender Python (`bpy`) dapat mengotomasi scene, materials, geometry, render, dan export sesuai versi API. Periksa versi Blender dan dokumentasi API yang cocok sebelum menulis script.

- Script harus idempotent bila dimaksudkan untuk dijalankan ulang; gunakan collection/naming yang jelas dan hindari duplikasi scene.
- Pisahkan parameter konfigurasi dari operasi produksi; validasi input dan path.
- Untuk batch/headless render, tangkap exit code, log, output path, dan metadata.
- Preview harus di-render atau dibuka di aplikasi target. Tidak error bukan bukti scene benar.
- Geometry Nodes dan add-on perlu dicek ketersediaan, versi, lisensi, dan compatibility.

## 8. Web delivery: Three.js, R3F, GLB/glTF

- GLB/glTF umumnya cocok untuk distribusi real-time; pastikan target loader mendukung extension yang dipakai.
- Draco atau Meshopt dapat mengurangi geometri; KTX2/Basis dapat mengurangi biaya texture. Uji decoder/transcoder dan browser target; kompresi bukan selalu lebih baik untuk semua aset.
- Gunakan LOD, instancing, batching, texture atlases, culling, dan material sharing bila pengukuran menunjukkan manfaat.
- Tetapkan polygon/texture/draw-call/memory budget berdasar device minimum dan shot distance.
- Periksa scale, up-axis, origin/pivot, animation clips, skinning, morph targets, material, alpha mode, embedded texture, and extension compatibility setelah export.
- Pada runtime, tangani resize, pixel ratio, resource disposal, loading state, errors, reduced motion, dan fallback bila WebGL/WebGPU tidak tersedia.

## 9. CAD parametrik dan aset manufaktur

Simpan parameter dan source CAD sebagai source of truth. Tetapkan unit, toleransi, material, wall thickness, clearances, overhang, minimum feature size, dan proses manufaktur (mis. FDM/resin/CNC) dari kebutuhan nyata. Validasi solid/manifold, dimensi dari model/ekspor, boolean operations, toleransi, dan impor di aplikasi tujuan/slicer. Preview web hanya visualisasi; bukan bukti dimensi atau manufacturability.

## 10. Pemeriksaan kualitas visual 3D dan art direction

Periksa apakah rumput, terrain, vegetasi, anatomi, mesh, material, grounding, repetisi, skala, dan gerak sesuai referensi serta tujuan proyek. Contoh seperti rumput menyerupai paku, pohon simetris, atau repetisi kentara adalah indikasi masalah hanya bila bertentangan dengan art direction atau realisme yang ditargetkan. Gunakan variasi terkontrol, imperfection yang relevan, grounding, hierarchy detail, reference matching, dan silhouette yang kuat. Jangan membuat semua aset high-poly; detail harus sesuai kamera, fungsi, dan performance budget.

## 11. Professional 3D QA

- **Visual:** silhouette, proportion, anatomy, composition, scale, lighting, material, texture, clipping, grounding, repetition, and continuity.
- **Mesh:** topology, manifold, normals, non-degenerate geometry, intersections, UV stretch/overlap, material assignment.
- **Character:** rig hierarchy, deformation, facial control, extreme pose, contact, foot sliding, clipping, animation weight.
- **Export:** file opens in independent target viewer/app; units, transforms, texture paths, animation, and extension compatibility.
- **Performance:** triangle count, draw calls, texture memory, file size, load time, FPS on target device.
- **License:** model, texture, HDRI, font, generator output terms, redistribution, attribution, commercial use.
- **Evidence:** save render/viewport screenshot and record the version/parameters used. If no visual inspection is possible, say so and list alternative checks.

## 12. Candidate references and tool verification

Candidate examples include Blender, Blender Python, Geometry Nodes, Three.js, React Three Fiber, build123d, CadQuery, Meshy, Tripo, Poly Haven, ambientCG, GLB/glTF, Draco, Meshopt, and KTX2/Basis. Verify official documentation, current version, supported formats, limits, terms, and license at time of use. Do not infer that a named tool is installed, free, commercially usable, or compatible without checking.


## 13. Catatan kandidat dari basis pengetahuan sebelumnya (belum diverifikasi ulang)

Bagian ini mempertahankan catatan tool dari paket sumber. Catatan berikut adalah deskripsi historis yang sebelumnya bersumber dari README/artikel; status, perintah, API, lisensi, dan kompatibilitasnya belum diperiksa ulang dalam upgrade ini. Jangan menggunakannya sebagai jaminan kemampuan terkini.

- **CloudAI-X/threejs-skills:** paket skill Three.js untuk Claude Code. Catatan sumber lama menyebut referensi API/constructor, contoh, optimasi, integrasi, dan audit terhadap dokumentasi Three.js r160+. Cara pemuatan yang dicatat adalah melalui `.claude/skills`. Verifikasi repository, versi Three.js, struktur skill, dan instruksi instalasi terkini sebelum digunakan.
- **JonFermin/cadsmith:** catatan lama menyebut alur CAD parametrik berbasis build123d/CadQuery dan preview Three.js, dengan perintah `/make-model`, `/edit-model`, dan `/export-model`; file Python menjadi source of truth, sedangkan preview browser merupakan pendekatan visual. Verifikasi perintah, format ekspor, preview limitations, dependency, dan license pada repository aktual.
- **Blender MCP:** catatan lama menyebut integrasi Blender melalui MCP/Python API dan membutuhkan Blender serta server yang berjalan. Verifikasi project yang dimaksud, status maintenance, permission, transport, compatibility, dan security sebelum menjalankannya.
- **Kandidat lain dari catatan lama:** Blender 3D Modeling, Code Buddy Blender Automation, 3D Modeling Specialist, DavinciDreams 3D Design Team, CAD Agent, Shader Techniques, dan Game Developer Skill. Isi kandidat ini sebelumnya belum diperiksa secara langsung; jangan mengasumsikan keberadaan atau kualitasnya.

Pelajaran yang tetap dipertahankan: file sumber parametrik adalah source of truth; preview tidak membuktikan dimensi; script Blender perlu idempotent; hasil harus di-render/dibuka dan diperiksa.


## Netralitas metode 3D

- Tidak ada software, engine, modeling technique, render engine, generator, atau format yang terbaik untuk semua proyek. Pilih dari kebutuhan output, target runtime, workflow tim, interoperabilitas, lisensi, biaya, dan tingkat kontrol.
- Pipeline Reference → Concept → Blockout → Modeling → Retopology → UV → Texturing → Materials → Rigging → Animation → Optimization → Export → Preview → Inspection → Revision adalah daftar tahapan yang mungkin diperlukan, bukan urutan wajib. Lewati, gabungkan, atau ulangi tahap sesuai jenis aset dan pipeline.
- Realisme, stylization, low-poly, high-poly, procedural, CAD precision, dan pendekatan artistik lain ditentukan oleh brief. Jangan menilai gaya yang disengaja sebagai cacat teknis.
- Quality checks menilai kesesuaian terhadap target. Tidak semua aset memerlukan rigging, UV unik, retopology, animation, LOD, atau optimasi yang sama.
