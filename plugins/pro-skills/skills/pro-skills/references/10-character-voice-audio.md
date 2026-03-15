# 10 - Character voice, TTS, dialogue, dan audio production

Terakhir ditinjau: 22 November 2026. Detail yang cepat berubah (versi, harga, lisensi, API) dicek ke sumber resmi sebelum dipakai.

## 1. Scope dan routing

Gunakan modul ini untuk voice identity, voice acting, multi-character TTS, voice design, audio asset production, sound design, mixing/mastering, dan audio QA. Untuk timeline video Remotion, lanjutkan ke `03-remotion.md`; untuk editing video umum, gunakan `04-motion-video-other.md`.

## 2. Character Voice Bible

Satu entri per karakter/voice:

```yaml
character_id: character-01
voice_id: voice-provider-or-local-id
voice_identity: concise stable description
pitch: range_or_relative_description
timbre: texture_and_resonance
accent: locale_and_specific_notes
language: BCP-47_or_clear_language_label
speaking_rate: target_or_relative_range
articulation: diction_and_enunciation
vocal_character: stable_personality_traits
emotion_range: [calm, curious, angry, sad]
pronunciation_notes: []
voice_reference_asset: optional_path_or_id
provider: optional
model_version: optional
license_and_consent: status_and_evidence
```

Voice ID provider-specific tidak selalu portable. Simpan deskripsi karakter suara dan pronunciation notes agar dapat direkonstruksi di provider lain, tanpa mengklaim suara identik. Catat perubahan voice model/provider dan approval bila kontinuitas penting.

## 3. Voice acting dan delivery direction

Emotion labels dapat mencakup curious, angry, sad, confused, excited, nervous, whispering, laughing, crying, sarcastic, calm, assertive, and fearful. Arahan harus kontekstual: intensitas, target emosi, subteks, breath, tempo, emphasis, pause, volume, distance, and transition. Hindari menempelkan label emosi tanpa arahan performa. Satu dialog dapat memuat perubahan emosi; pecah menjadi phrase bila provider mendukungnya.

Jangan meniru identitas suara orang nyata atau melakukan voice cloning tanpa hak, persetujuan, dan dasar penggunaan yang sah. Untuk suara sintetis yang dapat disalahartikan sebagai orang nyata, pertimbangkan disclosure sesuai konteks dan aturan yang berlaku.

## 4. Dialogue data contract

Contoh schema netral provider:

```json
{
  "lineId": "line-001",
  "characterId": "character-01",
  "voiceId": "voice-01",
  "dialogue": "Text spoken by the character.",
  "emotion": "concerned",
  "deliveryDirection": "quiet, restrained, with a short pause before the final phrase",
  "pronunciation": [{"term": "proper-name", "phonetic": "project-approved pronunciation"}],
  "audioFile": "audio/line-001.wav",
  "durationMs": null,
  "startMs": null,
  "endMs": null,
  "alignment": null
}
```

Null berarti belum diketahui, bukan nilai nol. Simpan timing aktual setelah file dihasilkan/diukur. Alignment dapat berupa word/character/phoneme timestamps tergantung tool; jangan mengasumsikan semua provider mengeluarkannya.

## 5. Multi-character TTS pipeline

1. Finalisasi naskah, speaker labels, punctuation, language, and pronunciation glossary.
2. Pilih provider/model berdasarkan language quality, voice control, latency, format, data policy, license, cost, and availability.
3. Buat preview beberapa line representatif untuk menguji pronunciation, emotion, consistency, and naturalness.
4. Review dan setujui voice mapping sebelum batch generation yang mahal.
5. Generate per line atau chunk dengan naming deterministic; simpan request metadata non-secret, model/version, settings, and output hash.
6. Retry hanya untuk kegagalan transient dan batasi retry; jangan menimpa output yang sudah disetujui tanpa versioning.
7. Ukur durasi dari file audio final. Jalankan forced alignment bila diperlukan dan tool tersedia.
8. Assemble timeline berdasarkan timing aktual; catat offset, trims, and overlaps.
9. Simpan mapping dialogue-to-audio agar line dapat direvisi tanpa regenerate seluruh episode.

## 6. Provider dan tool neutrality

ElevenLabs merupakan salah satu kandidat, bukan dependency wajib. Alternatif dapat berupa provider TTS lain, local/open models, atau rekaman manusia. Sebelum integrasi, verifikasi dokumentasi resmi, endpoint/SDK, model/version, language/voice support, emotion controls, alignment, format, concurrency, quotas, data retention/training terms, pricing, license, and commercial rights. Jangan menulis contoh API seolah valid tanpa memeriksa dokumentasi versi yang dipakai. Jangan menganggap local model bebas biaya: hitung compute, storage, setup, and maintenance.

## 7. Audio editing dan post-production

- Editing: trim, fades, de-click, noise reduction, room tone, breaths, timing, comping.
- EQ: corrective cuts/boosts berdasarkan listening dan spectrum; hindari preset mekanis.
- Compression: kontrol dinamika dengan attack/release/ratio sesuai material; jangan meratakan ekspresi.
- De-essing: kurangi sibilance tanpa merusak artikulasi.
- Loudness normalization: target mengikuti platform/delivery spec yang diverifikasi; periksa integrated loudness dan true peak.
- Foley/ambience/SFX: mendukung lokasi, aksi, skala, dan continuity; catat source/license.
- Music: periksa rights, cue timing, ducking, and emotional fit.
- Mixing: intelligibility, headroom, phase/mono compatibility, stereo image, channel routing, and automation.
- Mastering: delivery format, sample rate, bit depth, codec, loudness, peak, metadata, and playback QA.

## 8. Forced alignment dan lip-sync

Forced alignment menempatkan kata/karakter pada audio; kemampuan output bergantung tool. Alignment bukan bukti bahwa pronunciation benar. Periksa alignment pada silence, overlapping speech, code-switching, names, and disfluencies. Lip-sync memerlukan phoneme/viseme mapping atau metode visual yang dinyatakan; word timestamps saja tidak cukup untuk sinkron bibir presisi.

## 9. Audio QA

Periksa pronunciation, naturalness, emotion, voice consistency, noise, clicks, clipping, silence, loudness, true peak, duration, sample rate, channel, codec, phase, synchronization, and export integrity. Dengarkan hasil final pada headphone/speaker yang representatif dan cek waveform/metadata. Jika audio playback tidak tersedia, lakukan analisis teknis yang dapat dilakukan dan nyatakan inspeksi subjektif belum dilakukan.

## 10. Reproducibility dan asset rights

Catat script/version, provider/model, voice ID, language, settings, text version, pronunciation dictionary version, generation date, output file/hash, alignment version, edit history, and license/consent evidence. Voice, model, music, SFX, and recordings memiliki terms yang berbeda; periksa hak penggunaan, distribusi, commercial use, attribution, and restrictions.
